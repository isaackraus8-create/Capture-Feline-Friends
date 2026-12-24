-- "Hatch Now" (owner request 2026-12-23): pick a hatching box (its tile in the hatching panel, or the bolt on the bubble above it) and
-- finish it right away with Robux: 1 Robux for every minute still on its countdown, always rounded up (Config.Robux.HatchNow*). The server
-- works out the price and shows Roblox's own purchase window (HatchService.BuyNow); this window only shows what is about to happen,
-- with the chance of every cat the box can hold (Roblox asks for that wherever Robux open something random).
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local Util = require(ReplicatedStorage.Shared.Util)
local UIKit = require(script.Parent.UIKit)
local NotifyController = require(script.Parent.NotifyController)
local C, new = UIKit.Colors, UIKit.new

local player = Players.LocalPlayer
local HatchNowController = {}
local ROBUX = utf8.char(0xE002)
local GREEN, GREEN_DARK = Color3.fromRGB(96, 208, 128), Color3.fromRGB(40, 140, 80)

local controllers: any
local win: Frame
local head: TextLabel
local time: TextLabel
local buy: TextButton
local saved: TextLabel
local list: ScrollingFrame
local stage: ViewportFrame
local current: any = nil -- the box shown (a snapshot box of the inventory)
local shownFor: string? = nil

local function clock(s: number): string
	s = math.max(0, math.ceil(s))
	if s >= 3600 then
		return string.format("%d:%02d:%02d", s // 3600, (s % 3600) // 60, s % 60)
	end
	return string.format("%d:%02d", s // 60, s % 60)
end

local function percent(p: number): string
	local s = string.format("%.2f", p * 100)
	return (s:gsub("%.?0+$", "")) .. "%"
end

local function row(order: number, left: string, right: string, color: Color3)
	new("Frame", {
		Name = "Row" .. order, BackgroundColor3 = if order % 2 == 0 then C.White else C.PinkLight, Size = UDim2.new(1, 0, 0, 28), LayoutOrder = order, Parent = list,
	}, {
		UIKit.corner(UDim.new(0, 8)),
		new("TextLabel", { Name = "Name", BackgroundTransparency = 1, Position = UDim2.fromOffset(10, 0), Size = UDim2.new(1, -96, 1, 0), TextSize = 18, Text = left, TextColor3 = color, TextXAlignment = Enum.TextXAlignment.Left, TextTruncate = Enum.TextTruncate.AtEnd }),
		new("TextLabel", { Name = "Chance", BackgroundTransparency = 1, AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -10, 0, 0), Size = UDim2.new(0, 80, 1, 0), TextSize = 18, Text = right, TextColor3 = C.Brown, TextXAlignment = Enum.TextXAlignment.Right }),
	})
end

local function heading(order: number, text: string)
	new("TextLabel", { Name = "Head" .. order, BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 24), LayoutOrder = order, TextSize = 18, Text = text, TextColor3 = C.PinkDark, TextXAlignment = Enum.TextXAlignment.Left, Parent = list })
end

-- what can be inside: the cats of this zone and rarity, and the special colours
local function odds(box)
	for _, c in list:GetChildren() do
		if c:IsA("GuiObject") then
			c:Destroy()
		end
	end
	local cats, total = {}, 0
	for _, c in (Config.CatsFor[box.Zone] and Config.CatsFor[box.Zone][box.Rarity]) or {} do
		if not c.Retired then
			table.insert(cats, c)
			total += c.Chance or 1
		end
	end
	heading(0, "What's inside")
	for i, c in cats do
		row(i, c.Name, percent((c.Chance or 1) / total), C.Brown)
	end
	heading(100, "Its color")
	local plain = 1
	for i, v in Config.Variants do
		local m = Config.Mutations[v.Id]
		row(101 + i, m.Icon .. " " .. m.Name, percent(v.Chance), C.Brown)
		plain -= v.Chance
	end
	row(101, "Normal", percent(plain), C.Brown)
	list.CanvasPosition = Vector2.zero
end

local function showBox(rarity: string)
	stage:ClearAllChildren()
	local t = ReplicatedStorage.Assets.Boxes:FindFirstChild(rarity) :: Model?
	if not t then
		return
	end
	local model = t:Clone()
	for _, d in model:GetDescendants() do
		if d:IsA("BillboardGui") or d:IsA("ParticleEmitter") or d:IsA("ProximityPrompt") or d:IsA("Light") then
			d:Destroy()
		end
	end
	model:PivotTo(CFrame.Angles(0, math.rad(200), 0))
	model.Parent = stage
	local cf, size = model:GetBoundingBox()
	local cam = new("Camera", { FieldOfView = 30, Parent = stage }) :: Camera
	cam.CFrame = CFrame.lookAt(cf.Position + Vector3.new(0, size.Y * 0.35, size.Magnitude / 2 / math.tan(math.rad(15)) * 0.95), cf.Position)
	stage.CurrentCamera = cam
end

local function left(): number
	return controllers.InventoryController.HatchLeft(current)
end

local function paint()
	local s = left()
	local price = Util.HatchNowPrice(s)
	local minutes = (player:GetAttribute("HatchMinutes") :: number?) or 0
	local free = minutes >= price
	time.Text = "⏳ " .. clock(s)
	;(buy:FindFirstChild("Label") :: TextLabel).Text = if free then "Use " .. price .. " saved min" else string.format("⚡ Hatch now %s %d", ROBUX, price)
	saved.Text = if minutes > 0 then string.format("You have %d saved minute%s", minutes, if minutes == 1 then "" else "s") else ROBUX .. " 1 per minute left"
end

function HatchNowController.Close()
	if win.Visible then
		current = nil
		UIKit.Hide(win)
	end
end

function HatchNowController.Open(boxId: string)
	local box = controllers.InventoryController.FindBox(boxId)
	if not box or box.Ready or box.Opening then
		return
	end
	current = box
	head.Text = box.Rarity .. " box"
	head.TextColor3 = if box.Rarity == "Common" then Color3.fromRGB(130, 130, 148) elseif box.Rarity == "Secret" then Color3.fromRGB(70, 56, 110) elseif box.Rarity == "Divine" then Color3.fromRGB(214, 160, 30) else Config.RarityByName[box.Rarity].Color
	if shownFor ~= box.Rarity .. box.Zone then
		shownFor = box.Rarity .. box.Zone
		odds(box)
		showBox(box.Rarity)
	end
	paint()
	if not win.Visible then
		UIKit.Show(win)
	end
end

function HatchNowController.Start(all)
	controllers = all
	local gui = new("ScreenGui", { Name = "HatchNowGui", ResetOnSpawn = false, DisplayOrder = 8, Parent = player:WaitForChild("PlayerGui") })
	UIKit.AutoScale(gui)
	local content, close
	win, content, close = UIKit.Window("HatchNow", "⚡ Hatch Now", C.Lavender, Color3.fromRGB(140, 110, 220), Vector2.new(470, 470), gui)
	stage = new("ViewportFrame", { Name = "Box", BackgroundTransparency = 1, Position = UDim2.fromOffset(4, 6), Size = UDim2.fromOffset(120, 104), Ambient = Color3.fromRGB(210, 210, 210), LightColor = Color3.new(1, 1, 1), LightDirection = Vector3.new(-1, -1, -1), Parent = content }) :: ViewportFrame
	head = new("TextLabel", { Name = "Rarity", BackgroundTransparency = 1, Position = UDim2.fromOffset(136, 12), Size = UDim2.new(1, -140, 0, 38), TextSize = 30, Text = "", TextXAlignment = Enum.TextXAlignment.Left, Parent = content }, { UIKit.textStroke(C.White, 2) }) :: TextLabel
	time = new("TextLabel", { Name = "Time", BackgroundTransparency = 1, Position = UDim2.fromOffset(136, 54), Size = UDim2.new(1, -140, 0, 32), TextSize = 26, Text = "", TextColor3 = C.Brown, TextXAlignment = Enum.TextXAlignment.Left, Parent = content }) :: TextLabel
	list = new("ScrollingFrame", { Name = "Odds", BackgroundTransparency = 1, Position = UDim2.fromOffset(4, 118), Size = UDim2.new(1, -8, 1, -214), CanvasSize = UDim2.new(), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 7, ScrollBarImageColor3 = C.PinkDark, ScrollingDirection = Enum.ScrollingDirection.Y, Parent = content }, {
		new("UIListLayout", { SortOrder = Enum.SortOrder.LayoutOrder, Padding = UDim.new(0, 4) }),
		new("UIPadding", { PaddingRight = UDim.new(0, 12) }),
	}) :: ScrollingFrame
	buy = UIKit.Button("Hatch", GREEN, GREEN_DARK, UDim2.fromOffset(280, 58))
	buy.AnchorPoint = Vector2.new(0.5, 1)
	buy.Position = UDim2.new(0.5, 0, 1, -28)
	buy.Parent = content
	saved = new("TextLabel", { Name = "Saved", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.fromScale(0.5, 1), Size = UDim2.new(1, 0, 0, 22), TextSize = 17, Text = "", TextColor3 = C.Brown, Parent = content }) :: TextLabel
	close.Activated:Connect(HatchNowController.Close)
	local busy = false
	buy.Activated:Connect(function()
		if busy or not current then
			return
		end
		busy = true
		local ok, message = ReplicatedStorage.Remotes.Inventory:InvokeServer("HatchNow", current.Id)
		if message then
			NotifyController.Show(message, if ok then "success" else "error")
		end
		task.wait(0.5)
		busy = false
	end)
	task.spawn(function()
		while true do
			task.wait(0.1)
			if current then
				-- the inventory sends new snapshots: follow the same box
				local box = controllers.InventoryController.FindBox(current.Id)
				if not box or box.Ready or box.Opening then
					HatchNowController.Close()
				else
					current = box
					paint()
				end
			end
		end
	end)
end

return HatchNowController
