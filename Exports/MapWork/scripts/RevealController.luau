--!strict
-- The box-opening show for your own boxes (owner requests 2026-12-18). When one of your boxes starts
-- opening, the camera glides in to a close-up while it shakes (HatchController) and builds up, it pops, and
-- a reveal card shows the cat with its name, weight and Bells per second. The card stays until the player
-- closes it; a cat type they have never hatched before gets a "New cat found!" ribbon. Each rarity step adds
-- drama (Config.Hatch.Reveal), and since 2026-12-22 has its own show around the box (Controllers.BoxShow). A tap
-- after the pop skips the rest of a long show.
-- Opened from far away (inventory Open button) the picture cuts to the bed and the same show plays there (owner request
-- 2026-12-23), and a Skip button (gamepad: B) always stands at the bottom right: it opens the box at once and goes
-- straight to the card.
-- Owner request 2026-12-19: during the close-up your bed's other cats (and your pet) step out of sight, the
-- new cat pops out right where the box was, and once the card closes it hops and flies into the Inventory
-- button (from far away the card itself flies there).
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")
local GuiService = game:GetService("GuiService")

local Config = require(ReplicatedStorage.Shared.Config)
local Util = require(ReplicatedStorage.Shared.Util)
local UIKit = require(script.Parent.UIKit)
local BoxShow = require(script.Parent.BoxShow)
local ShowWorld = require(script.Parent.ShowWorld)
local CatPreload = require(ReplicatedStorage.Shared.CatPreload)
local CatSkin = require(ReplicatedStorage.Shared.CatSkin)
local C, new = UIKit.Colors, UIKit.new

local player = Players.LocalPlayer
local CatTemplates = ReplicatedStorage:WaitForChild("Assets"):WaitForChild("Cats")

local RevealController = {}

type Reveal = {
	Model: Model,
	Rarity: string,
	Zone: string,
	CatType: string,
	Weight: number,
	OpenTime: number,
	Started: number,
	New: boolean,
	Mutation: string?, -- Gold, Diamond or Rainbow (Config.Variants)
}

local controllers: any
local gui: ScreenGui
local queue: { Reveal } = {}
local busy = false

-- Text colors that read well on the cream card (the palest rarities get a deeper shade).
local function textColor(rarity: string): Color3
	if rarity == "Common" then
		return Color3.fromRGB(130, 130, 148)
	elseif rarity == "Secret" then
		return Color3.fromRGB(70, 56, 110)
	elseif rarity == "Divine" then
		return Color3.fromRGB(214, 160, 30)
	end
	local info = Config.RarityByName[rarity]
	return if info then info.Color else C.Brown
end

local function rarityColor(rarity: string): Color3
	local info = Config.RarityByName[rarity]
	return if info then info.Color else C.Gold
end

-- The color the box glows and the light shines in (Secret's near-black reads better as violet light).
local function glowColor(rarity: string): Color3
	if rarity == "Secret" then
		return Color3.fromRGB(170, 140, 255)
	elseif rarity == "Common" then
		return Color3.fromRGB(255, 240, 220)
	end
	return rarityColor(rarity)
end

local function settings(rarity: string)
	return Config.Hatch.Reveal[rarity] or Config.Hatch.Reveal.Common
end

---------------------------------------------------------------------------------------------------
-- Screen layers: cinema bars, flash, card
---------------------------------------------------------------------------------------------------

local bars: { Frame } = {}
local flash: Frame
local cut: Frame -- a dark curtain for cutting to a faraway bed and back
local skipButton: TextButton
local onSkip: (() -> ())? = nil -- what the Skip button does right now

local function buildGui()
	gui = new("ScreenGui", {
		Name = "BoxReveal", ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = 12,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling, Parent = player:WaitForChild("PlayerGui"),
	}) :: ScreenGui
	-- black bars that slide in from the top and bottom for rarer boxes
	for i = 1, 2 do
		bars[i] = UIKit.Bar(gui, i == 2, Color3.fromRGB(20, 14, 30), 1)
	end
	flash = new("Frame", {
		Name = "Flash", Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.fromRGB(255, 252, 240),
		BackgroundTransparency = 1, ZIndex = 2, Parent = gui,
	}) :: Frame
	UIKit.Cover(flash)
	cut = new("Frame", {
		Name = "Cut", Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.fromRGB(24, 16, 36), BorderSizePixel = 0,
		BackgroundTransparency = 1, ZIndex = 10, Parent = gui,
	}) :: Frame
	UIKit.Cover(cut)
	skipButton = UIKit.Button("Skip »", C.Pink, C.PinkDark, UDim2.fromOffset(124, 46)) :: TextButton
	skipButton.Name = "Skip"
	skipButton.AnchorPoint = Vector2.new(1, 1)
	skipButton.Position = UDim2.new(1, -24, 1, -24)
	skipButton.Visible = false
	skipButton.ZIndex = 20
	for _, d in skipButton:GetDescendants() do
		if d:IsA("GuiObject") then
			d.ZIndex = 21
		end
	end
	skipButton.Parent = gui
	local function press()
		if onSkip then
			onSkip()
		end
	end
	skipButton.Activated:Connect(press)
	UserInputService.InputBegan:Connect(function(input)
		if input.KeyCode == Enum.KeyCode.ButtonB then
			press()
		end
	end)
end

-- Shows the Skip button for a show (nil: hides it). Also for other shows (GroupController's crate).
local function setSkip(fn: (() -> ())?)
	onSkip = fn
	skipButton.Visible = fn ~= nil
end

local function curtain(closed: boolean, time: number)
	UIKit.tween(cut, time, { BackgroundTransparency = if closed then 0 else 1 }, Enum.EasingStyle.Sine)
	task.wait(time)
end

-- During the close-up the rest of the screen UI steps aside (the bars would cut through it).
local hiddenGuis: { ScreenGui } = {}

local function setHudShown(shown: boolean)
	if shown then
		for _, g in hiddenGuis do
			g.Enabled = true
		end
		table.clear(hiddenGuis)
		return
	end
	for _, g in player.PlayerGui:GetChildren() do
		if g:IsA("ScreenGui") and g ~= gui and g.Enabled then
			g.Enabled = false
			table.insert(hiddenGuis, g)
		end
	end
end

local function setBars(amount: number, time: number)
	for _, bar in bars do
		UIKit.tween(bar, time, { Size = UIKit.BarSize(amount * 0.2) }, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)
	end
end

---------------------------------------------------------------------------------------------------
-- Camera
---------------------------------------------------------------------------------------------------

local function nearBox(model: Model): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return root ~= nil and (root.Position - model:GetPivot().Position).Magnitude <= Config.Hatch.RevealMaxDistance
end

-- The close-up shot of the box. It tries angles all round the box and a few heights, and takes the one
-- closest to where the camera already looks from that has a clear view (beds can be full of big cats).
local YAWS = { 0, 30, -30, 60, -60, 90, -90, 120, -120, 150, -150, 180 }
local PITCHES = { 0.5, 0.85, 1.3 } -- height as a share of the distance

local function closeUp(model: Model, zoom: number, from: CFrame): CFrame
	local cf, size = model:GetBoundingBox()
	local center = cf.Position
	local target = center + Vector3.new(0, size.Y * 0.1, 0)
	local away = from.Position - center
	away = Vector3.new(away.X, 0, away.Z)
	if away.Magnitude < 0.1 then
		away = Vector3.new(0, 0, 1)
	end
	local dist = zoom * math.clamp(size.Magnitude / 5, 1, 1.12) -- (wings and crystals on a box don't push the camera away)
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { model, player.Character :: Instance }
	local overlap = OverlapParams.new()
	overlap.FilterType = Enum.RaycastFilterType.Exclude
	overlap.FilterDescendantsInstances = { model, player.Character :: Instance }
	local best, bestScore = nil, math.huge
	for pi, pitch in PITCHES do
		for yi, yaw in YAWS do
			local dir = (CFrame.Angles(0, math.rad(yaw), 0) * away.Unit) * dist + Vector3.new(0, dist * pitch, 0)
			local eye = center + dir
			local look = target - eye
			-- a spherecast can't see what it starts inside, so also check the camera spot itself is free
			local hit = false
			for _, part in workspace:GetPartBoundsInRadius(eye, 1.5, overlap) do
				if part.Transparency < 0.95 then
					hit = true
					break
				end
			end
			if not hit then
				local ignore = { model, player.Character :: Instance }
				for _ = 1, 6 do -- invisible parts (zone bounds, barriers) don't block the view
					params.FilterDescendantsInstances = ignore
					local r = workspace:Spherecast(eye, 1, look.Unit * (look.Magnitude - 1.5), params)
					if not r then
						break
					elseif (r.Instance :: BasePart).Transparency >= 0.95 then
						table.insert(ignore, r.Instance)
					else
						hit = true
						break
					end
				end
			end
			-- prefer: a clear view, then turning the least, then staying low
			local score = (if hit then 100 else 0) + yi + pi * 3
			if score < bestScore then
				best, bestScore = eye, score
			end
		end
		if bestScore < 100 then
			break -- found a clear view at this height
		end
	end
	return CFrame.lookAt(best :: Vector3, target)
end

-- Other boxes' countdown bubbles would float in the close-up: hide them during the show.
local function setTimersShown(shown: boolean)
	local folder = player.PlayerGui:FindFirstChild("HatchTimers")
	if not folder then
		return
	end
	for _, g in folder:GetChildren() do
		if g:IsA("BillboardGui") then
			local adornee = g.Adornee
			local box = adornee and adornee.Parent
			g.Enabled = shown and not (box and box:GetAttribute("Opening"))
		end
	end
end

-- Glides the camera from `from` to `to` over `time` (eased), lifting it in a gentle arc on the way so it
-- passes over signs and the bed's rim instead of through them. The view turns smoothly onto the box.
local function glide(camera: Camera, from: CFrame, to: CFrame, focus: Vector3, time: number, fovFrom: number, fovTo: number)
	local startFocus = from.Position + from.LookVector * (focus - from.Position).Magnitude
	local arc = math.clamp((to.Position - from.Position).Magnitude * 0.25, 2, 10)
	local t0 = os.clock()
	while true do
		local a = math.clamp((os.clock() - t0) / time, 0, 1)
		local e = 0.5 - 0.5 * math.cos(a * math.pi)
		local pos = from.Position:Lerp(to.Position, e) + Vector3.new(0, math.sin(e * math.pi) * arc, 0)
		camera.CFrame = CFrame.lookAt(pos, startFocus:Lerp(focus, e))
		camera.FieldOfView = fovFrom + (fovTo - fovFrom) * e
		if a >= 1 then
			break
		end
		RunService.RenderStepped:Wait()
	end
end

-- After the glide, while the box is still building up: the camera swings slowly round it, creeps closer and trembles
-- more and more.
local function circle(camera: Camera, center: Vector3, box: () -> Vector3?, focus: Vector3, time: number, shake: number, isDone: () -> boolean)
	local offset = camera.CFrame.Position - center
	local t0 = os.clock()
	local look = focus
	local last = t0
	while not isDone() do
		local now = os.clock()
		local a = math.clamp((now - t0) / time, 0, 1)
		look = look:Lerp(box() or center, 1 - math.exp(-math.min(now - last, 0.1) * 3))
		last = now
		local e = 0.5 - 0.5 * math.cos(a * math.pi)
		local eye = center + CFrame.Angles(0, e * Config.BoxShow.Circle, 0) * offset * (1 - 0.12 * a)
		local k = shake * 0.004 * a * a
		camera.CFrame = CFrame.lookAt(eye, look) * CFrame.Angles(math.sin(now * 47) * k, math.sin(now * 39) * k, 0)
		RunService.RenderStepped:Wait()
	end
end

-- From the pop until the card is closed: the camera drifts slowly round the spot where the box was. show.Pull and
-- show.Rise move it back and up for the big shows; jolt() (the moment of the pop) shakes it and punches the view in.
local function orbit(camera: Camera, center: Vector3, show: any, strength: number, punch: number, isDone: () -> boolean): () -> ()
	local offset = camera.CFrame.Position - center
	local look = camera.CFrame.Position + camera.CFrame.LookVector * offset.Magnitude
	local fov = camera.FieldOfView
	local t0, last = os.clock(), os.clock()
	local pull, rise, hit = 1, 0, -10
	task.spawn(function()
		while not isDone() do
			local now = os.clock()
			local ease = 1 - math.exp(-math.min(now - last, 0.1) * 5)
			last = now
			pull += ((if show and show.Close then show.Close / offset.Magnitude elseif show then show.Pull else 1) - pull) * ease
			rise += ((if show then show.Rise else 0) - rise) * ease
			local at = center + Vector3.new(0, rise, 0)
			look = look:Lerp(at, ease)
			local a = math.clamp((now - hit) / 0.45, 0, 1)
			local k = (1 - a) * strength * 0.05
			camera.CFrame = CFrame.lookAt(center + CFrame.Angles(0, (now - t0) * 0.12, 0) * offset * pull + Vector3.new(0, rise * 0.4, 0), look)
				* CFrame.Angles(math.sin(now * 47) * k, math.sin(now * 39) * k, 0)
			camera.FieldOfView = fov - punch * (1 - a) * (1 - a)
			RunService.RenderStepped:Wait()
		end
	end)
	return function()
		hit = os.clock()
	end
end

---------------------------------------------------------------------------------------------------
-- In the world: the build-up and the pop
---------------------------------------------------------------------------------------------------

local function fxPart(pos: Vector3, size: Vector3?): Part
	local p = Instance.new("Part")
	p.Name = "RevealFX"
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Size = size or Vector3.new(0.2, 0.2, 0.2)
	p.Transparency = 1
	p.Position = pos
	p.Parent = workspace
	return p
end

-- The world round the show grows dark, as if night fell (0-1): DayNightController mixes it into the light.
local darkToken = 0
local function setDark(to: number, time: number)
	darkToken += 1
	local token = darkToken
	local from = (Lighting:GetAttribute("ShowDark") :: number?) or 0
	local t0 = os.clock()
	task.spawn(function()
		while token == darkToken do
			local a = math.clamp((os.clock() - t0) / math.max(time, 0.01), 0, 1)
			local v = from + (to - from) * (0.5 - 0.5 * math.cos(a * math.pi))
			Lighting:SetAttribute("ShowDark", if v > 0 then v else nil)
			if a >= 1 then
				break
			end
			RunService.RenderStepped:Wait()
		end
	end)
end

-- The box glows brighter and brighter and the world around it dims.
-- Returns a function that ends the build-up (called at the pop).
local function buildUp(model: Model, s, rarity: string, time: number): () -> ()
	local color = glowColor(rarity)
	local center = model:GetBoundingBox().Position
	local cleanup: { () -> () } = {}

	if s.Glow > 0 then
		local holder = fxPart(center)
		local light = Instance.new("PointLight")
		light.Color = color
		light.Range = 10 + s.Glow * 4
		light.Brightness = 0
		light.Shadows = false
		light.Parent = holder
		TweenService:Create(light, TweenInfo.new(time, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Brightness = s.Glow * 1.2 }):Play()
		table.insert(cleanup, function()
			light.Brightness = s.Glow * 2.4 -- one last burst of light at the pop
			TweenService:Create(light, TweenInfo.new(0.8), { Brightness = 0 }):Play()
			task.delay(0.9, function()
				holder:Destroy()
			end)
		end)
	end

	if s.Darken > 0 then
		setDark(math.min(s.Darken, 1), math.min(time, 2.2))
		table.insert(cleanup, function()
			-- the big shows glow on in the dusk until their card is closed
			setDark(if s.Banner then s.Darken * Config.BoxShow.DarkAfter else 0, 0.7)
		end)
	end

	return function()
		for _, f in cleanup do
			f()
		end
	end
end

-- A beam of light that shoots up into the sky from where the box was.
local function pillar(pos: Vector3, color: Color3)
	local beam = fxPart(pos, Vector3.new(1, 2, 2))
	beam.Shape = Enum.PartType.Cylinder
	beam.Material = Enum.Material.Neon
	beam.Color = color:Lerp(Color3.new(1, 1, 1), 0.3)
	beam.Transparency = 0.25
	local height = 90
	local up = CFrame.Angles(0, 0, math.rad(90))
	beam.CFrame = CFrame.new(pos) * up
	TweenService:Create(beam, TweenInfo.new(0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Size = Vector3.new(height, 4.5, 4.5),
		CFrame = CFrame.new(pos + Vector3.new(0, height / 2, 0)) * up,
	}):Play()
	task.delay(0.5, function()
		TweenService:Create(beam, TweenInfo.new(1.4, Enum.EasingStyle.Sine, Enum.EasingDirection.In), {
			Size = Vector3.new(height, 0.2, 0.2),
			Transparency = 1,
		}):Play()
	end)
	task.delay(2, function()
		beam:Destroy()
	end)
end

---------------------------------------------------------------------------------------------------
-- The new cat in the world
---------------------------------------------------------------------------------------------------

local function setOthersHidden(hidden: boolean)
	if not controllers then
		return
	end
	if controllers.CatPenController and controllers.CatPenController.SetOwnerHidden then
		controllers.CatPenController.SetOwnerHidden(if hidden then player.UserId else nil)
	end
	if controllers.PetController and controllers.PetController.SetHidden then
		controllers.PetController.SetHidden(if hidden then player else nil)
	end
end

-- The cat pops out where the box was, as big as it will be in the bed, facing the camera, and idles there.
-- how.Lift: it appears that many studs up and floats down in how.Time seconds. how.Made gets the model at once.
local function spawnCat(r: Reveal, ground: Vector3, camera: Camera, how: any, skipped: () -> boolean): Model?
	local zoneFolder = CatTemplates:FindFirstChild(r.Zone)
	local template = zoneFolder and zoneFolder:FindFirstChild(r.CatType) :: Model?
	if not template then
		return nil
	end
	local model = template:Clone()
	CatSkin.Apply(model, r.CatType, r.Mutation)
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") then
			d.CanCollide = false
			d.CanQuery = false
			d.CanTouch = false
		end
	end
	local full = Util.GetCatScale({ Type = r.CatType, Weight = r.Weight, Rarity = r.Rarity, Zone = r.Zone } :: any)
	local toCam = camera.CFrame.Position - ground
	local yaw = math.atan2(-toCam.X, -toCam.Z) -- cat models face -Z
	local lift: number = how.Lift or 0
	local home = CFrame.new(ground) * CFrame.Angles(0, yaw, 0)
	local base = home * CFrame.new(0, lift, 0)
	local rootH = (template:GetAttribute("RootHeight") :: number?) or 6.2
	model:ScaleTo(full * 0.1)
	model:PivotTo(base * CFrame.new(0, rootH * full * 0.1, 0))
	model.Name = "RevealCat"
	model.Parent = workspace
	if how.Made then
		how.Made(model)
	end
	-- a soft light from the camera's side, so it stands out in the dark (rare boxes)
	if settings(r.Rarity).Darken > 0 then
		local lamp = Instance.new("PointLight")
		lamp.Color, lamp.Brightness, lamp.Range, lamp.Shadows = Color3.fromRGB(255, 244, 228), Config.BoxShow.CatLight, 22, false
		local spot = fxPart(ground + Vector3.new(toCam.X, 0, toCam.Z).Unit * 6 + Vector3.new(0, 5, 0))
		lamp.Parent = spot
		model.Destroying:Once(function()
			spot:Destroy()
		end)
	end
	-- grow in with a bounce
	local t0 = os.clock()
	local grow = 0.4
	while os.clock() - t0 < grow do
		local a = (os.clock() - t0) / grow
		local k = TweenService:GetValue(a, Enum.EasingStyle.Back, Enum.EasingDirection.Out)
		local s = math.max(0.05, full * k)
		model:ScaleTo(s)
		model:PivotTo(base * CFrame.new(0, rootH * s + math.sin(a * math.pi) * 2 * full * 4, 0))
		RunService.RenderStepped:Wait()
	end
	model:ScaleTo(full)
	model:PivotTo(base * CFrame.new(0, rootH * full, 0))
	local pen = controllers and controllers.CatPenController
	if pen and pen.AddPreview then
		pen.AddPreview(model, base, 0) -- sits, licks a paw, looks round on the spot
		if lift > 0 then
			local time = math.max((how.Time or 1) - grow, 0.1)
			t0 = os.clock()
			while model.Parent do
				local a = if skipped() then 1 else math.min((os.clock() - t0) / time, 1)
				pen.SetPreviewFrame(model, home * CFrame.new(0, lift * (1 - BoxShow.Settle(a)), 0))
				if a >= 1 then
					break
				end
				RunService.RenderStepped:Wait()
			end
		end
	end
	return model
end

-- The same cat as the giant (or the dark shape) in the show's own world (ShowWorld)
local function starCat(r: Reveal, tall: number): any
	local zoneFolder = CatTemplates:FindFirstChild(r.Zone)
	local template = zoneFolder and zoneFolder:FindFirstChild(r.CatType) :: Model?
	if not template then
		return nil
	end
	local model = template:Clone()
	CatSkin.Apply(model, r.CatType, r.Mutation)
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") then
			d.CanCollide, d.CanQuery, d.CanTouch, d.CastShadow = false, false, false, false
		elseif d:IsA("PointLight") then
			d.Enabled = false
		end
	end
	model:ScaleTo(model:GetScale() * tall / math.max(model:GetExtentsSize().Y, 0.1))
	model.Name = "StarCat"
	local rootH = ((template:GetAttribute("RootHeight") :: number?) or 6.2) * model:GetScale()
	local pen = controllers and controllers.CatPenController
	local moving = false
	return {
		Model = model,
		Place = function(cf: CFrame)
			if not moving then
				moving = true
				model:PivotTo(cf * CFrame.new(0, rootH, 0))
				if pen and pen.AddPreview then
					pen.AddPreview(model, cf, 0)
				end
			elseif pen and pen.SetPreviewFrame then
				pen.SetPreviewFrame(model, cf)
			end
		end,
		Drop = function()
			if pen and pen.RemovePreview then
				pen.RemovePreview(model)
			end
			model:Destroy()
		end,
	}
end

-- After the card, when the bed had room: a happy hop with a turn, and it stays (the real one takes its place).
local function landInBed(model: Model)
	if controllers and controllers.CatPenController then
		controllers.CatPenController.RemovePreview(model)
	end
	local start, scale = model:GetPivot(), model:GetScale()
	local t0 = os.clock()
	while os.clock() - t0 < 0.5 do
		local a = (os.clock() - t0) / 0.5
		model:PivotTo(start * CFrame.new(0, math.sin(a * math.pi) * 10 * scale, 0) * CFrame.Angles(0, a * math.pi * 2, 0))
		RunService.RenderStepped:Wait()
	end
	model:Destroy()
	setOthersHidden(false)
	if controllers and controllers.SoundController then
		controllers.SoundController.Play("Place")
	end
end

-- After the card: the cat hops, then flies into the Inventory button, shrinking as it goes.
local function flyToInventory(model: Model, camera: Camera)
	if controllers and controllers.CatPenController and controllers.CatPenController.RemovePreview then
		controllers.CatPenController.RemovePreview(model)
	end
	local inv = controllers and controllers.InventoryController
	local start = model:GetPivot()
	local scale = model:GetScale()
	-- where the button is, seen through the camera, a few studs in front of it
	local function target(): Vector3
		local screen = if inv and inv.ButtonCenter then inv.ButtonCenter() else camera.ViewportSize * Vector2.new(0.95, 0.5)
		local inset = GuiService:GetGuiInset()
		local ray = camera:ViewportPointToRay(screen.X + inset.X, screen.Y + inset.Y)
		return ray.Origin + ray.Direction * 7
	end
	-- a happy hop first
	local hop = 0.35
	local t0 = os.clock()
	while os.clock() - t0 < hop do
		local a = (os.clock() - t0) / hop
		model:PivotTo(start * CFrame.new(0, math.sin(a * math.pi) * 2.2 * scale * 4, 0) * CFrame.Angles(0, a * math.pi * 2, 0))
		RunService.RenderStepped:Wait()
	end
	-- then whoosh along an arc into the button
	local fly = 0.6
	t0 = os.clock()
	local from = start.Position
	while os.clock() - t0 < fly do
		local a = (os.clock() - t0) / fly
		local e = a * a * (3 - 2 * a)
		local to = target()
		local pos = from:Lerp(to, e) + Vector3.new(0, math.sin(e * math.pi) * 4, 0)
		model:ScaleTo(math.max(0.02, scale * (1 - 0.85 * e)))
		model:PivotTo(CFrame.new(pos) * start.Rotation * CFrame.Angles(0, e * math.pi * 3, 0))
		RunService.RenderStepped:Wait()
	end
	model:Destroy()
	if inv and inv.Bump then
		inv.Bump()
	end
	if controllers.SoundController then
		controllers.SoundController.Play("Place")
	end
end

---------------------------------------------------------------------------------------------------
-- On screen: banner, confetti, card
---------------------------------------------------------------------------------------------------

-- The rarity's name slams onto the screen ("LEGENDARY!"), shimmers, then floats away.
local function banner(rarity: string)
	local color = rarityColor(rarity)
	local label = new("TextLabel", {
		Name = "Banner", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.24), Size = UDim2.fromScale(0.7, 0.18), -- (above the cat)
		
		BackgroundTransparency = 1, TextScaled = true, Text = string.upper(rarity) .. "!", TextColor3 = C.White, ZIndex = 9, Parent = gui,
	}, {
		new("UIScale", { Name = "Scale", Scale = 3 }),
		UIKit.textStroke(if rarity == "Secret" then Color3.fromRGB(200, 180, 255) else color:Lerp(Color3.new(0, 0, 0), 0.45), 5),
		new("UIGradient", {
			Name = "Shine",
			Color = ColorSequence.new({
				ColorSequenceKeypoint.new(0, glowColor(rarity)),
				ColorSequenceKeypoint.new(0.45, glowColor(rarity)),
				ColorSequenceKeypoint.new(0.5, Color3.new(1, 1, 1)),
				ColorSequenceKeypoint.new(0.55, glowColor(rarity)),
				ColorSequenceKeypoint.new(1, glowColor(rarity)),
			}),
			Offset = Vector2.new(-1, 0),
		}),
	})
	local scale = label:FindFirstChild("Scale") :: UIScale
	UIKit.tween(scale, 0.3, { Scale = 1 }, Enum.EasingStyle.Back, Enum.EasingDirection.Out)
	UIKit.tween(label:FindFirstChild("Shine") :: UIGradient, 0.9, { Offset = Vector2.new(1, 0) }, Enum.EasingStyle.Sine)
	task.wait(1.1)
	UIKit.tween(label, 0.35, { Position = UDim2.fromScale(0.5, 0.3), TextTransparency = 1 }, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
	local stroke = label:FindFirstChildOfClass("UIStroke")
	if stroke then
		UIKit.tween(stroke, 0.35, { Transparency = 1 })
	end
	task.delay(0.4, function()
		label:Destroy()
	end)
end

local CONFETTI = {
	Color3.fromRGB(255, 150, 190), Color3.fromRGB(255, 214, 90), Color3.fromRGB(150, 226, 196),
	Color3.fromRGB(196, 176, 255), Color3.fromRGB(140, 200, 255), Color3.new(1, 1, 1),
}

-- Paper confetti raining down behind the card, in pastel colors and the rarity's own color.
local function confetti(count: number, color: Color3)
	local rng = Random.new()
	for i = 1, count do
		local piece = new("Frame", {
			Name = "Confetti", AnchorPoint = Vector2.new(0.5, 0.5), Active = false,
			Position = UDim2.new(rng:NextNumber(0.05, 0.95), 0, -0.05, -rng:NextNumber(0, 120)),
			Size = UDim2.fromOffset(rng:NextInteger(8, 12), rng:NextInteger(12, 18)),
			Rotation = rng:NextNumber(0, 360),
			BackgroundColor3 = if rng:NextNumber() < 0.35 then color else CONFETTI[rng:NextInteger(1, #CONFETTI)],
			ZIndex = 2, Parent = gui,
		}, { UIKit.corner(UDim.new(0, 3)) })
		local fall = rng:NextNumber(2.4, 3.8)
		local drift = rng:NextNumber(-0.12, 0.12)
		UIKit.tween(piece, fall, {
			Position = piece.Position + UDim2.new(drift, 0, 1.15, 0),
			Rotation = piece.Rotation + rng:NextNumber(-540, 540),
		}, Enum.EasingStyle.Sine, Enum.EasingDirection.In)
		task.delay(fall, function()
			piece:Destroy()
		end)
		if i % 12 == 0 then
			task.wait(0.05) -- in a few quick waves rather than all at once
		end
	end
end

-- Little stars that twinkle round the card (Epic and up).
local function twinkles(parent: Instance, color: Color3, count: number)
	local spots = {
		Vector2.new(-0.12, 0.1), Vector2.new(1.12, 0.18), Vector2.new(-0.1, 0.62), Vector2.new(1.1, 0.7),
		Vector2.new(0.08, 1.06), Vector2.new(0.92, 1.04), Vector2.new(1.16, 0.42), Vector2.new(-0.15, 0.38),
	}
	for i = 1, math.min(count, #spots) do
		local star = new("TextLabel", {
			AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(spots[i].X, spots[i].Y), Size = UDim2.fromOffset(34, 34),
			BackgroundTransparency = 1, TextScaled = true, Text = "✦", TextColor3 = color:Lerp(Color3.new(1, 1, 1), 0.35), ZIndex = 6, Parent = parent,
		}, { new("UIScale", { Name = "Scale", Scale = 0 }) })
		local sc = star:FindFirstChild("Scale") :: UIScale
		local phase = i * 0.7
		task.spawn(function()
			while star.Parent do
				local t = os.clock() + phase
				sc.Scale = 0.55 + 0.45 * math.abs(math.sin(t * 2.2))
				star.Rotation = math.sin(t) * 20
				RunService.RenderStepped:Wait()
			end
		end)
	end
end

local function catPreview(parent: Instance, r: Reveal): ViewportFrame
	local vp = new("ViewportFrame", {
		Name = "Cat", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 34),
		Size = UDim2.fromOffset(250, 176), Ambient = Color3.fromRGB(205, 205, 205), LightColor = Color3.new(1, 1, 1),
		LightDirection = Vector3.new(-1, -1, -1), ZIndex = 4, Parent = parent,
	}) :: ViewportFrame
	local zoneFolder = CatTemplates:FindFirstChild(r.Zone)
	local template = zoneFolder and zoneFolder:FindFirstChild(r.CatType) :: Model?
	if not template then
		return vp
	end
	local model = template:Clone()
	CatSkin.Apply(model, r.CatType, r.Mutation)
	for _, d in model:GetDescendants() do
		if d:IsA("BillboardGui") or d:IsA("ParticleEmitter") or d:IsA("Beam") or d:IsA("Highlight") or d:IsA("BaseScript") then
			d:Destroy()
		end
	end
	-- a WorldModel lets the cat's joints move, so it plays its bed idles (CatPenController.AddPreview)
	local world = new("WorldModel", { Parent = vp })
	-- turned to face the camera a little from the side, like the inventory cards
	local FACE = math.rad(200)
	local height = ((model:GetAttribute("RootHeight") :: number?) or 6.2) * model:GetScale()
	model:PivotTo(CFrame.new(0, height, 0) * CFrame.Angles(0, FACE, 0))
	model.Parent = world
	local cf, size = model:GetBoundingBox()
	local camera = new("Camera", { FieldOfView = 30, Parent = vp }) :: Camera
	-- a little room around it for stretches and paw licks
	local dist = size.Magnitude / 2 / math.tan(math.rad(15)) * 0.8
	-- cat models face +Z after the turn: the camera sits in front of them
	camera.CFrame = CFrame.lookAt(cf.Position + Vector3.new(0, size.Y * 0.18, dist), cf.Position - Vector3.new(0, size.Y * 0.05, 0))
	vp.CurrentCamera = camera
	if controllers and controllers.CatPenController and controllers.CatPenController.AddPreview then
		controllers.CatPenController.AddPreview(model, CFrame.new(), FACE)
	end
	return vp
end

local function rays(parent: Instance, count: number, color: Color3)
	local holder = new("Frame", {
		Name = "Rays", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(0, 0),
		BackgroundTransparency = 1, ZIndex = 1, Parent = parent,
	})
	for i = 1, count do
		new("Frame", {
			AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(34, 900), Rotation = (i - 1) * 180 / count,
			BackgroundColor3 = color:Lerp(Color3.new(1, 1, 1), 0.35), ZIndex = 1, Parent = holder,
		}, {
			UIKit.corner(UDim.new(0.5, 0)),
			new("UIGradient", {
				Rotation = 90,
				Transparency = NumberSequence.new({
					NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.5, 0.35), NumberSequenceKeypoint.new(1, 1),
				}),
			}),
		})
	end
	local t0 = os.clock()
	local conn
	conn = RunService.RenderStepped:Connect(function()
		if not holder.Parent then
			conn:Disconnect()
			return
		end
		holder.Rotation = (os.clock() - t0) * 14
	end)
	return holder
end

-- Shows the card and returns once the player has closed it (the button, Enter, or the gamepad's A).
-- toInventory: the card flies into the Inventory button when it closes (no 3D cat to do it).
local function showCard(r: any, toInventory: boolean?)
	local s = settings(r.Rarity)
	local color = rarityColor(r.Rarity)
	local cat = { Type = r.CatType, Weight = r.Weight, Rarity = r.Rarity, Zone = r.Zone, Best = r.Best, Mutation = r.Mutation }
	local variant = r.Mutation and Config.Mutations[r.Mutation] 

	local root = new("Frame", {
		Name = "Reveal", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.52), Size = UDim2.fromOffset(300, 384),
		BackgroundTransparency = 1, ZIndex = 3, Parent = gui,
	}, { new("UIScale", { Name = "Scale", Scale = 0 }) })
	if s.Rays > 0 then
		rays(root, s.Rays, glowColor(r.Rarity))
	end

	local borderColor = if r.Rarity == "Divine" then Color3.fromRGB(240, 200, 90) elseif r.Rarity == "Common" then Color3.fromRGB(190, 190, 205) else color
	local border = UIKit.stroke(borderColor, 5)
	local card = new("Frame", {
		Name = "Card", Size = UDim2.fromScale(1, 1), BackgroundColor3 = C.Cream, ZIndex = 3, Parent = root,
	}, {
		UIKit.corner(UDim.new(0, 28)),
		border,
		UIKit.gradient(C.White, C.Cream:Lerp(color, 0.18)),
	})
	-- Legendary and up: a band of light runs round the border
	if s.Banner then
		border.Color = Color3.new(1, 1, 1)
		local shine = new("UIGradient", {
			Color = ColorSequence.new({
				ColorSequenceKeypoint.new(0, borderColor), ColorSequenceKeypoint.new(0.4, borderColor),
				ColorSequenceKeypoint.new(0.5, Color3.new(1, 1, 1)), ColorSequenceKeypoint.new(0.6, borderColor),
				ColorSequenceKeypoint.new(1, borderColor),
			}),
			Parent = border,
		}) :: UIGradient
		task.spawn(function()
			while shine.Parent and card.Parent do
				shine.Rotation = (os.clock() * 90) % 360
				RunService.RenderStepped:Wait()
			end
		end)
	end
	local ears = UIKit.CatEars(C.Cream, color:Lerp(C.White, 0.45), 54)
	ears.Parent = card
	if s.Rays > 0 then
		twinkles(root, glowColor(r.Rarity), math.floor(s.Rays / 2))
	end

	-- rarity pill on the top edge
	local pill = new("Frame", {
		Name = "Rarity", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0), Size = UDim2.fromOffset(0, 36),
		AutomaticSize = Enum.AutomaticSize.X, BackgroundColor3 = if r.Rarity == "Divine" then Color3.fromRGB(245, 200, 80) else color,
		ZIndex = 5, Parent = card,
	}, {
		UIKit.corner(UDim.new(0.5, 0)),
		UIKit.stroke(C.White, 3),
		new("UIPadding", { PaddingLeft = UDim.new(0, 18), PaddingRight = UDim.new(0, 18) }),
	})
	new("TextLabel", {
		BackgroundTransparency = 1, Size = UDim2.fromScale(0, 1), AutomaticSize = Enum.AutomaticSize.X, TextSize = 22,
		Text = r.Rarity, TextColor3 = C.White, ZIndex = 6, Parent = pill,
	}, { UIKit.textStroke(color:Lerp(Color3.new(0, 0, 0), 0.35), 2) })

	catPreview(card, r)
	-- Gold, Diamond or Rainbow: what it multiplies, over the picture's corner
	if variant then
		local tag = new("TextLabel", {
			Name = "Variant", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 0, 207), Size = UDim2.fromOffset(170, 26), TextScaled = true, ZIndex = 6,
			BackgroundColor3 = variant.Color, TextColor3 = C.White, Text = string.format("%s %s x%s Bells", variant.Icon, variant.Name, tostring(variant.Income)), Parent = card,
		}, { UIKit.corner(UDim.new(0.5, 0)), UIKit.stroke(C.White, 2), UIKit.textStroke(Color3.fromRGB(70, 60, 90), 1.5), new("UIPadding", { PaddingTop = UDim.new(0, 3), PaddingBottom = UDim.new(0, 3) }) })
		if variant.Fades then
			tag:AddTag("RainbowTint")
		end
	end

	new("TextLabel", {
		Name = "CatName", BackgroundTransparency = 1, Position = UDim2.fromOffset(12, 208), Size = UDim2.new(1, -24, 0, 40),
		TextScaled = true, Text = Util.GetCatName(cat), TextColor3 = textColor(r.Rarity), ZIndex = 4, Parent = card,
	}, { UIKit.textStroke(C.White, 3) })
	new("TextLabel", {
		Name = "Stats", BackgroundTransparency = 1, Position = UDim2.fromOffset(12, 250), Size = UDim2.new(1, -24, 0, 28),
		TextSize = 24, Text = string.format("⚖️ %s   🔔 %s/s", Util.FormatWeight(r.Weight), Util.FormatIncome(Util.GetCatIncome(cat))),
		TextColor3 = C.Brown, ZIndex = 4, Parent = card,
	})
	new("TextLabel", {
		Name = "Hint", BackgroundTransparency = 1, Position = UDim2.fromOffset(12, 284), Size = UDim2.new(1, -24, 0, 22),
		-- a new kind of cat also shows its Index reward (waiting in the Index, Config.Index)
		TextSize = 17, TextColor3 = C.PinkDark, ZIndex = 4, Parent = card,
		Text = if r.New and r.CatType
			then string.format("Index: 🔔 +%s  +%s Speed",
				Util.FormatNumber(math.floor(Util.GetCatIncome(cat) / (if variant then variant.Income else 1) * Config.Index.BellsSeconds)), Util.FormatNumber(Util.IndexSpeedReward(r.CatType)))
			elseif r.Hint then r.Hint
			elseif r.ToBed then "In your bed, earning Bells! 🛏️"
			else "Sent to your inventory 🐾",
	})

	-- the player closes it
	local done = false
	local close = UIKit.Button("Yay! 🐾", C.Pink, C.PinkDark, UDim2.fromOffset(160, 48))
	close.Name = "Close"
	close.AnchorPoint = Vector2.new(0.5, 1)
	close.Position = UDim2.new(0.5, 0, 1, -16)
	close.ZIndex = 6
	close.Parent = card
	for _, d in close:GetDescendants() do
		if d:IsA("GuiObject") then
			d.ZIndex = 7
		end
	end
	close.Activated:Connect(function()
		done = true
	end)
	local keys = UserInputService.InputBegan:Connect(function(input, processed)
		if not processed and (input.KeyCode == Enum.KeyCode.Return or input.KeyCode == Enum.KeyCode.KeypadEnter or input.KeyCode == Enum.KeyCode.ButtonA) then
			done = true
		end
	end)

	-- first time this cat has been found: a ribbon over the card
	local giant = not Config.CatById[r.CatType].Mother and Util.BigShare(r.Rarity, r.Weight or 0) >= Config.CatSize.HugeFrom
	if r.New or r.Ribbon or variant or giant then
		local ribbon = new("Frame", {
			Name = "NewCat", AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 0, -36), Size = UDim2.fromOffset(0, 46),
			AutomaticSize = Enum.AutomaticSize.X, Rotation = 0, BackgroundColor3 = C.PinkDark, ZIndex = 8, Parent = root,
		}, {
			UIKit.corner(UDim.new(0.5, 0)),
			UIKit.stroke(C.White, 4),
			UIKit.gradient(C.Pink, C.PinkDark),
			new("UIPadding", { PaddingLeft = UDim.new(0, 22), PaddingRight = UDim.new(0, 22) }),
			new("UIScale", { Name = "Scale", Scale = 0 }),
		})
		new("TextLabel", {
			BackgroundTransparency = 1, Size = UDim2.fromScale(0, 1), AutomaticSize = Enum.AutomaticSize.X, TextSize = 28,
			Text = r.Ribbon or if variant then string.format("%s %s CAT! %s", variant.Icon, string.upper(variant.Name), variant.Icon) elseif giant then "🐾 GIANT CAT! 🐾" else "✨ NEW CAT FOUND! ✨", TextColor3 = C.White, ZIndex = 9, Parent = ribbon,
		}, { UIKit.textStroke(Color3.fromRGB(170, 50, 100), 2.5) })
		task.delay(0.45, function()
			if not ribbon.Parent then
				return
			end
			UIKit.tween(ribbon:FindFirstChild("Scale") :: UIScale, 0.45, { Scale = 1 }, Enum.EasingStyle.Back)
			if controllers and controllers.SoundController then
				controllers.SoundController.Play("Purchase")
			end
			-- a happy little wiggle while it waits, evenly to both sides of level
			task.wait(0.5)
			local t0 = os.clock()
			while ribbon.Parent do
				ribbon.Rotation = math.sin((os.clock() - t0) * 3) * 4
				RunService.RenderStepped:Wait()
			end
		end)
	end

	-- pop in (rarer cats pop in a touch bigger)
	local scale = root:FindFirstChild("Scale") :: UIScale
	-- (smaller on phones, so the ribbon above it still fits)
	local peak = (1 + 0.04 * (s.Rays / 4)) * math.min(1, workspace.CurrentCamera.ViewportSize.Y / 660)
	UIKit.tween(scale, 0.5, { Scale = peak }, Enum.EasingStyle.Back, Enum.EasingDirection.Out)
	if UserInputService.GamepadEnabled then
		GuiService.SelectedObject = close
	end

	while not done do
		task.wait()
	end
	keys:Disconnect()
	if GuiService.SelectedObject == close then
		GuiService.SelectedObject = nil
	end
	local inv = controllers and controllers.InventoryController
	if toInventory and inv and inv.ButtonCenter then
		local at = inv.ButtonCenter() + GuiService:GetGuiInset() -- this gui ignores the inset
		UIKit.tween(root, 0.45, { Position = UDim2.fromOffset(at.X, at.Y), Rotation = 25 }, Enum.EasingStyle.Back, Enum.EasingDirection.In)
		local out = UIKit.tween(scale, 0.45, { Scale = 0.05 }, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
		out.Completed:Wait()
		root:Destroy()
		if inv.Bump then
			inv.Bump()
		end
		return
	end
	local out = UIKit.tween(scale, 0.22, { Scale = 0 }, Enum.EasingStyle.Back, Enum.EasingDirection.In)
	out.Completed:Wait()
	root:Destroy()
end

---------------------------------------------------------------------------------------------------
-- The show
---------------------------------------------------------------------------------------------------

-- The player stays put while their box opens (owner request 2026-12-19): the character's root is anchored
-- (it's the client's own character, so this replicates) until the show ends. Only for the cutscene: a
-- player away from their bed keeps moving (owner request 2026-12-20). Someone in the air first drops to
-- the ground (their sideways motion stopped), so they don't hang floating while the box opens.
local lockToken = 0
local holding = false -- only undo an anchor this controller set (fishing rides anchor too)
local function lockPlayer(locked: boolean)
	if not locked and not holding then
		return
	end
	holding = locked
	lockToken += 1
	local token = lockToken
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid:Move(Vector3.zero)
	end
	if not root then
		return
	end
	if not locked then
		root.Anchored = false
		return
	end
	task.spawn(function()
		local t0 = os.clock()
		while token == lockToken and humanoid and humanoid.FloorMaterial == Enum.Material.Air and os.clock() - t0 < Config.Hatch.LandWait do
			local v = root.AssemblyLinearVelocity
			root.AssemblyLinearVelocity = Vector3.new(0, math.min(v.Y, 0), 0)
			task.wait()
		end
		if token == lockToken then
			root.AssemblyLinearVelocity = Vector3.zero
			root.Anchored = true
		end
	end)
end

local current: any = nil -- the show that is running
local ORDER = {}
for i, rarity in Config.Rarities do
	ORDER[i] = rarity.Name
end

local function play(r: Reveal)
	local s = settings(r.Rarity)
	local model = r.Model
	local color = glowColor(r.Rarity)
	if controllers and controllers.InventoryController and controllers.InventoryController.IsOpen() then
		controllers.InventoryController.Close()
	end

	local camera = workspace.CurrentCamera
	-- (a ride on the ferry has the camera itself: then only the card)
	local cinematic = model.Parent ~= nil and not player:GetAttribute("Sailing")
	local far = cinematic and not nearBox(model)
	if cinematic and not far then
		lockPlayer(true)
	end
	local skipping = false
	local startCF, startFov = camera.CFrame, camera.FieldOfView
	local backCF = startCF
	if far then
		-- cut to the bed: the camera starts a little way off on the plaza's side and glides in from there
		curtain(true, 0.2)
		local at = model:GetPivot().Position
		local out = (Config.Hatch.FarFrom - at) * Vector3.new(1, 0, 1)
		startCF = CFrame.lookAt(at + (if out.Magnitude > 1 then out.Unit else Vector3.zAxis) * 26 + Vector3.new(0, 13, 0), at)
		camera.CameraType = Enum.CameraType.Scriptable
		camera.CFrame = startCF
		task.spawn(curtain, false, 0.35)
	end
	local left = math.max(0.4, r.OpenTime - (os.clock() - r.Started))
	-- where it stands (it hops, leaps and floats about while it opens)
	local stand = controllers and controllers.HatchController and controllers.HatchController.BaseOf(model) :: CFrame?
	local popPos = if stand then stand.Position else model.Parent and model:GetBoundingBox().Position
	local ground: Vector3? = popPos and popPos - Vector3.new(0, model.PrimaryPart and model.PrimaryPart.Size.Y / 2 or 1.4, 0)
	local endBuildUp: (() -> ())? = nil
	local show: any = nil
	local popped, closed = false, false
	local step = table.find(ORDER, r.Rarity) or 1
	local glass: any = nil -- the rim of light and the rushing lines on the screen
	local spare: Model? = nil -- a copy of the box for the show's own world (the server takes the real one away)

	if cinematic and popPos and ground then
		camera.CameraType = Enum.CameraType.Scriptable
		setTimersShown(false)
		setHudShown(false)
		setOthersHidden(true)
		local shot = closeUp(model, s.Zoom, startCF)
		local focus = shot.Position + shot.LookVector * 10
		setSkip(function()
			if skipping then
				return
			end
			skipping = true
			skipButton.Visible = false
			if show then
				show.Skip()
			end
			if model.Parent then
				ReplicatedStorage.Remotes.SkipOpen:FireServer(model:GetAttribute("HatchId"))
			end
		end)
		if step >= 3 then
			glass = ShowWorld.Glass(gui)
			glass.Edge.ImageColor3 = color
			UIKit.tween(glass.Edge, left, { ImageTransparency = math.max(0.75 - step * 0.05, 0.3) }, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
		end
		if ShowWorld.Has(r.Rarity) then
			local copy = model:Clone()
			for _, tag in copy:GetTags() do
				copy:RemoveTag(tag)
			end
			for _, d in copy:GetDescendants() do
				if d:IsA("ProximityPrompt") or d:IsA("BillboardGui") or d:IsA("BaseScript") then
					d:Destroy()
				end
			end
			spare = copy
		end
		show = BoxShow.Begin({ Rarity = r.Rarity, Color = color, Time = left, Ground = ground, Camera = camera, Gui = gui, Box = model })
		current = show
		task.spawn(function()
			-- the big shows leave time to swing round the box
			local gliding = if s.Banner then math.min(left * 0.4, 1.8) else left
			glide(camera, startCF, shot, focus, gliding, startFov, startFov - 8)
			circle(camera, popPos, function()
				local body = model.PrimaryPart
				return body and body.Position
			end, focus, math.max(left - gliding, 0.1), s.Shake, function()
				return popped or current ~= show
			end)
		end)
		if s.Dim > 0 then
			setBars(s.Dim, math.min(left, 1.2))
		end
		endBuildUp = buildUp(model, s, r.Rarity, left)
	end

	-- wait for the pop (the server removes the box when it opens)
	local t0 = os.clock()
	while model.Parent and os.clock() - t0 < left + 3 do
		task.wait()
	end

	-- the pop: the flash, the sparkles, the light (each show picks its moment)
	popped = true
	local jolt: (() -> ())? = nil
	local boomed = false
	local function boom()
		if boomed then
			return
		end
		boomed = true
		if endBuildUp then
			endBuildUp()
		end
		if jolt then
			jolt()
		end
		if popPos then
			if controllers and controllers.EffectsController then
				controllers.EffectsController.BoxPop(popPos, color, s.Burst, s.Rays > 0)
			end
			if cinematic and s.Pillar then
				pillar(ground or popPos, color) -- (from the ground, not the box's middle: it looked like it floated)
			end
		end
		if s.Flash > 0 then
			flash.BackgroundColor3 = Color3.fromRGB(255, 252, 240):Lerp(color, if s.Banner then 0.25 else 0)
			flash.BackgroundTransparency = 1 - s.Flash * 0.85
			UIKit.tween(flash, 0.6 + s.Flash * 0.5, { BackgroundTransparency = 1 }, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)
		end
		if s.Confetti > 0 then
			task.spawn(confetti, s.Confetti, glowColor(r.Rarity))
		end
		if s.Banner and controllers and controllers.SoundController then
			controllers.SoundController.Play("Event") -- a little fanfare for Legendary and up
		end
		-- a ring that races over the ground, a burst of spikes, lines rushing in: stronger with every step
		if cinematic and ground then
			ShowWorld.Shock(workspace, CFrame.new(ground + Vector3.new(0, 0.4, 0)), color, 9 + step * 3.5, 0.5 + step * 0.03)
			if step >= 3 then
				ShowWorld.Spikes(workspace, ground + Vector3.new(0, 1.6, 0), color:Lerp(C.White, 0.35), 4 + step, 0.32)
			end
			if step >= 4 then
				task.delay(0.13, ShowWorld.Shock, workspace, CFrame.new(ground + Vector3.new(0, 1.4, 0)), C.White, 6 + step * 2.4, 0.5)
			end
		end
		if glass then
			ShowWorld.Rush(glass, color:Lerp(C.White, 0.5), 0.45)
			UIKit.tween(glass.Edge, 0.9, { ImageTransparency = 1 })
			task.delay(1, glass.Gui.Destroy, glass.Gui)
			glass = nil
		end
	end
	local shown: Model? = nil
	local seen = false -- the show in its own world was watched to the end
	if show and popPos and ground then
		RunService.RenderStepped:Wait() -- (circle lets go of the camera)
		-- Legendary and up: off to the show's own world first; the pop happens when it comes back
		if spare and not skipping then
			if glass then
				glass.Edge.ImageTransparency = 1
			end
			seen = ShowWorld.Run({
				Rarity = r.Rarity, Color = color, Camera = camera, Gui = gui, At = ground + Vector3.new(0, Config.ShowWorld.Height, 0), Fish = false,
				Box = function()
					return spare
				end,
				Star = function(tall: number)
					return starCat(r, tall)
				end,
				Bars = function(open: boolean)
					setBars(if open then 0.12 else s.Dim, 0.35)
				end,
				Play = function(name: string)
					if controllers and controllers.SoundController then
						controllers.SoundController.Play(name)
					end
				end,
				Over = function()
					return skipping or current ~= show
				end,
			})
		end
		jolt = orbit(camera, popPos, show, s.Shake, if s.Flash > 0 then 4 + s.Flash * 8 else 2, function()
			return closed or current ~= show -- (or called off after an error)
		end)
		local tap = UserInputService.InputBegan:Connect(function(input)
			local kind = input.UserInputType
			if s.Banner and (kind == Enum.UserInputType.Touch or kind == Enum.UserInputType.MouseButton1
				or input.KeyCode == Enum.KeyCode.E or input.KeyCode == Enum.KeyCode.ButtonA) then
				show.Skip()
			end
		end)
		local ok, err = pcall(show.Pop, {
			Boom = boom,
			-- the cat comes out right where the box was, before the name and the card (owner request 2026-12-19)
			Spawn = function(how)
				task.spawn(function()
					shown = spawnCat(r, ground :: Vector3, camera, how or {}, show.Skipped)
				end)
			end,
		})
		tap:Disconnect()
		if not ok then
			warn("[BoxShow] " .. tostring(err))
		end
	end
	boom()
	if show and shown and (shown :: Model).Parent and popPos and ground then
		-- a last close look at the new cat, under its rarity's name
		local tall = (shown :: Model):GetExtentsSize().Y
		show.Close = math.max(tall * Config.BoxShow.CatView, 7)
		show.Rise = tall * 0.62 - (popPos.Y - ground.Y)
	end
	if spare then
		spare:Destroy()
	end
	-- (its name already stood in the show's own world; the Secret kept it to itself)
	if s.Banner and not skipping and (not seen or r.Rarity == "Secret") then
		banner(r.Rarity)
	end
	setSkip(nil) -- (the card has its own button)

	local toBed = player:GetAttribute("HatchedToBed") == true -- (its place in the bed was free, PenService.HatchToCat)
	;(r :: any).ToBed = toBed
	showCard(r, not cinematic and not toBed)
	closed = true
	if cinematic then
		setDark(0, 0.8)
	end
	if show then
		show.End()
		current = nil
	end
	RunService.RenderStepped:Wait()
	-- it hops and flies into the Inventory button (the button shows again for it)
	if shown and (shown :: Model).Parent then
		local invGui = player.PlayerGui:FindFirstChild("InventoryGui") :: ScreenGui?
		if invGui then
			invGui.Enabled = true
		end
		if toBed then
			landInBed(shown :: Model)
		else
			flyToInventory(shown :: Model, camera)
		end
	end

	-- back to the player
	if s.Dim > 0 then
		setBars(0, 0.5)
	end
	if cinematic then
		if far then
			curtain(true, 0.2)
			camera.CFrame, camera.FieldOfView = backCF, startFov
			if #queue == 0 then
				ReplicatedStorage.Remotes.SkipOpen:FireServer(false) -- (its surroundings may unload again)
			end
			task.spawn(curtain, false, 0.35)
		else
			local here = camera.CFrame
			local focus = here.Position + here.LookVector * 10
			-- glide back along the same arc, looking where the player's camera looked
			local backFocus = startCF.Position + startCF.LookVector * (focus - startCF.Position).Magnitude
			glide(camera, here, startCF, backFocus, if skipping then 0.4 else 0.8, camera.FieldOfView, startFov)
		end
		camera.CameraType = Enum.CameraType.Custom
		setTimersShown(true)
		setHudShown(true)
		setOthersHidden(false)
	end
	lockPlayer(false)
end

local function runQueue()
	if busy then
		return
	end
	busy = true
	while #queue > 0 do
		local r = table.remove(queue, 1) :: Reveal
		local ok, err = pcall(play, r)
		if not ok then
			warn("[RevealController] " .. tostring(err))
			-- put everything back the way it was
			if current then
				current.End(true)
				current = nil
			end
			lockPlayer(false)
			setSkip(nil)
			cut.BackgroundTransparency = 1
			workspace.CurrentCamera.CameraType = Enum.CameraType.Custom
			setTimersShown(true)
			setHudShown(true)
			setOthersHidden(false)
			local stray = workspace:FindFirstChild("RevealCat")
			if stray then
				stray:Destroy()
			end
			setBars(0, 0.2)
			setDark(0, 0.2)
			local left = player.PlayerGui:FindFirstChild("ShowGlass")
			if left then
				left:Destroy()
			end
			for _, child in gui:GetChildren() do
				if child.Name == "Reveal" or child.Name == "Banner" then
					child:Destroy()
				end
			end
		end
	end
	busy = false
end

local function onOpening(model: Model)
	if model:GetAttribute("OwnerUserId") ~= player.UserId or model:GetAttribute("Revealed") then
		return
	end
	model:SetAttribute("Revealed", true) -- local only: never show the same box twice
	local catType = model:GetAttribute("CatType") :: string?
	if not catType then
		return
	end
	-- its fur loads while the box builds up (it popped out black otherwise)
	CatPreload.Want({ { Id = catType, Zone = (model:GetAttribute("Zone") :: string?) or "CatMeadow" } }, true)
	local mutation = model:GetAttribute("CatMutation") :: string?
	if mutation then
		task.spawn(CatSkin.Preload, catType, mutation)
	end
	table.insert(queue, {
		Model = model,
		Rarity = (model:GetAttribute("Rarity") :: string?) or "Common",
		Zone = (model:GetAttribute("Zone") :: string?) or "CatMeadow",
		CatType = catType,
		Weight = (model:GetAttribute("CatWeight") :: number?) or 1,
		OpenTime = (model:GetAttribute("OpenTime") :: number?) or Config.Hatch.OpenTime,
		Started = os.clock(),
		New = model:GetAttribute("CatNew") == true,
		Mutation = mutation,
	})
	task.spawn(runQueue)
end

local function hook(model: Instance)
	if not model:IsA("Model") or string.sub(model.Name, 1, 9) ~= "Hatching_" then
		return
	end
	if model:GetAttribute("OwnerUserId") == player.UserId then
		-- one of these will come out: their fur loads while the box hatches
		local want = {}
		for _, info in Config.Cats do
			if info.Zone == model:GetAttribute("Zone") and info.Rarity == model:GetAttribute("Rarity") and not info.Retired then
				table.insert(want, { Id = info.Id, Zone = info.Zone })
			end
		end
		CatPreload.Want(want)
	end
	if model:GetAttribute("Opening") then
		onOpening(model)
	end
	model:GetAttributeChangedSignal("Opening"):Connect(function()
		if model:GetAttribute("Opening") then
			onOpening(model)
		end
	end)
end

-- Shows a card for a cat that didn't come out of a box (a zone's mother cat, IndexController).
function RevealController.ShowCard(info: any)
	while busy do
		task.wait(0.2)
	end
	busy = true
	if (Config.RarityIndex[info.Rarity] or 0) >= 5 then
		task.spawn(confetti, 90, glowColor(info.Rarity))
	end
	local ok, err = pcall(showCard, info, info.ToBed ~= true)
	if not ok then
		warn("[RevealController] " .. tostring(err))
	end
	busy = false
end
-- For other shows that use this screen (the group crate): Skip button, HUD, confetti.
RevealController.SetSkip = setSkip
RevealController.SetHudShown = setHudShown
RevealController.Confetti = confetti
function RevealController.SetBusy(on: boolean)
	busy = on
	if not on then
		task.spawn(runQueue)
	end
end
function RevealController.IsBusy(): boolean
	return busy or #queue > 0
end

function RevealController.Start(all)
	controllers = all
	buildGui()
	task.delay(12, ShowWorld.Preload)
	local plots = workspace:WaitForChild("Map"):WaitForChild("PlayerPlots")
	plots.DescendantAdded:Connect(hook)
	for _, d in plots:GetDescendants() do
		hook(d)
	end
end

return RevealController
