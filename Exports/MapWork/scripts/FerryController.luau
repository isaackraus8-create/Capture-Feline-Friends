--!strict
-- The ferry menu (owner request 2026-12-23): pressing E on any ferry asks where to sail. One card for each place of
-- Config.Fishing.Places with a little model of it (Assets.FerryPlaces/<Id>), and a button: Sail, You are here, or its price in
-- Gold. FishingController opens it from the ferries' SailPrompt and does the sailing; the server checks everything again
-- (FishingService.Travel, UnlockPlace).
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage.Shared.Config)
local Util = require(ReplicatedStorage.Shared.Util)
local UIKit = require(script.Parent.UIKit)
local NotifyController = require(script.Parent.NotifyController)
local SoundController = require(script.Parent.SoundController)
local C, new = UIKit.Colors, UIKit.new

local Remotes = ReplicatedStorage:WaitForChild("Remotes")
local player = Players.LocalPlayer
local PLACES = Config.Fishing.Places
local SEA, SEA_DARK = Color3.fromRGB(110, 185, 240), Color3.fromRGB(55, 130, 200)
local GRAY = Color3.fromRGB(215, 205, 200)
local CARD_W, CARD_H, GAP = 236, 372, 16
-- each card's rim and the sky behind its little model
local LOOK: { [string]: { Rim: Color3, Top: Color3, Bottom: Color3 } } = {
	Home = { Rim = Color3.fromRGB(110, 178, 96), Top = Color3.fromRGB(150, 214, 255), Bottom = Color3.fromRGB(232, 250, 214) },
	Island = { Rim = Color3.fromRGB(70, 160, 214), Top = Color3.fromRGB(120, 206, 250), Bottom = Color3.fromRGB(255, 240, 200) },
	Tropics = { Rim = Color3.fromRGB(236, 140, 50), Top = Color3.fromRGB(110, 220, 200), Bottom = Color3.fromRGB(255, 232, 150) },
}

local FerryController = {}
local controllers: any = {}
local win: Frame
type Card = { Button: TextButton, Lock: GuiObject, Cam: Camera, View: ViewportFrame, Model: Model?, Size: number }
local cards: { [string]: Card } = {}
local sure: string? = nil -- the place whose price was pressed once
local asking = false

local function here(): string
	return if player:GetAttribute("OnIsland") then (player:GetAttribute("Island") :: string?) or "Island" else "Home"
end

local function owned(place: any): boolean
	return place.Model == nil or player:GetAttribute(place.Id .. "Unlocked") == true
end

local function paint()
	local gold = (player:GetAttribute("Gold") :: number?) or 0
	for _, place in PLACES do
		local card = cards[place.Id]
		local label = card.Button:FindFirstChild("Label") :: TextLabel
		local locked = not owned(place)
		card.Lock.Visible = locked
		if place.Id == here() then
			label.Text = "📍 You are here"
			card.Button.BackgroundColor3 = C.Mint
		elseif not locked then
			label.Text = "⛵ Sail"
			card.Button.BackgroundColor3 = SEA
		elseif not place.UnlockGold then
			label.Text = "🔒 Locked"
			card.Button.BackgroundColor3 = GRAY
		else
			label.Text = if sure == place.Id then "Tap again to unlock!" else "🪙 " .. Util.FormatNumber(place.UnlockGold)
			card.Button.BackgroundColor3 = if gold >= place.UnlockGold then C.Gold else GRAY
		end
	end
end

local function press(place: any)
	if asking or place.Id == here() then
		return
	end
	if owned(place) then
		FerryController.Close()
		controllers.FishingController.Sail(place.Id)
		return
	end
	if not place.UnlockGold then
		NotifyController.Show("Unlock the fishing island at the dock's gate first! 🔒", "error")
		return
	end
	local gold = (player:GetAttribute("Gold") :: number?) or 0
	if gold >= place.UnlockGold and sure ~= place.Id then -- (a big sum: ask once more)
		sure = place.Id
		paint()
		task.delay(3, function()
			if sure == place.Id then
				sure = nil
				paint()
			end
		end)
		return
	end
	sure = nil
	asking = true
	local ok, message = Remotes.Fishing:InvokeServer("UnlockPlace", place.Id)
	asking = false
	if message then
		NotifyController.Show(message, if ok then "success" else "error")
	end
	if ok then
		SoundController.Play("Purchase")
	end
	paint()
end

local function picture(card: Card, id: string)
	if card.Model then
		return
	end
	local source = ReplicatedStorage.Assets:FindFirstChild("FerryPlaces")
	local template = source and source:FindFirstChild(id)
	if not template then
		return
	end
	local model = template:Clone() :: Model
	model:PivotTo(CFrame.new())
	model.Parent = card.View
	card.Model = model
	card.Size = (model:GetAttribute("View") :: number?) or 40
end

local function build()
	local gui = new("ScreenGui", { Name = "FerryMenu", ResetOnSpawn = false, DisplayOrder = 6, Parent = player:WaitForChild("PlayerGui") }) :: ScreenGui
	UIKit.AutoScale(gui, 0.5)
	local content, close
	win, content, close = UIKit.Window("Ferry", "⛵ Where to?", SEA, SEA_DARK, Vector2.new(#PLACES * (CARD_W + GAP) + 44, CARD_H + 80), gui)
	close.Activated:Connect(FerryController.Close)
	local row = new("Frame", { Name = "Places", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 8), Size = UDim2.new(1, 0, 0, CARD_H), Parent = content }, {
		new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, Padding = UDim.new(0, GAP), HorizontalAlignment = Enum.HorizontalAlignment.Center, SortOrder = Enum.SortOrder.LayoutOrder }),
	})
	for i, place in PLACES do
		local look = LOOK[place.Id] or LOOK.Island
		local dark = look.Rim:Lerp(Color3.new(0, 0, 0), 0.32)
		local f = new("Frame", { Name = place.Id, Size = UDim2.fromOffset(CARD_W, CARD_H - 8), BackgroundColor3 = C.White, LayoutOrder = i, Parent = row },
			{ UIKit.corner(UDim.new(0, 22)), UIKit.stroke(look.Rim, 4), UIKit.gradient(C.White, look.Rim:Lerp(C.White, 0.82)) })
		local stage = new("Frame", { Name = "Stage", Position = UDim2.fromOffset(10, 10), Size = UDim2.new(1, -20, 0, 172), BackgroundColor3 = C.White, Parent = f },
			{ UIKit.corner(UDim.new(0, 16)), UIKit.gradient(look.Top, look.Bottom) })
		local view = new("ViewportFrame", {
			Name = "View", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Ambient = Color3.fromRGB(170, 166, 184), LightColor = Color3.fromRGB(255, 246, 226), LightDirection = Vector3.new(-0.6, -1, -0.5), Parent = stage,
		}, { UIKit.corner(UDim.new(0, 16)) }) :: ViewportFrame
		local cam = new("Camera", { FieldOfView = 30, Parent = view }) :: Camera
		view.CurrentCamera = cam
		local lock = UIKit.Icon("Lock", { AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -6, 1, -6), Size = UDim2.fromOffset(54, 54), ZIndex = 4, Parent = stage })
		new("TextLabel", {
			Name = "Title", BackgroundTransparency = 1, Position = UDim2.fromOffset(8, 188), Size = UDim2.new(1, -16, 0, 32), TextScaled = true, Text = place.Icon .. " " .. place.Name, TextColor3 = dark, Parent = f,
		}, { UIKit.textStroke(C.White, 2) })
		new("TextLabel", {
			Name = "Text", BackgroundTransparency = 1, Position = UDim2.fromOffset(12, 222), Size = UDim2.new(1, -24, 0, 76), TextWrapped = true, TextSize = 18, Text = place.Text, TextColor3 = C.Brown, Parent = f,
		})
		local button = UIKit.Button("Sail", SEA, SEA_DARK, UDim2.new(1, -28, 0, 48))
		button.Name = "Go"
		button.AnchorPoint = Vector2.new(0.5, 1)
		button.Position = UDim2.new(0.5, 0, 1, -12)
		button.Parent = f
		button.Activated:Connect(function()
			press(place)
		end)
		cards[place.Id] = { Button = button, Lock = lock :: GuiObject, Cam = cam, View = view, Model = nil, Size = 40 }
	end
end

function FerryController.Open()
	if win.Visible or controllers.FishingController.IsRiding() then
		return
	end
	for _, name in { "InventoryController", "ShopController", "IndexController" } do
		local c = controllers[name]
		if c and c.Close then
			c.Close()
		end
	end
	sure = nil
	for id, card in cards do
		picture(card, id)
	end
	paint()
	UIKit.Show(win)
end

function FerryController.Close()
	if win and win.Visible then
		UIKit.Hide(win)
	end
end

function FerryController.IsOpen(): boolean
	return win ~= nil and win.Visible
end

-- Studio tests: press a place's button
function FerryController.Press(id: string)
	task.spawn(press, Config.FishPlaceById[id])
end

function FerryController.Start(all)
	controllers = all or {}
	build()
	local t = 0
	local from: Vector3? = nil
	RunService.Heartbeat:Connect(function(dt)
		if not win.Visible then
			from = nil
			return
		end
		-- the little places turn slowly from side to side
		t += dt
		for _, card in cards do
			local d = card.Size
			card.Cam.CFrame = CFrame.lookAt((CFrame.Angles(0, math.sin(t * 0.5) * 0.45, 0) * CFrame.new(0, d * 0.62, d * 1.75)).Position, Vector3.new(0, d * 0.17, 0))
		end
		-- walking away from the ferry closes it
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		if root then
			from = from or root.Position
			if (root.Position - (from :: Vector3)).Magnitude > 18 then
				FerryController.Close()
			end
		end
	end)
	for _, a in { "Gold", "OnIsland", "Island", "IslandUnlocked", "TropicsUnlocked" } do
		player:GetAttributeChangedSignal(a):Connect(paint)
	end
end

return FerryController
