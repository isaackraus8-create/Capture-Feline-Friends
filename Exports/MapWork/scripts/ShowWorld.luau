--!strict
-- The worlds of the big shows (owner request 2026-12-23: "take them up a huge notch", inspired by the rare-pet cutscenes of
-- the top simulators). From Legendary on, a box opening (RevealController) and a catch (CatchShow) leave the map in the
-- middle of the show for a place of their own:
--   a cut to black, one point of light and a line of text; the world of the rarity; three beats, each bigger than the last;
--   everything falls into the box (or the bubble with the fish) ... white ... and the cat or fish stands there as a giant,
--   with the rarity's name slamming in letter by letter. Then white again, and the show goes on at home.
--     Legendary  a hall of gold: columns shoot up, bells swing, coins spiral, a sun rises behind the box
--     Mythic     a giant lotus opens petal ring by petal ring between two turning magic circles
--     Cosmic     past the paw moon into deep space; planets and rocks fall into the box; silence; a supernova
--     Secret     chains and a cat lock; two giant eyes; the chains snap one by one; you only see the shape of it
--     Eternal    a clock as high as a house strikes twelve, time stands still, breaks like glass and runs backwards
--     Divine     night; the sky cracks and bursts, heaven behind it; a gate opens, wings unfold, three blows of light
-- The stage stands high above the place (Config.ShowWorld.Height), inside a round room whose walls are painted by SurfaceGuis;
-- only this player sees it. Looks only: the server decided everything before. Numbers: Config.ShowWorld. Models:
-- Exports/MapWork/shows.py (Assets.Shows, their front looks to +Z like the stage's), sprites show_art.py, sounds show_sounds.py.
-- Players who turned on "reduced motion" get no shaking and no hard flashes; flashes never come faster than two a second.
local GuiService = game:GetService("GuiService")
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local UIKit = require(script.Parent.UIKit)
local W = Config.ShowWorld
local S: { [string]: string } = Config.BoxShow.Sprites

local ShowWorld = {}
local rng = Random.new()
local V3, CF, ANG, WHITE, BLACK = Vector3.new, CFrame.new, CFrame.Angles, Color3.new(1, 1, 1), Color3.new(0, 0, 0)
local PI, sin, cos, rgb = math.pi, math.sin, math.cos, Color3.fromRGB
local OUT, IN, BACK = Enum.EasingDirection.Out, Enum.EasingDirection.In, Enum.EasingStyle.Back

export type Star = {
	Model: Model,
	Place: (CFrame, number) -> (), -- puts it there (its face, or a fish's head, along -Z); seconds since the last frame
	Drop: () -> (),
}
export type Context = {
	Rarity: string, Color: Color3, Camera: Camera, Gui: ScreenGui, At: Vector3, Fish: boolean,
	Box: (() -> Model?)?, -- a copy of the box
	Star: (number) -> Star?, -- the cat or fish, about that many studs high (a fish: long)
	Play: (string) -> (), -- a sound
	Over: () -> boolean, -- skipped, or the show was called off
	Bars: ((boolean) -> ())?, -- the black bars: wide open (true) for the giant, and back
	White: (() -> ())?, -- called while the screen is white at the end, before home is shown again
}

local function smooth(t: number): number
	t = math.clamp(t, 0, 1)
	return t * t * (3 - 2 * t)
end
local function out3(t: number): number
	return 1 - (1 - math.clamp(t, 0, 1)) ^ 3
end
local function backOut(t: number): number
	return TweenService:GetValue(math.clamp(t, 0, 1), BACK, OUT)
end

type Paint = { Top: Color3, Mid: Color3, Low: Color3, Stars: number, Cloud: Color3, Clouds: number }
local PAINT: { [string]: Paint } = {
	Legendary = { Top = rgb(74, 24, 62), Mid = rgb(222, 104, 34), Low = rgb(255, 206, 92), Stars = 0.75, Cloud = rgb(255, 224, 140), Clouds = 0.6 },
	Mythic = { Top = rgb(34, 4, 44), Mid = rgb(150, 16, 66), Low = rgb(255, 120, 126), Stars = 0.45, Cloud = rgb(255, 110, 150), Clouds = 0.5 },
	Cosmic = { Top = rgb(6, 5, 26), Mid = rgb(34, 20, 104), Low = rgb(98, 44, 176), Stars = 0, Cloud = rgb(226, 110, 255), Clouds = 0.35 },
	Secret = { Top = rgb(3, 1, 8), Mid = rgb(14, 6, 32), Low = rgb(58, 22, 104), Stars = 0.8, Cloud = rgb(130, 60, 220), Clouds = 0.72 },
	Eternal = { Top = rgb(4, 26, 56), Mid = rgb(10, 104, 124), Low = rgb(128, 240, 214), Stars = 0.35, Cloud = rgb(150, 255, 236), Clouds = 0.6 },
	Night = { Top = rgb(5, 7, 34), Mid = rgb(22, 24, 86), Low = rgb(88, 62, 150), Stars = 0, Cloud = rgb(120, 130, 255), Clouds = 0.72 },
	Heaven = { Top = rgb(70, 132, 236), Mid = rgb(255, 170, 206), Low = rgb(255, 232, 164), Stars = 0.55, Cloud = WHITE, Clouds = 0.25 },
	Deep = { Top = rgb(26, 120, 190), Mid = rgb(8, 48, 116), Low = rgb(2, 10, 40), Stars = 0.8, Cloud = rgb(120, 220, 255), Clouds = 0.66 },
}
local LINE: { [string]: string } = {
	Legendary = "Something golden is waking up...", Mythic = "An old spell begins to bloom...", Cosmic = "Far away, a star is calling...",
	Secret = "You were never meant to find this...", Eternal = "Time holds its breath...", Divine = "The sky itself is opening...",
}
local FISH_LINE: { [string]: string } = {
	Legendary = "The sea begins to glow...", Mythic = "The deep is turning...", Cosmic = "A star is swimming down there...",
	Secret = "Something is looking up at you...", Eternal = "Older than the ocean...", Divine = "The whole sea bows its head...",
}
local HAZE = { rgb(250, 206, 224), rgb(226, 208, 246), rgb(252, 222, 206) } -- the clouds of heaven (white ones burned out)
local RAIN = { rgb(232, 40, 60), rgb(244, 120, 20), rgb(238, 186, 20), rgb(40, 176, 80), rgb(30, 130, 230), rgb(140, 70, 230) }

function ShowWorld.Has(rarity: string): boolean
	return LINE[rarity] ~= nil and ReplicatedStorage.Assets:FindFirstChild("Shows") ~= nil
end

-- pictures and models are loaded before the first show needs them
function ShowWorld.Preload()
	local list: { any } = {}
	for _, id in S do
		local im = Instance.new("ImageLabel")
		im.Image = id
		table.insert(list, im)
	end
	local shows = ReplicatedStorage.Assets:FindFirstChild("Shows")
	if shows then
		table.insert(list, shows)
	end
	pcall(function()
		game:GetService("ContentProvider"):PreloadAsync(list)
	end)
end

---------------------------------------------------------------------------------------------------
-- Things on the glass, also used by the shows on the map
---------------------------------------------------------------------------------------------------

export type Glass = { Gui: ScreenGui, White: Frame, Black: Frame, Edge: ImageLabel, Speed: ImageLabel, Crack: ImageLabel, Calm: boolean }

-- Edge: a soft rim in the rarity's color; Speed: lines that rush in from the sides; Crack: broken glass
function ShowWorld.Glass(over: ScreenGui): Glass
	local gui = Instance.new("ScreenGui")
	gui.Name, gui.ResetOnSpawn, gui.IgnoreGuiInset, gui.ZIndexBehavior = "ShowGlass", false, true, Enum.ZIndexBehavior.Sibling
	gui.DisplayOrder, gui.ClipToDeviceSafeArea = over.DisplayOrder - 1, false
	local function sheet(name: string, c: Color3, z: number): Frame
		local f = Instance.new("Frame")
		f.Name, f.BackgroundColor3, f.BackgroundTransparency, f.BorderSizePixel, f.ZIndex = name, c, 1, 0, z
		UIKit.Cover(f)
		f.Parent = gui
		return f
	end
	local function picture(kind: string, z: number, wide: boolean): ImageLabel
		local im = Instance.new("ImageLabel")
		im.Name, im.Image, im.BackgroundTransparency, im.ImageTransparency, im.ZIndex = kind, S[kind], 1, 1, z
		im.AnchorPoint, im.Position = Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.5)
		im.Size = if wide then UDim2.fromScale(1.12, 1.12) else UDim2.fromScale(1.25, 1.25)
		if not wide then
			im.SizeConstraint = Enum.SizeConstraint.RelativeXX
		end
		im.Parent = gui
		return im
	end
	local g = { Gui = gui, Edge = picture("edge", 2, true), Speed = picture("speed", 3, false), Crack = picture("crack", 4, false),
		Black = sheet("Black", BLACK, 5), White = sheet("White", WHITE, 7), Calm = GuiService.ReducedMotionEnabled }
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	return g
end

local function tween(o: Instance, time: number, goal: any, style: Enum.EasingStyle?, dir: Enum.EasingDirection?)
	TweenService:Create(o, TweenInfo.new(time, style or Enum.EasingStyle.Sine, dir or OUT), goal):Play()
end

-- a short rush of lines toward the middle
function ShowWorld.Rush(g: Glass, color: Color3, time: number)
	if g.Calm then
		return
	end
	g.Speed.ImageColor3, g.Speed.ImageTransparency, g.Speed.Rotation = color, 0.25, rng:NextNumber(0, 360)
	g.Speed.Size = UDim2.fromScale(1.7, 1.7)
	tween(g.Speed, time, { Size = UDim2.fromScale(1.15, 1.15), ImageTransparency = 1 })
end

-- a ring that races outwards over the ground (or, with `face`, stands upright facing that way)
function ShowWorld.Shock(parent: Instance, at: CFrame, color: Color3, size: number, time: number): BasePart?
	local shows = ReplicatedStorage.Assets:FindFirstChild("Shows")
	local src = shows and shows:FindFirstChild("ShockRing")
	if not src then
		return nil
	end
	local p = (src :: any).Main:Clone() :: BasePart
	p.Material, p.Color, p.Size, p.CFrame, p.Transparency = Enum.Material.Neon, color, V3(1, 0.1, 1), at, 0.2
	p.Parent = parent
	tween(p, time, { Size = V3(size, size * 0.018, size) }, Enum.EasingStyle.Quart)
	tween(p, time, { Transparency = 1 }, Enum.EasingStyle.Quad, IN)
	task.delay(time + 0.05, p.Destroy, p)
	return p
end

-- a spiky star that bursts open and is gone at once
function ShowWorld.Spikes(parent: Instance, at: Vector3, color: Color3, size: number, time: number)
	local shows = ReplicatedStorage.Assets:FindFirstChild("Shows")
	local src = shows and shows:FindFirstChild("StarBurst")
	if not src then
		return
	end
	local p = (src :: any).Main:Clone() :: BasePart
	p.Material, p.Color, p.Size, p.Transparency = Enum.Material.Neon, color, V3(1, 1, 1), 0
	p.CFrame = CF(at) * ANG(rng:NextNumber(0, 6), rng:NextNumber(0, 6), 0)
	p.Parent = parent
	tween(p, time, { Size = V3(1, 1, 1) * size, CFrame = p.CFrame * ANG(0.5, 0.7, 0) }, Enum.EasingStyle.Quint)
	tween(p, time, { Transparency = 1 }, Enum.EasingStyle.Quad, IN)
	task.delay(time + 0.05, p.Destroy, p)
end

-- the rarity's name, letter by letter
function ShowWorld.Title(gui: ScreenGui, text: string, color: Color3, dark: Color3, y: number, calm: boolean): Frame
	local view = workspace.CurrentCamera.ViewportSize
	local size = math.min(view.Y * 0.2, view.X * 0.92 / (#text * 0.62))
	-- (a TextLabel's letters stop growing at 100 pixels: on a big screen the UIScale does the rest)
	local base = math.min(size, 86)
	local k = size / base
	local row = Instance.new("Frame")
	row.Name, row.BackgroundTransparency, row.AnchorPoint, row.Position, row.Size, row.ZIndex = "Title", 1, Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, y), UDim2.new(1, 0, 0, size), 8
	local list = Instance.new("UIListLayout")
	list.FillDirection, list.HorizontalAlignment, list.VerticalAlignment, list.SortOrder = Enum.FillDirection.Horizontal, Enum.HorizontalAlignment.Center, Enum.VerticalAlignment.Center, Enum.SortOrder.LayoutOrder
	list.Parent = row
	for i = 1, #text do
		local ch = string.sub(text, i, i)
		local cell = Instance.new("Frame")
		cell.BackgroundTransparency, cell.LayoutOrder, cell.ZIndex = 1, i, 8
		cell.Size = UDim2.fromOffset(size * (if ch == "I" or ch == "!" then 0.32 elseif ch == "M" or ch == "W" then 0.8 else 0.58), size)
		local l = UIKit.new("TextLabel", {
			AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(base * 1.4, base * 1.15), BackgroundTransparency = 1,
			TextScaled = false, TextSize = math.floor(base * 1.15), Text = ch, TextColor3 = WHITE, TextTransparency = 1, ZIndex = 8, Parent = cell,
		}) :: TextLabel
		local stroke = UIKit.textStroke(dark, math.max(3, base * 0.055)) :: UIStroke
		stroke.Transparency = 1
		stroke.Parent = l
		local g = Instance.new("UIGradient")
		g.Color, g.Rotation = ColorSequence.new({ ColorSequenceKeypoint.new(0, WHITE), ColorSequenceKeypoint.new(0.42, color:Lerp(WHITE, 0.55)), ColorSequenceKeypoint.new(0.72, color), ColorSequenceKeypoint.new(1, color) }), 90
		g.Parent = l
		local sc = Instance.new("UIScale")
		sc.Scale = (if calm then 1.15 else 3.4) * k
		sc.Parent = l
		cell.Parent = row
		task.delay((i - 1) * 0.055, function()
			l.TextTransparency, stroke.Transparency = 0, 0
			tween(sc, 0.26, { Scale = k }, BACK)
			task.wait(0.45 + #text * 0.03)
			tween(sc, 0.12, { Scale = 1.16 * k })
			task.wait(0.12)
			tween(sc, 0.2, { Scale = k })
		end)
	end
	row.Parent = gui
	return row
end

---------------------------------------------------------------------------------------------------
-- The show
---------------------------------------------------------------------------------------------------

local function perform(ctx: Context, g: Glass, folder: Folder)
	local rarity, cam, C = ctx.Rarity, ctx.Camera, ctx.At
	local divine, fish = rarity == "Divine", ctx.Fish
	local color = if divine then rgb(255, 184, 48) else ctx.Color -- (the Divine's own pale yellow glows as plain white)
	local bright = color:Lerp(WHITE, 0.45)
	local shows = ReplicatedStorage.Assets.Shows
	local props = Instance.new("Model") -- (everything solid: the black shapes of the hard frames are made of it)
	props.Name = "Props"
	props.Parent = folder

	-- one part of the show: fn(share done, seconds, frame time) every frame; false when it was skipped or called off
	local function phase(time: number, fn: (number, number, number) -> ()): boolean
		local t0, last = os.clock(), os.clock()
		while true do
			if ctx.Over() then
				return false
			end
			local now = os.clock()
			local a = math.min((now - t0) / time, 1)
			fn(a, now - t0, math.clamp(now - last, 1 / 240, 0.1))
			last = now
			if a >= 1 then
				return true
			end
			RunService.RenderStepped:Wait()
		end
	end

	-- ------------------------------------------------ camera: on a circle round the stage (angle 0 = in front, +Z)
	local quake, punch = 0, 0
	local function look(eye: Vector3, at: Vector3, fov: number, dt: number, roll: number?)
		quake *= math.exp(-dt * 5)
		punch *= math.exp(-dt * 7)
		local t, k = os.clock(), if g.Calm then 0 else quake
		cam.CFrame = CFrame.lookAt(eye, at) * ANG(sin(t * 51) * k, sin(t * 43) * k, (roll or 0) + sin(t * 37) * k * 0.6)
		cam.FieldOfView = math.clamp(fov - punch, 15, 100)
	end
	local function view(angle: number, dist: number, height: number, lookY: number, fov: number, dt: number, roll: number?)
		look(C + V3(sin(angle) * dist, height, cos(angle) * dist), C + V3(0, lookY, 0), fov, dt, roll)
	end

	-- ------------------------------------------------ the room
	local R, N = W.Radius, 12
	local wallW, wallH = 2 * R * math.tan(PI / N) + 0.6, R * 2.2
	local walls: { BasePart }, wallAt: { CFrame } = {}, {}
	local grads: { UIGradient }, caps: { Frame }, starPics: { ImageLabel }, cloudPics: { ImageLabel }, whites: { Frame } = {}, {}, {}, {}, {}
	local function wall(size: Vector3, face: Enum.NormalId, w: number, h: number): (Part, SurfaceGui)
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
		p.Size, p.Color, p.Material = size, BLACK, Enum.Material.SmoothPlastic
		p:SetAttribute("Room", true)
		p.Parent = folder
		local s = Instance.new("SurfaceGui")
		s.Face, s.SizingMode, s.CanvasSize, s.LightInfluence, s.Brightness = face, Enum.SurfaceGuiSizingMode.FixedSize, Vector2.new(w, h), 0, 1
		s.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
		s.Parent = p
		return p, s
	end
	local function layer(parent: Instance, z: number): Frame
		local f = Instance.new("Frame")
		f.Size, f.BorderSizePixel, f.BackgroundColor3, f.ZIndex = UDim2.fromScale(1, 1), 0, WHITE, z
		f.Parent = parent
		return f
	end
	for i = 1, N do
		local p, s = wall(V3(wallW, wallH, 1), Enum.NormalId.Back, 400, 1200)
		walls[i], wallAt[i] = p, ANG(0, -i * 2 * PI / N, 0) * CF(0, 0, -R)
		local base = layer(s, 1)
		local gr = Instance.new("UIGradient")
		gr.Rotation = 90
		gr.Parent = base
		grads[i] = gr
		for j = 0, 1 do
			for k, kind in { "nebula", "stars" } do
				local im = Instance.new("ImageLabel")
				im.BackgroundTransparency, im.Image, im.Size, im.Position, im.ZIndex = 1, S[kind], UDim2.fromScale(1, 0.5), UDim2.fromScale(0, j / 2), 1 + k
				im.ImageRectSize, im.ImageRectOffset = Vector2.new(512, 1024), Vector2.new((i % 2) * 512, 0)
				im.Parent = s
				table.insert(if k == 1 then cloudPics else starPics, im)
			end
		end
		local w = layer(s, 5)
		w.Visible = false
		table.insert(whites, w)
	end
	for i, face in { Enum.NormalId.Bottom, Enum.NormalId.Top } do
		local p, s = wall(V3(R * 2.1, 1, R * 2.1), face, 64, 64)
		p.Position = C + V3(0, (if i == 1 then 1 else -1) * wallH / 2, 0)
		caps[i] = layer(s, 1)
		local w = layer(s, 5)
		w.Visible = false
		table.insert(whites, w)
	end
	local function paint(p: Paint)
		for _, gr in grads do
			gr.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, p.Top), ColorSequenceKeypoint.new(0.52, p.Mid), ColorSequenceKeypoint.new(0.8, p.Low), ColorSequenceKeypoint.new(1, p.Low) })
		end
		caps[1].BackgroundColor3, caps[2].BackgroundColor3 = p.Top, p.Low
		for _, im in starPics do
			im.ImageTransparency = p.Stars
		end
		for _, im in cloudPics do
			im.ImageColor3, im.ImageTransparency = p.Cloud, p.Clouds
		end
	end
	local spin, spinSpeed = 0, 0.02
	local function turnRoom(dt: number)
		spin += dt * spinSpeed
		local cfs = table.create(N)
		for i = 1, N do
			cfs[i] = CF(C) * ANG(0, spin, 0) * wallAt[i]
		end
		workspace:BulkMoveTo(walls, cfs, Enum.BulkMoveMode.FireCFrameChanged)
	end
	turnRoom(0)
	local lamp = Instance.new("Part")
	lamp.Anchored, lamp.CanCollide, lamp.CanQuery, lamp.Transparency, lamp.Size, lamp.Position = true, false, false, 1, V3(1, 1, 1), C + V3(0, 15, 24)
	lamp.Parent = folder
	local bulb = Instance.new("PointLight")
	bulb.Range, bulb.Brightness, bulb.Shadows, bulb.Color = 60, W.Lamp, false, rgb(255, 246, 232)
	bulb.Parent = lamp

	-- ------------------------------------------------ building blocks
	local function prop(name: string, scale: number, tint: Color3?): Model
		local m = shows:FindFirstChild(name):Clone() :: Model
		m:ScaleTo(scale)
		if tint then
			(m.PrimaryPart :: BasePart).Color = tint
		end
		m:PivotTo(CF(C - V3(0, R, 0)))
		m.Parent = props
		return m
	end
	local function sprites(kind: string, at: Vector3, area: Vector3, o: any): ParticleEmitter
		local holder = Instance.new("Part")
		holder.Anchored, holder.CanCollide, holder.CanQuery, holder.Transparency, holder.Size, holder.Position = true, false, false, 1, area, at
		holder.Parent = folder
		local e = Instance.new("ParticleEmitter")
		local s = o.Size or 1
		e.Texture, e.Color = S[kind], ColorSequence.new(o.A or WHITE, o.B or color)
		e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.15, s, s * 0.3), NumberSequenceKeypoint.new(0.75, s * 0.85, s * 0.2), NumberSequenceKeypoint.new(1, 0) })
		e.Lifetime = NumberRange.new((o.Life or 1.4) * 0.7, (o.Life or 1.4) * 1.2)
		e.Speed, e.SpreadAngle, e.Acceleration, e.Drag = NumberRange.new((o.Speed or 6) * 0.5, o.Speed or 6), Vector2.new(o.Spread or 180, o.Spread or 180), o.Pull or V3(0, -5, 0), o.Drag or 1
		e.EmissionDirection = o.Face or Enum.NormalId.Top
		e.Rotation, e.RotSpeed = NumberRange.new(0, 360), NumberRange.new(-(o.Turn or 90), o.Turn or 90)
		e.LightEmission, e.LightInfluence, e.Rate = o.Light or 0.3, 0, o.Rate or 0
		e.Parent = holder
		return e
	end
	-- a picture in the room that always faces you
	local function board(kind: string, c: Color3, clear: number): ((Vector3, number, number, number) -> (), ImageLabel)
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery, p.Transparency, p.Size = true, false, false, 1, V3(0.1, 0.1, 0.1)
		p.Parent = folder
		local b = Instance.new("BillboardGui")
		b.LightInfluence, b.Brightness, b.Size, b.Adornee, b.MaxDistance = 0, 1.2, UDim2.fromScale(1, 1), p, 1000
		local im = Instance.new("ImageLabel")
		im.BackgroundTransparency, im.Size, im.Image, im.ImageColor3, im.ImageTransparency = 1, UDim2.fromScale(1, 1), S[kind], c, clear
		im.Parent = b
		b.Parent = p
		return function(at: Vector3, size: number, turn: number, transparency: number)
			p.Position = at
			b.Size = UDim2.fromScale(math.max(size, 0.01), math.max(size, 0.01))
			im.Rotation, im.ImageTransparency = turn, transparency
		end, im
	end
	-- a painted circle lying in the air
	local function plate(kind: string, c: Color3): (CFrame, number, number) -> ()
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery, p.Transparency = true, false, false, 1
		p.Parent = folder
		local pics = {}
		for _, face in { Enum.NormalId.Top, Enum.NormalId.Bottom } do
			local s = Instance.new("SurfaceGui")
			s.Face, s.SizingMode, s.CanvasSize, s.LightInfluence, s.Brightness = face, Enum.SurfaceGuiSizingMode.FixedSize, Vector2.new(512, 512), 0, 1.3
			local im = Instance.new("ImageLabel")
			im.BackgroundTransparency, im.Size, im.Image, im.ImageColor3 = 1, UDim2.fromScale(1, 1), S[kind], c
			im.Parent = s
			s.Adornee, s.Parent = p, p
			table.insert(pics, im)
		end
		return function(cf: CFrame, size: number, clear: number)
			p.Size, p.CFrame = V3(math.max(size, 0.05), 0.05, math.max(size, 0.05)), cf
			for _, im in pics do
				im.ImageTransparency = clear
			end
		end
	end
	local function shaft(c: Color3, clear: number): Part
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery, p.CastShadow, p.Shape, p.Material = true, false, false, false, Enum.PartType.Cylinder, Enum.Material.Neon
		p.Color, p.Transparency, p.Size = c, clear, V3(0.1, 0.1, 0.1)
		p.Parent = folder
		return p
	end

	-- the hard frame at a blow: for a blink the world is white and everything in it a black shape
	local black = Instance.new("Highlight")
	black.FillColor, black.FillTransparency, black.OutlineTransparency, black.DepthMode, black.Enabled = rgb(24, 8, 40), 0, 1, Enum.HighlightDepthMode.Occluded, false
	black.Adornee, black.Parent = props, folder
	local lastHard = 0
	local function hard()
		if g.Calm or os.clock() - lastHard < 0.5 then
			return
		end
		lastHard = os.clock()
		for _, w in whites do
			w.Visible = true
		end
		black.Enabled = true
		task.delay(0.075, function()
			for _, w in whites do
				w.Visible = false
			end
			black.Enabled = false
		end)
	end

	-- ------------------------------------------------ what everything turns around: the box, or a bubble with a dark fish in it
	local swell, swellTo = 0, 1
	local boxModel = if ctx.Box then ctx.Box() else nil
	local putBox: (CFrame, number) -> () = function() end
	if boxModel then
		local m = boxModel
		for _, d in m:GetDescendants() do
			if d:IsA("BasePart") then
				d.Anchored, d.CanCollide, d.CanQuery, d.CanTouch = true, false, false, false
			elseif d:IsA("PointLight") then
				d.Enabled = false
			end
		end
		m.Parent = props
		local cf = m:GetBoundingBox()
		local rel, s0 = cf:ToObjectSpace(m:GetPivot()), m:GetScale()
		local lastScale = 1
		putBox = function(at: CFrame, k: number)
			k = math.max(k, 0.02)
			if math.abs(k - lastScale) > 0.004 then
				m:ScaleTo(s0 * k)
				lastScale = k
			end
			m:PivotTo(at * (rel.Rotation + rel.Position * k))
		end
	elseif fish then
		-- (made when it is first needed: the deep before it clears the stage)
		local put: ((CFrame, number) -> ())? = nil
		putBox = function(at: CFrame, k: number)
			if not put then
				local bubble = board("bubble", bright, 0.1)
				local gleam = board("soft", color, 0.4)
				local inside = ctx.Star(5.2)
				local s0 = if inside then inside.Model:GetScale() else 1
				if inside then
					local shade = Instance.new("Highlight")
					shade.FillColor, shade.FillTransparency, shade.OutlineColor, shade.OutlineTransparency, shade.DepthMode = rgb(10, 8, 30), 0.05, bright, 0.1, Enum.HighlightDepthMode.Occluded
					shade.Adornee, shade.Parent = inside.Model, inside.Model
				end
				put = function(to: CFrame, size: number)
					local t = os.clock()
					gleam(to.Position, 15 * size, 0, 0.45)
					bubble(to.Position, (9.4 + 0.25 * sin(t * 5)) * size, sin(t) * 8, 0.05)
					if inside then
						if math.abs(inside.Model:GetScale() - s0 * size) > s0 * 0.02 then
							inside.Model:ScaleTo(math.max(s0 * size, 0.01))
						end
						inside.Place(CF(to.Position) * ANG(0, t * 1.4, sin(t * 2) * 0.15), 1 / 60)
					end
				end
			end
			(put :: any)(at, k)
		end
	end
	-- (every frame: it grows with every blow, trembles and turns)
	local turnBox = 0
	local function hold(at: Vector3, dt: number, tremble: number, speed: number)
		swell += (swellTo - swell) * (1 - math.exp(-dt * 14))
		turnBox += dt * speed
		local t, k = os.clock(), tremble * 0.06
		putBox(CF(C + at) * ANG(sin(t * 43) * k, turnBox + sin(t * 39) * k, sin(t * 47) * k), swell)
	end

	local function flash(strength: number, time: number)
		g.White.BackgroundTransparency = 1 - strength * (if g.Calm then 0.5 else 1)
		tween(g.White, time, { BackgroundTransparency = 1 })
	end
	-- a blow: n = 1, 2, 3, each stronger
	local function blow(n: number, at: Vector3)
		ctx.Play("ShowBoom")
		quake, punch, swellTo = 0.018 + 0.014 * n, 5 + 4 * n, swellTo * 1.13
		swell *= 1.28
		hard()
		ShowWorld.Shock(folder, CF(C + at), color, 26 + 14 * n, 0.7)
		task.delay(0.1, ShowWorld.Shock, folder, CF(C + at) * ANG(PI / 2, 0, 0), bright, 18 + 10 * n, 0.6)
		ShowWorld.Spikes(folder, C + at, color:Lerp(WHITE, 0.25), 8 + 5 * n, 0.35)
		ShowWorld.Rush(g, bright, 0.5)
	end
	local function rim(clear: number, time: number)
		g.Edge.ImageColor3 = color
		tween(g.Edge, time, { ImageTransparency = clear })
	end
	-- everything into the middle, then white
	local function implode(at: Vector3, time: number, more: (number, number) -> ()): boolean
		ctx.Play("ShowWhoosh")
		local s0, from, fov = swell, cam.CFrame.Position - (C + at), cam.FieldOfView
		if not phase(time, function(a, _, dt)
			swell = s0 * (1 + 0.12 * sin(math.min(a * 3, 1) * PI) - 0.93 * smooth((a - 0.25) / 0.7))
			swellTo = swell
			hold(at, dt, 1 + 2 * a, 14)
			more(a, dt)
			look(C + at + from * (1 - 0.45 * a * a), C + at, fov - 14 * a * a, dt)
			turnRoom(dt * (1 + 60 * a * a))
		end) then
			return false
		end
		ctx.Play("ShowBoom")
		g.White.BackgroundTransparency = 0
		return true
	end

	-- ------------------------------------------------ the giant: first much too close, then all of it, with the name
	local title: Frame? = nil
	local function clear()
		for _, d in props:GetChildren() do
			d:Destroy()
		end
		for _, d in folder:GetChildren() do
			if d ~= props and d ~= black and d ~= lamp and not d:GetAttribute("Room") then
				d:Destroy()
			end
		end
	end
	local function giant(time: number, tall: number, decor: (number, number, number) -> ()): boolean
		local star = ctx.Star(if fish then tall * 1.5 else tall)
		putBox = function() end
		if star then
			star.Model.Parent = props
		end
		local foot = if fish then V3(0, tall * 0.5, 0) else Vector3.zero
		local face = tall * (if fish then 0.5 else 0.72)
		tween(g.White, 0.45, { BackgroundTransparency = 1 })
		ctx.Play("ShowSting")
		if ctx.Bars then
			ctx.Bars(true)
		end
		local named = false
		spinSpeed = 0.05
		return phase(time, function(a, t, dt)
			local e = out3((t - 0.45) / 0.55)
			if star then
				if fish then
					-- it rushes past the glass, turns and stays
					local k = math.min(t / 0.9, 1)
					local pos = V3(-34, 0, 14):Lerp(V3(0, 0, 0), out3(k)) + V3(0, sin(t * 2) * 0.4, sin(k * PI) * 5)
					star.Place(CF(C + foot + pos) * ANG(0, -PI / 2 - 0.5 * smooth((t - 0.6) / 0.5), sin(t * 3) * 0.06), dt)
				else
					star.Place(CF(C) * ANG(0, PI, 0), dt)
				end
			end
			if t > 0.42 and not named then
				named = true
				quake, punch = 0.035, 12
				ShowWorld.Rush(g, bright, 0.6)
				title = ShowWorld.Title(g.Gui, string.upper(rarity) .. "!", color, color:Lerp(rgb(40, 10, 60), 0.72), 0.17, g.Calm)
			end
			local near = if fish then tall * 1.7 else tall * 0.85
			local far = tall * (if fish then 2.0 else 1.7) + 1.2 * a
			view(0.5 * (1 - e) - 0.16 * a, near + (far - near) * e, face * (1 - e) + tall * 0.42 * e, face * (1 - e) + tall * 0.62 * e, 44 + 14 * e, dt, 0.12 * (1 - e))
			decor(a, t, dt)
			turnRoom(dt)
		end)
	end

	-- ================================================ 1. black, one point of light
	ctx.Play("ShowWhoosh")
	tween(g.Black, 0.12, { BackgroundTransparency = 0 })
	local glint = Instance.new("ImageLabel")
	glint.BackgroundTransparency, glint.Image, glint.ImageColor3, glint.ZIndex = 1, S.flare, bright, 6
	glint.AnchorPoint, glint.Position, glint.SizeConstraint = Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.47), Enum.SizeConstraint.RelativeYY
	glint.Parent = g.Gui
	local words = UIKit.new("TextLabel", {
		AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.7), Size = UDim2.fromScale(0.8, 0.06), BackgroundTransparency = 1, TextScaled = true,
		Text = (if fish then FISH_LINE else LINE)[rarity], TextColor3 = bright, MaxVisibleGraphemes = 0, ZIndex = 6, Parent = g.Gui,
	}) :: TextLabel
	local first = PAINT[if fish then "Deep" elseif divine then "Night" else rarity]
	paint(first)
	if divine then
		ctx.Play("ShowChoir")
	end
	cam.CFrame, cam.FieldOfView = CFrame.lookAt(C + V3(0, 3, 24), C + V3(0, 3, 0)), 60
	if not phase(W.Quiet[rarity], function(a, t)
		local k = smooth((a - 0.12) / 0.3)
		local s = (0.16 + 0.05 * sin(t * 9)) * k + 1.8 * smooth((a - 0.86) / 0.14)
		glint.Size, glint.Rotation = UDim2.fromScale(s, s), t * 24
		words.MaxVisibleGraphemes = math.floor(#words.Text * math.clamp((a - 0.1) / 0.55, 0, 1))
	end) then
		return
	end
	glint:Destroy()
	words:Destroy()
	g.Black.BackgroundTransparency = 1
	flash(0.8, 0.4)
	rim(0.5, 0.3)

	-- ================================================ a fish first shows its shadow in the deep
	if fish then
		ctx.Play("ShowDeep")
		local shadow = ctx.Star(30)
		if shadow then
			local shade = Instance.new("Highlight")
			shade.FillColor, shade.FillTransparency, shade.OutlineColor, shade.OutlineTransparency, shade.DepthMode = rgb(2, 8, 28), 0, color, 0.25, Enum.HighlightDepthMode.Occluded
			shade.Adornee, shade.Parent = shadow.Model, shadow.Model
		end
		local rays = board("godray", rgb(170, 230, 255), 0.4)
		local bubbles = sprites("bubble", C - V3(0, 16, 0), V3(50, 1, 30), { A = WHITE, B = rgb(150, 220, 255), Size = 1.3, Speed = 12, Spread = 12, Life = 3, Pull = V3(0, 5, 0), Rate = 42, Turn = 10 })
		bubbles:Emit(30)
		local ok = phase(W.Deep, function(a, t, dt)
			rays(C + V3(0, 14, -40), 86, sin(t) * 3, 0.45)
			if shadow then
				-- once across, far below... then straight at you
				if a < 0.55 then
					local k = a / 0.55
					shadow.Place(CF(C + V3(-42 + 84 * k, -9 + 3 * sin(k * PI), -16)) * ANG(0, -PI / 2, 0), dt)
				else
					local k = (a - 0.55) / 0.45
					shadow.Place(CF(C + V3(0, -10 + 12 * k, -70 + 84 * k ^ 1.8)) * ANG(0.16 * (1 - k), PI, sin(t * 3) * 0.1), dt)
				end
			end
			quake = math.max(quake, 0.006 + 0.03 * smooth((a - 0.75) / 0.25))
			look(C + V3(sin(t * 0.8) * 2, 2, 25), C + V3(if a < 0.55 then -10 + 20 * a / 0.55 else 0, -3 + 4 * a, 0), 66, dt, sin(t) * 0.05)
			turnRoom(dt)
		end)
		if shadow then
			shadow.Drop()
		end
		if not ok then
			return
		end
		clear()
		paint(PAINT[if divine then "Night" else rarity])
		flash(0.9, 0.4)
	end

	-- ================================================ 2. the worlds
	local T: number = W.Act[rarity] * (if fish then 0.85 else 1)
	local mid = V3(0, 3.4, 0)
	ctx.Play("ShowRise")
	if rarity == "Legendary" then
		local gold, pale = rgb(255, 190, 50), rgb(255, 236, 160)
		local isle = prop("Isle", 1.15, rgb(255, 226, 150))
		local cols, coins = {}, {}
		for i = 1, 8 do
			cols[i] = prop(if fish then "WaterSpout" else "Column", if fish then 0.95 else 0.9, if fish then rgb(255, 226, 140) else nil)
		end
		for i = 1, 20 do
			coins[i] = prop("Coin", 0.8)
		end
		local bells = { prop("GiantBell", 0.85), prop("GiantBell", 0.85) }
		local halo = prop("HaloSun", 1.5)
		local rays = board("rays", pale, 1)
		local glints = sprites("glint", C + mid, V3(26, 16, 20), { A = WHITE, B = gold, Size = 1.4, Speed = 3, Pull = V3(0, 4, 0), Light = 0.8, Rate = 30 })
		local beat = 0
		local function decor(a: number, t: number, suck: number)
			for i, c in cols do
				local k = backOut((a * T - 0.05 * i) / 0.45)
				local w = PI + (i - 4.5) * 0.44
				c:PivotTo(CF(C + V3(sin(w) * 17, -26 + 24 * k - 40 * suck, cos(w) * 17 - 2)) * ANG(0, if fish then t * 3 else w, 0))
			end
			for i, c in coins do
				local w = i / 20 * 2 * PI + t * (2 + 3 * a + 9 * suck)
				local r = (6.5 + 2 * sin(i * 2)) * (1 - suck)
				c:PivotTo(CF(C + V3(sin(w) * r, 0.5 + ((i * 0.37 + t * 0.6) % 1) * 8 * (1 - suck) + 3 * suck, cos(w) * r)) * ANG(t * 5 + i, w, 0))
			end
			for i, b in bells do
				local s = if i == 1 then -1 else 1
				local k = smooth((a * T - 0.35) / 0.4)
				local swing = sin(t * 6.5) * 0.55 * k
				b:PivotTo(CF(C + V3(s * 11.5, 24 - 7.5 * k + 30 * suck, -7)) * ANG(0, 0, swing * s) * CF(0, -9.5, 0))
			end
			local up = smooth((a * T - 0.5) / 0.7)
			halo:PivotTo(CF(C + V3(0, -14 + 18 * up, -10)) * ANG(0, 0, t * 0.6) * CF(0, 0, 0))
			rays(C + V3(0, -10 + 14 * up, -13), 46 + 5 * sin(t * 7), t * 25, 0.75 - 0.5 * up)
			isle:PivotTo(CF(C + V3(0, 0, 0)))
		end
		if not phase(T, function(a, t, dt)
			decor(a, t, 0)
			hold(mid, dt, a * 1.2, 0.8 + 4 * a)
			for n = beat + 1, 3 do
				if a >= 0.4 + n * 0.16 then
					beat = n
					blow(n, mid)
					glints:Emit(24)
				end
			end
			view(-0.85 + 0.85 * smooth(a), 25 - 6 * smooth(a), 1.5 + 3 * a, 5 - 1.2 * a, 62, dt)
			turnRoom(dt)
		end) or not implode(mid, 0.45, function(a)
			decor(1, T + a, a ^ 2)
		end) then
			return
		end
		clear()
		local sun, back = prop("HaloSun", 2.3), board("rays", pale, 0.3)
		local floor = prop("Isle", 1.7, rgb(255, 226, 150))
		local rain = sprites("bell", C + V3(0, 24, -2), V3(44, 1, 26), { A = pale, B = gold, Size = 1.8, Speed = 8, Spread = 15, Face = Enum.NormalId.Bottom, Pull = V3(0, -14, 0), Life = 2, Rate = 34 })
		rain:Emit(14)
		local sides = {}
		for i = 1, 6 do
			sides[i] = prop(if fish then "WaterSpout" else "Column", 1.05, if fish then rgb(255, 226, 140) else nil)
			local s = if i <= 3 then -1 else 1
			sides[i]:PivotTo(CF(C + V3(s * (12 + (i - 1) % 3 * 1.5), -1.5, -4 - ((i - 1) % 3) * 9)))
		end
		if not giant(W.Giant[rarity], 11, function(_, t)
			sun:PivotTo(CF(C + V3(0, 9, -9)) * ANG(0, 0, t * 0.5))
			back(C + V3(0, 9, -13), 62, t * 20, 0.3)
			floor:PivotTo(CF(C))
		end) then
			return
		end
	elseif rarity == "Mythic" then
		-- three rings of petals, closed like a bud; each blow opens one
		local petals = {}
		for ringNo, n in { 6, 8, 10 } do
			for i = 1, n do
				table.insert(petals, { M = prop("LotusPetal", 0.55 + 0.3 * ringNo, if ringNo == 1 then rgb(255, 238, 238) elseif ringNo == 2 then rgb(255, 205, 215) else WHITE), Ring = ringNo, At = (i + ringNo * 0.5) / n * 2 * PI })
			end
		end
		local open = { 0, 0, 0 }
		local goal = { 0.02, 0.05, 0.08 }
		local low, high, back = plate("rune", bright), plate("rune", color), board("rune", rgb(255, 150, 170), 1)
		local storm = sprites("petal", C + V3(0, -4, 0), V3(26, 1, 26), { A = rgb(255, 190, 205), B = rgb(240, 60, 100), Size = 1.3, Speed = 16, Spread = 25, Pull = V3(0, 3, 0), Life = 2, Rate = 26, Turn = 200 })
		local pour = shaft(rgb(255, 120, 150), 1)
		local spouts = {}
		if fish then
			for i = 1, 5 do
				spouts[i] = prop("WaterSpout", 0.9, rgb(255, 170, 190))
			end
		end
		local beat = 0
		local function decor(t: number, dt: number, shut: number)
			for i = 1, 3 do
				open[i] += (goal[i] * (1 - shut) - open[i]) * (1 - math.exp(-dt * (6 + 10 * shut)))
			end
			for _, p in petals do
				local o = open[p.Ring]
				p.M:PivotTo(CF(C + V3(0, -0.6, 0)) * ANG(0, p.At + t * 0.12 * (if p.Ring == 2 then -1 else 1), 0) * CF(0, 0, -(0.5 + p.Ring * 0.55)) * ANG(-(0.18 + 1.12 * o), 0, 0))
			end
			for i, s in spouts do
				local w = PI + (i - 3) * 0.62 + sin(t * 0.7) * 0.15 -- (behind the flower: one going round it passed right before the camera)
				s:PivotTo(CF(C + V3(sin(w) * 19, -20 + 14 * smooth(t), cos(w) * 19 - 3)) * ANG(0, t * 5, 0))
			end
		end
		if not phase(T, function(a, t, dt)
			decor(t, dt, 0)
			hold(mid + V3(0, 0.4, 0), dt, a, 1 + 3 * a)
			for n = beat + 1, 3 do
				if a >= 0.12 + n * 0.235 then
					beat = n
					goal[4 - n] = 1 - (3 - n) * 0.12
					blow(n, mid)
					storm:Emit(30)
				end
			end
			local k = smooth(a * 3)
			low(CF(C + V3(0, -1.6, 0)) * ANG(0, t * 0.8, 0), 30 * k, 0.1 + 0.9 * (1 - k))
			high(CF(C + V3(0, 13, 0)) * ANG(0, -t * 1.1, 0), 22 * k, 0.15 + 0.85 * (1 - k))
			back(C + V3(0, 7, -30), 58 * k, t * 14, 0.45)
			local w = 5.5 * smooth((a - 0.55) / 0.4)
			pour.Size, pour.CFrame, pour.Transparency = V3(70, w, w), CF(C + V3(0, 34, 0)) * ANG(0, 0, PI / 2), 1 - 0.32 * smooth((a - 0.55) / 0.2)
			view(-0.7 + 1.5 * a, 24 - 3 * a, 5 + 7 * smooth(a), 3.6, 60, dt, 0.05 * sin(t * 1.5))
			turnRoom(dt)
		end) or not implode(mid, 0.5, function(a, dt)
			decor(T + a, dt, 1)
			pour.Transparency = 1
		end) then
			return
		end
		clear()
		petals = {}
		for ringNo, n in { 8, 11 } do
			for i = 1, n do
				table.insert(petals, { M = prop("LotusPetal", 1.0 + 0.35 * ringNo, if ringNo == 1 then rgb(255, 222, 228) else WHITE), Ring = ringNo, At = (i + ringNo * 0.5) / n * 2 * PI })
			end
		end
		local ring, behind = plate("rune", rgb(255, 190, 200)), board("rune", rgb(255, 170, 185), 0.2)
		local fall = sprites("petal", C + V3(0, 22, 0), V3(44, 1, 30), { A = rgb(255, 205, 215), B = rgb(250, 90, 130), Size = 1.5, Speed = 5, Spread = 30, Face = Enum.NormalId.Bottom, Pull = V3(0, -5, 0), Life = 3, Rate = 34, Turn = 160 })
		fall:Emit(20)
		if not giant(W.Giant[rarity], 11, function(_, t)
			local o = backOut(t / 0.9)
			for _, p in petals do
				p.M:PivotTo(CF(C + V3(0, -1.6, 0)) * ANG(0, p.At + t * 0.1, 0) * CF(0, 0, -(2.6 + p.Ring * 1.0)) * ANG(-(0.4 + (0.55 + 0.25 * p.Ring + 0.45 * math.max(-cos(p.At + t * 0.1), 0)) * o), 0, 0))
			end
			ring(CF(C + V3(0, 0.3 + (t * 6) % 16, 0)) * ANG(0, t * 2, 0), 17, 0.2 + 0.8 * ((t * 6) % 16) / 16)
			behind(C + V3(0, 9, -14), 38, t * 22, 0.15)
		end) then
			return
		end
	elseif rarity == "Cosmic" then
		local bodies = {
			{ M = prop("PlanetPeach", 1.9), R = 27, H = 5, A = 3.6, S = 0.18, Tilt = 0.35 }, { M = prop("PlanetTeal", 1.2), R = 21, H = -4, A = 2.3, S = 0.3, Tilt = 0.1 },
			{ M = prop("MoonPaw", 0.8), R = 15, H = 2.5, A = 0.55, S = 0.5, Tilt = 0 },
		}
		local rocks = {}
		for i = 1, 22 do
			rocks[i] = { M = prop("Asteroid", rng:NextNumber(0.25, 0.6), rgb(176, 150, 220)), A = i / 22 * 2 * PI + rng:NextNumber(-0.1, 0.1), R = rng:NextNumber(8.5, 13), H = rng:NextNumber(-1.6, 1.6), Spin = rng:NextNumber(1, 4) }
		end
		local swirl, back = plate("galaxy", rgb(214, 170, 255)), board("galaxy", rgb(255, 150, 240), 1)
		local dust = sprites("glint", C + mid, V3(44, 24, 40), { A = WHITE, B = bright, Size = 1.2, Speed = 1, Pull = Vector3.zero, Light = 0.9, Rate = 50, Life = 1.6 })
		local beat = 0
		local way = 0
		local function decor(t: number, dt: number, speed: number, suck: number)
			way += dt * speed
			for i, b in bodies do
				local w, r = b.A + way * b.S, b.R * (1 - smooth((suck - (3 - i) * 0.12) / 0.6))
				local m = b.M
				if suck > 0 then
					m:ScaleTo(math.max(m:GetScale() * (1 - dt * 5 * suck), 0.03))
				end
				m:PivotTo(CF(C + mid + V3(sin(w) * r, b.H * (r / b.R), cos(w) * r)) * ANG(0.1, t * 0.5, b.Tilt))
			end
			for _, o in rocks do
				local w, r = o.A + way * (0.7 + suck * 5), o.R * (1 - smooth(suck * 1.25))
				o.M:PivotTo(CF(C + mid + V3(sin(w) * r, o.H * (r / o.R), cos(w) * r)) * ANG(t * o.Spin, t * o.Spin * 0.7, 0))
			end
		end
		if not phase(T, function(a, t, dt)
			decor(t, dt, 0.8 + 2.6 * a, 0)
			hold(mid, dt, a, 1 + 4 * a)
			for n = beat + 1, 3 do
				if a >= 0.3 + n * 0.19 then
					beat = n
					blow(n, mid)
					dust:Emit(30)
				end
			end
			swirl(CF(C + V3(0, 1.2, 0)) * ANG(0.12, t * 1.2, 0), 32 * smooth(a * 2.2), 0.25)
			back(C + V3(5, 11, -40), 50 * smooth(a * 1.6), t * 10, 0.35)
			-- right past the moon at first
			local e = smooth(a / 0.55)
			view(0.62 - 0.9 * e, 19 + 7 * e - 6 * smooth((a - 0.55) / 0.45), 3.2 + 4.5 * e, 3.4, 74 - 14 * e, dt, 0.16 * (1 - e))
			turnRoom(dt * (1 + 4 * a))
		end) then
			return
		end
		ctx.Play("ShowWhoosh")
		dust.Enabled = false
		if not phase(1.05, function(a, t, dt)
			decor(T + t, dt, 4, a)
			swellTo = 1.5 - 1.42 * smooth((a - 0.3) / 0.65)
			hold(mid, dt, 2 + 3 * a, 12)
			swirl(CF(C + V3(0, 1.2, 0)) * ANG(0.12, t * (4 + 12 * a), 0), 32 * (1 - smooth(a)), 0.1)
			back(C + V3(5, 11, -40), 50 * (1 - a), t * 60, 0.35)
			quake = math.max(quake, 0.02 * a)
			view(-0.28 + a, 20 - 8 * a, 7.7 - 3 * a, 3.4, 60 - 10 * a, dt)
			turnRoom(dt * (6 + 90 * a * a))
		end) then
			return
		end
		-- nothing at all... and the supernova
		clear()
		for _, im in starPics do
			im.ImageTransparency = 0.85
		end
		paint({ Top = rgb(2, 1, 8), Mid = rgb(6, 3, 20), Low = rgb(10, 5, 30), Stars = 0.7, Cloud = color, Clouds = 1 })
		local dot = board("flare", WHITE, 0)
		if not phase(0.55, function(_, t, dt)
			dot(C + mid, 1.6 + 0.5 * sin(t * 30), t * 90, 0)
			view(0.7, 12, 4.7, 3.4, 50, dt)
		end) then
			return
		end
		ctx.Play("ShowBoom")
		paint(PAINT.Cosmic)
		ShowWorld.Spikes(folder, C + mid, WHITE, 60, 0.7)
		ShowWorld.Shock(folder, CF(C + mid) * ANG(0.3, 0, 0.2), rgb(255, 120, 220), 90, 0.9)
		task.delay(0.1, ShowWorld.Shock, folder, CF(C + mid) * ANG(1.4, 0, 0.4), rgb(90, 160, 255), 90, 0.9)
		quake = 0.06
		tween(g.White, 0.5, { BackgroundTransparency = 0 }, Enum.EasingStyle.Quad, IN)
		if not phase(0.55, function(a, t, dt)
			dot(C + mid, 60 * out3(a), t * 40, 0)
			view(0.7, 12 + 14 * a, 5, 3.4, 50 + 40 * a, dt)
		end) then
			return
		end
		clear()
		local peach, teal, moon = prop("PlanetPeach", 1.8), prop("PlanetTeal", 0.9), prop("MoonPaw", 0.5)
		local disc, halo = plate("galaxy", rgb(230, 170, 255)), board("galaxy", rgb(255, 170, 240), 0.1)
		sprites("glint", C + mid, V3(44, 26, 26), { A = WHITE, B = bright, Size = 1.6, Speed = 1, Pull = Vector3.zero, Light = 0.9, Rate = 46 }):Emit(20)
		if not giant(W.Giant[rarity], 11, function(_, t)
			disc(CF(C + V3(0, 0.05, 0)) * ANG(0, t * 0.9, 0), 40, 0.15)
			halo(C + V3(0, 9, -22), 62, t * 14, 0.1)
			peach:PivotTo(CF(C + V3(-19, 17, -26)) * ANG(0.15, t * 0.4, 0.4))
			teal:PivotTo(CF(C + V3(sin(t * 0.9 + 1) * 15, 7, cos(t * 0.9 + 1) * 13)) * ANG(0, t, 0.2))
			moon:PivotTo(CF(C + V3(sin(t * 1.3 + 3.6) * 12, 11, cos(t * 1.3 + 3.6) * 9)) * ANG(0, 0.6 * sin(t), 0))
		end) then
			return
		end
	elseif rarity == "Secret" then
		local violet = rgb(170, 90, 255)
		local isle = prop("Isle", 1.1, rgb(150, 130, 200))
		local lock = prop("CatLock", 0.95)
		-- four chains from the dark to the lock
		local ends = { V3(-26, 17, -6), V3(26, 15, -4), V3(-24, -11, 8), V3(25, -12, 7) }
		local chains = {}
		for i, from in ends do
			local links = {}
			for j = 1, 15 do
				links[j] = prop("ChainLink", 1.05)
			end
			chains[i] = { From = from, Links = links, Broken = -1 }
		end
		local eyes = {}
		for i, s in { -1, 1 } do
			local function oval(c: Color3): Part
				local p = Instance.new("Part")
				p.Anchored, p.CanCollide, p.CanQuery, p.CastShadow, p.Material, p.Color = true, false, false, false, Enum.Material.Neon, c
				local m = Instance.new("SpecialMesh")
				m.MeshType = Enum.MeshType.Sphere
				m.Parent = p
				p.Parent = folder
				return p
			end
			eyes[i] = { Iris = oval(violet), Slit = oval(rgb(10, 3, 20)), Side = s, Gleam = board("soft", violet, 1) }
			eyes[i].Slit.Material = Enum.Material.SmoothPlastic
		end
		local bolts = { (board("bolt", rgb(214, 170, 255), 1)), (board("bolt", rgb(214, 170, 255), 1)) }
		local struck = { -9, -9 }
		local smoke = sprites("puff", C + V3(0, -3, 0), V3(40, 1, 26), { A = rgb(120, 80, 190), B = rgb(40, 20, 80), Size = 7, Speed = 3, Pull = V3(0, 1, 0), Life = 3, Rate = 10, Light = 0, Turn = 12 })
		smoke.Transparency = NumberSequence.new(0.55)
		smoke:Emit(10)
		local beat, nextHeart = 0, 0
		local snaps = { 0.46, 0.6, 0.72, 0.82 }
		if not phase(T, function(a, t, dt)
			isle:PivotTo(CF(C))
			local strain = smooth((a - 0.25) / 0.6)
			hold(mid, dt, 0.4 + 2.5 * strain, 0)
			if t >= nextHeart then
				nextHeart = t + math.max(0.3, 0.85 - 0.6 * a)
				ctx.Play("ShowHeart")
				swell *= 1.12
				ShowWorld.Shock(folder, CF(C + V3(0, 0.3, 0)), violet, 20, 0.7)
			end
			for i, s in snaps do
				if beat < i and a >= s then
					beat = i
					chains[i].Broken = t
					ctx.Play("ShowGlass")
					blow(math.min(i, 3), mid)
					struck[i % 2 + 1] = t
				end
			end
			for i, ch in chains do
				local to = mid + V3(0, -0.7, 3.9)
				local dir = to - ch.From
				for j, l in ch.Links do
					local k = j / 15
					local p = ch.From + dir * k
					local cf = CFrame.lookAt(C + p, C + to) * ANG(PI / 2, 0, 0) * ANG(0, (j % 2) * PI / 2, 0)
					if ch.Broken < 0 then
						cf += V3(sin(t * 31 + i), cos(t * 27 + j), 0) * 0.16 * strain
					else
						local q = t - ch.Broken
						local away = (p - mid).Unit * (10 + 14 * k) + V3(sin(j * 9 + i) * 9, 9 + 6 * cos(j * 5), 8 * sin(j * 3))
						cf = (cf + away * q - V3(0, 26 * q * q, 0)) * ANG(q * 9 * sin(j), q * 7, q * 8 * cos(j))
					end
					l:PivotTo(cf)
				end
			end
			local off = if beat >= 4 then t - chains[4].Broken else 0
			lock:PivotTo(CF(C + mid + V3(0, -1.3 - 30 * off * off, 4.1 + 6 * off)) * ANG(off * 8, 0, sin(t * 38) * 0.07 * strain))
			-- it opens its eyes behind the box
			local blink = if a > 0.52 and a < 0.58 then sin((a - 0.52) / 0.06 * PI) else 0
			local open = smooth((a - 0.2) / 0.12) * (1 - blink) * (0.8 + 0.35 * smooth((a - 0.7) / 0.15))
			for _, e in eyes do
				local at = CFrame.lookAt(C + V3(e.Side * 9 + sin(t) * 0.6, 12 - 2 * a, -20 + 5 * a), cam.CFrame.Position)
				local h = math.max(8.5 * open, 0.05)
				e.Iris.Size, e.Slit.Size = V3(11.5, h, 0.8), V3(1.9, h * 0.94, 0.9)
				e.Iris.CFrame, e.Slit.CFrame = at * ANG(0, 0, e.Side * 0.24), at * CF(0, 0, -0.35)
				e.Iris.Transparency = if open < 0.03 then 1 else 0
				e.Slit.Transparency = e.Iris.Transparency
				e.Gleam(at.Position - at.LookVector * 2, 26, 0, 1 - 0.55 * math.min(open, 1))
			end
			for i, b in bolts do
				local q = t - struck[i]
				b(C + V3(if i == 1 then -19 else 18, 14, -24), 44, if i == 1 then 8 else -14, if q < 0.28 then q / 0.28 else 1)
			end
			view(0.28 - 0.42 * a, 25 - 5 * a, 3 + 1.5 * a, 5.5, 58, dt, 0.03 * sin(t))
			turnRoom(dt)
		end) or not implode(mid, 0.45, function(a)
			isle:PivotTo(CF(C - V3(0, 40 * a * a, 0)))
			for _, e in eyes do
				e.Iris.Transparency, e.Slit.Transparency = 1, 1
				e.Gleam(C, 0.1, 0, 1)
			end
		end) then
			return
		end
		-- the giant, but only its shape; claws tear the picture... what it is, you see at home
		clear()
		g.White.BackgroundTransparency = 1
		paint({ Top = rgb(20, 6, 44), Mid = rgb(120, 50, 220), Low = rgb(226, 180, 255), Stars = 0.6, Cloud = WHITE, Clouds = 0.55 })
		local star = ctx.Star(if fish then 21 else 14)
		if star then
			star.Model.Parent = props
			local shade = Instance.new("Highlight")
			shade.FillColor, shade.FillTransparency, shade.OutlineColor, shade.OutlineTransparency, shade.DepthMode = rgb(12, 4, 26), 0, rgb(240, 214, 255), 0, Enum.HighlightDepthMode.Occluded
			shade.Adornee, shade.Parent = star.Model, star.Model
		end
		local rays = board("rays", rgb(240, 214, 255), 0.2)
		ctx.Play("ShowSting")
		if ctx.Bars then
			ctx.Bars(true)
		end
		title = ShowWorld.Title(g.Gui, "???", rgb(214, 180, 255), rgb(40, 14, 80), 0.16, g.Calm)
		local cut = 0
		if not phase(W.Giant[rarity], function(a, t, dt)
			if star then
				star.Place(if fish then CF(C + V3(0, 7, 0)) * ANG(0, -PI / 2 + 0.3 * sin(t), 0) else CF(C) * ANG(0, PI, 0), dt)
			end
			rays(C + V3(0, 9, -16), 70, t * 16, 0.25)
			for n = cut + 1, 3 do
				if a >= 0.5 + n * 0.11 then
					cut = n
					quake = 0.05
					ctx.Play("ShowWhoosh")
					local im = Instance.new("ImageLabel")
					im.BackgroundTransparency, im.Image, im.ImageColor3, im.AnchorPoint, im.ZIndex = 1, S.slash, rgb(250, 236, 255), Vector2.new(0.5, 0.5), 6
					im.Position, im.Size, im.SizeConstraint, im.Rotation = UDim2.fromScale(0.3 + 0.2 * n, 0.5), UDim2.fromScale(0.5, 0.5), Enum.SizeConstraint.RelativeYY, ({ 20, -26, 4 })[n]
					im.Parent = g.Gui
					tween(im, 0.1, { Size = UDim2.fromScale(1.5, 1.5) })
				end
			end
			view(0.3 - 0.5 * a, 27 - 8 * a, 5, 7.5, 58 - 8 * a, dt, 0.06 * sin(t * 2))
			turnRoom(dt)
		end) then
			return
		end
	elseif rarity == "Eternal" then
		local isle = prop("Isle", 1.15, rgb(200, 255, 240))
		local clock, long, short = prop("ClockRing", 1.55), prop("HandLong", 1.45), prop("HandShort", 1.45)
		local gears = {}
		for i, q in { { -19, 13, -20, 1.5 }, { 20, 15, -22, 1.8 }, { -22, -5, -18, 1.9 }, { 21, -6, -16, 1.4 }, { 0, 27, -24, 1.6 }, { -11, 24, -25, 1 }, { 12, -13, -18, 1.1 } } do
			gears[i] = { M = prop("Gear", q[4]), At = V3(q[1], q[2], q[3]), Dir = if i % 2 == 0 then 1 else -1, S = q[4] }
		end
		local crystals = {}
		for i = 1, 12 do
			crystals[i] = prop("BigCrystal", 0.42 + 0.12 * (i % 3), color:Lerp(WHITE, 0.2 * (i % 3)))
		end
		local dust = sprites("glint", C + mid, V3(34, 20, 26), { A = WHITE, B = bright, Size = 1.2, Speed = 2, Pull = V3(0, 1.5, 0), Light = 0.8, Rate = 34 })
		local function decor(hours: number, wheel: number, rise: number)
			isle:PivotTo(CF(C))
			local face = CF(C + V3(0, 9, -12))
			clock:PivotTo(face)
			short:PivotTo(face * CF(0, 0, 1.1) * ANG(0, 0, -hours * PI / 6))
			long:PivotTo(face * CF(0, 0, 1.6) * ANG(0, 0, -hours * 2 * PI))
			for _, q in gears do
				q.M:PivotTo(CF(C + q.At) * ANG(0, 0, wheel * q.Dir / q.S))
			end
			for i, c in crystals do
				local k = backOut((rise - i + 1) / 0.8)
				local w = -i * PI / 6
				c:PivotTo(CF(C + V3(sin(w) * 6.1, -4.4 + 4.2 * k, cos(w) * 6.1)) * ANG(0, w, 0) * ANG(0.28, 0, 0))
			end
		end
		-- twelve strokes, faster and faster
		local hour = 0
		local wheel = 0
		if not phase(T * 0.62, function(a, _, dt)
			local h = 12 * a ^ 1.5
			local i = math.floor(h)
			local e = math.min(i + backOut((h - i) / 0.55), 12)
			wheel += dt * (0.8 + 5 * a)
			decor(e, wheel, h)
			hold(mid, dt, a, 0.6 + 5 * a)
			if i > hour then
				hour = i
				ctx.Play("ShowTick")
				swell *= 1.05
				quake = 0.004 + 0.012 * a
			end
			view(-0.75 + 0.8 * smooth(a), 24 - 1.5 * a, 2 + 5 * a, 6.2 - a, 64, dt, -0.12 + 0.12 * a)
			turnRoom(dt)
		end) then
			return
		end
		-- time stands still
		blow(3, mid)
		dust.TimeScale = 0
		paint({ Top = rgb(70, 84, 104), Mid = rgb(150, 168, 180), Low = rgb(226, 240, 240), Stars = 0.6, Cloud = WHITE, Clouds = 0.7 })
		local eye = cam.CFrame
		if not phase(0.7, function(a, _, dt)
			look(eye.Position:Lerp(C + mid, 0.12 * a), C + mid, 62 - 6 * a, dt)
		end) then
			return
		end
		-- it breaks like glass, hangs in the air and runs backwards
		local shards = {}
		for i = 1, 30 do
			local w = i / 30 * 2 * PI
			shards[i] = { M = prop("Shard" .. (i % 3 + 1), rng:NextNumber(0.7, 1.5), color:Lerp(WHITE, rng:NextNumber(0.2, 0.9))), V = V3(cos(w) * rng:NextNumber(12, 24), rng:NextNumber(-10, 16), 6 + rng:NextNumber(0, 14)), S = V3(rng:NextNumber(-4, 4), rng:NextNumber(-4, 4), 0) }
		end
		g.Crack.ImageColor3 = rgb(235, 255, 250)
		local step = 0
		if not phase(T * 0.38, function(a, _, dt)
			for n = step + 1, 3 do
				if a >= (n - 1) * 0.15 then
					step = n
					ctx.Play("ShowGlass")
					quake = 0.02 * n
					g.Crack.ImageTransparency = 0.25
					g.Crack.Size = UDim2.fromScale(0.35 + 0.4 * n, 0.35 + 0.4 * n)
					g.Crack.Rotation = n * 40
					if n == 3 then
						paint(PAINT.Eternal)
						hard()
						dust.TimeScale = 1
						tween(g.Crack, 0.3, { ImageTransparency = 1, Size = UDim2.fromScale(2.4, 2.4) })
					end
				end
			end
			local b = math.clamp((a - 0.3) / 0.7, 0, 1)
			local far = if b < 0.45 then out3(b / 0.45) elseif b < 0.6 then 1 else 1 - smooth((b - 0.6) / 0.4)
			for _, s in shards do
				s.M:PivotTo(CF(C + mid + s.V * far * (if b > 0 then 1 else 0)) * ANG(s.S.X * far * 2, s.S.Y * far * 2, 0))
			end
			wheel -= dt * 16 * b
			decor(12 * (1 - 3 * b * b), wheel, 13)
			hold(mid, dt, 1 + 2 * b, -10 * b)
			view(0.05 + 0.5 * b, 22 - 3 * b, 7 - 2 * b, 5.2, 58, dt, 0.14 * b)
			turnRoom(dt * (1 - 30 * b))
		end) or not implode(mid, 0.45, function(_, dt)
			wheel -= dt * 30
			decor(-24, wheel, 13)
		end) then
			return
		end
		clear()
		g.Crack.ImageTransparency = 1
		local face, big, small, floor = prop("ClockRing", 1.5), prop("HandLong", 1.4), prop("HandShort", 1.4), prop("Isle", 1.7, rgb(200, 255, 240))
		local around, halo = {}, board("rays", rgb(190, 255, 240), 0.4)
		for i = 1, 14 do
			around[i] = prop("BigCrystal", 0.6 + 0.2 * (i % 3), color:Lerp(WHITE, 0.2 * (i % 3)))
		end
		sprites("glint", C + mid, V3(40, 24, 26), { A = WHITE, B = bright, Size = 1.5, Speed = 3, Pull = V3(0, 3, 0), Light = 0.8, Rate = 44 }):Emit(20)
		if not giant(W.Giant[rarity], 11.5, function(_, t)
			local at = CF(C + V3(0, 9.5, -9))
			face:PivotTo(at)
			big:PivotTo(at * CF(0, 0, 1) * ANG(0, 0, t * 9))
			small:PivotTo(at * CF(0, 0, 0.7) * ANG(0, 0, t * 2.4))
			floor:PivotTo(CF(C))
			halo(C + V3(0, 9.5, -14), 66, -t * 18, 0.4)
			for i, c in around do
				local w = PI + (i - 7.5) * 0.3 -- (behind it and beside it, none in front)
				c:PivotTo(CF(C + V3(sin(w) * 9.4, -5 + 5 * backOut((t - i * 0.03) / 0.5), cos(w) * 9.4)) * ANG(0, w, 0) * ANG(0.35, 0, 0))
			end
		end) then
			return
		end
	else -- Divine
		local gold, pale = rgb(255, 196, 70), rgb(255, 240, 190)
		local isle = prop("Isle", 1.2, rgb(244, 222, 226))
		-- ---- night: the box alone, one star comes down to it
		local star, gleam = board("flare", WHITE, 0), board("soft", rgb(150, 170, 255), 0.3)
		local cracks = {}
		for i, q in { { 0, 17, 26 }, { -20, 24, 30 }, { 21, 20, 34 } } do
			cracks[i] = { Put = board("crack", rgb(255, 226, 150), 1), Glow = board("soft", gold, 1), At = V3(q[1], q[2], -R * 0.72), Size = q[3] * 2.3, Turn = i * 70 }
		end
		local dust = sprites("glint", C + mid, V3(40, 24, 34), { A = WHITE, B = rgb(180, 190, 255), Size = 1, Speed = 1, Pull = V3(0, 0.6, 0), Light = 0.9, Rate = 24 })
		local heart = 0
		if not phase(T * 0.2, function(a, t, dt)
			isle:PivotTo(CF(C))
			hold(mid, dt, 0.2, 0.4)
			local e = smooth(a)
			star(C + V3(14, 40, -30):Lerp(mid, e), 7 + 12 * e, t * 50, 0)
			gleam(C + mid, 20 * e, 0, 0.35)
			if t >= heart then
				heart = t + 0.8
				ctx.Play("ShowHeart")
				swell *= 1.08
			end
			view(0.55 - 0.45 * a, 40 - 14 * e, 9 - 5 * e, 6, 56, dt)
			turnRoom(dt)
		end) then
			return
		end
		blow(1, mid)
		star(C, 0.1, 0, 1)
		-- ---- the sky cracks, three times, and bursts
		local step = 0
		if not phase(T * 0.2, function(a, t, dt)
			hold(mid, dt, 0.5 + a, 1)
			for n = step + 1, 3 do
				if a >= (n - 1) * 0.3 then
					step = n
					ctx.Play("ShowGlass")
					quake = 0.016 * n
					ShowWorld.Rush(g, pale, 0.4)
				end
			end
			for i, c in cracks do
				local k = if step >= i then backOut((a - (i - 1) * 0.3) / 0.12) else 0
				c.Put(C + c.At, c.Size * k * (1 + 0.12 * a), c.Turn, if k > 0 then 0 else 1)
				c.Glow(C + c.At - V3(0, 0, 2), c.Size * (0.7 + 0.1 * sin(t * 20)) * k, 0, if k > 0 then 0.35 else 1)
			end
			quake = math.max(quake, 0.006 * step)
			view(0.1, 26 + 3 * a, 4 - 2 * a, 6 + 5 * smooth(a), 60 + 6 * a, dt)
			turnRoom(dt)
		end) then
			return
		end
		ctx.Play("ShowGlass")
		ctx.Play("ShowBoom")
		for _, c in cracks do
			c.Put(C, 0.1, 0, 1)
			c.Glow(C, 0.1, 0, 1)
		end
		paint(PAINT.Heaven)
		dust:Destroy()
		gleam(C, 0.1, 0, 1)
		flash(1, 0.7)
		quake = 0.05
		local shards = {}
		for i = 1, 26 do
			shards[i] = { M = prop("Shard" .. (i % 3 + 1), rng:NextNumber(1.2, 3), rgb(60, 60, 150):Lerp(rgb(190, 200, 255), rng:NextNumber())), From = V3(rng:NextNumber(-26, 26), rng:NextNumber(2, 26), -34), V = V3(rng:NextNumber(-13, 13), rng:NextNumber(-8, 9), rng:NextNumber(34, 62)), S = V3(rng:NextNumber(-6, 6), rng:NextNumber(-6, 6), 0) }
		end
		-- ---- heaven: clouds, an avenue of columns (or fountains in all colours for a fish), the gate opens
		local clouds, avenue = {}, {}
		for i = 1, 16 do
			local s = if i % 2 == 0 then 1 else -1
			clouds[i] = { M = prop("CloudPuff", rng:NextNumber(1, 2), HAZE[i % 3 + 1]), At = V3(s * rng:NextNumber(9, 30), rng:NextNumber(-9, -4), 14 - i * 2.8), S = s }
		end
		for i = 1, 8 do
			avenue[i] = prop(if fish then "WaterSpout" else "Column", if fish then 0.95 else 0.85, if fish then RAIN[(i - 1) % 6 + 1]:Lerp(WHITE, 0.45) else nil)
		end
		local gate, left, right = prop("GateFrame", 1.35), prop("DoorL", 1.35), prop("DoorR", 1.35)
		local sun, rays, core = prop("HaloSun", 1.9), board("rays", pale, 1), board("soft", WHITE, 1)
		local rainbow = {}
		for i, c in RAIN do
			local p = (shows.ShockRing :: any).Main:Clone() :: BasePart
			p.Material, p.Color, p.Transparency = Enum.Material.Neon, c, 1
			p.Parent = folder
			rainbow[i] = p
		end
		local halos = { prop("HaloSun", 0.62), prop("HaloSun", 0.5), prop("HaloSun", 0.4) }
		local wings = { prop("WingL", 0.1), prop("WingR", 0.1) }
		local feathers = sprites("feather", C + V3(0, 24, -4), V3(46, 1, 34), { A = WHITE, B = pale, Size = 1.6, Speed = 4, Spread = 30, Face = Enum.NormalId.Bottom, Pull = V3(0, -3.4, 0), Life = 3.4, Rate = 26, Light = 0.4 })
		feathers:Emit(16)
		local clock = 0
		local function heaven(dt: number, build: number, doors: number, light: number)
			clock += dt
			local t = clock
			isle:PivotTo(CF(C))
			for i, c in clouds do
				c.M:PivotTo(CF(C + c.At + V3(c.S * 40 * (1 - out3(build * 1.4 - i * 0.02)), sin(t * 0.8 + i) * 0.5, 0)) * ANG(0, i, 0))
			end
			for i, c in avenue do
				local s = if i % 2 == 0 then 1 else -1
				local row = math.ceil(i / 2)
				c:PivotTo(CF(C + V3(s * (9.5 + row * 1.3), -26 + 23 * backOut(build * 1.8 - row * 0.16), 9 - row * 6)) * ANG(0, if fish then t * 4 * s else 0, 0))
			end
			local g0 = CF(C + V3(0, -30 + 28.6 * backOut(build * 1.35 - 0.3), -17))
			gate:PivotTo(g0)
			left:PivotTo(g0 * CF(-7.4, 0, 0) * ANG(0, -1.9 * doors, 0))
			right:PivotTo(g0 * CF(7.4, 0, 0) * ANG(0, 1.9 * doors, 0))
			sun:PivotTo(CF(C + V3(0, -20 + 31 * smooth(build * 1.2 - 0.2), -22)) * ANG(0, 0, t * 0.35))
			rays(C + V3(0, 9, -21), 30 + 60 * light, t * 16, 1 - 0.75 * light)
			core(C + V3(0, 7.5, -18), 34 * light, 0, 1 - 0.85 * light)
			for i, p in rainbow do
				local r = (25.5 - i * 1.55) * 2 * smooth(light * 1.3 - i * 0.05)
				p.Size, p.CFrame, p.Transparency = V3(math.max(r, 0.1), 1.2, math.max(r, 0.1)), CF(C + V3(0, -5, -34 + i * 1.3)) * ANG(PI / 2, 0, 0), if light > 0.02 then 0.12 else 1
			end
		end
		if not phase(T * 0.25, function(a, t, dt)
			for _, s in shards do
				s.M:PivotTo(CF(C + s.From + s.V * t * 1.3) * ANG(s.S.X * t, s.S.Y * t, 0))
			end
			local d = smooth((a - 0.55) / 0.45)
			heaven(dt, a / 0.62, d, d)
			hold(mid, dt, 0.4, 0.25)
			view(-0.5 + 0.5 * smooth(a), 31 - 5 * a, 2 + 3 * a, 8 - 2 * a, 66 - 4 * a, dt)
			turnRoom(dt)
		end) then
			return
		end
		for _, s in shards do
			s.M:Destroy()
		end
		-- ---- halos come down, wings unfold, three blows of light
		ctx.Play("ShowRise")
		local beat = 0
		local function crown(up: Vector3, open: number, drop: number, t: number)
			for i, h in halos do
				h:PivotTo(CF(C + up + V3(0, (4.6 - i * 2.2) + 26 * (1 - smooth(drop * 1.5 - i * 0.2)), 0)) * ANG(PI / 2 + 0.12 * sin(t + i), 0, 0) * ANG(0, 0, t * (if i % 2 == 0 then -1.2 else 1.2)))
			end
			for i, w in wings do
				local s = if i == 1 then -1 else 1
				w:ScaleTo(math.max(1.15 * open, 0.05))
				w:PivotTo(CF(C + up + V3(s * 1.8, -1.5, -2.2)) * ANG(0, s * (0.9 * (1 - open) + 0.16 + 0.14 * sin(t * 3.4)), s * (0.5 * (1 - open))))
			end
		end
		if not phase(T * 0.27, function(a, t, dt)
			heaven(dt, 2, 1, 1)
			local up = mid + V3(0, 3.6 * smooth(a), 0)
			hold(up, dt, 0.4 + 1.6 * a, 0.3 + 4 * a * a)
			crown(up, backOut((a - 0.12) / 0.3), a * 1.6, t)
			for n = beat + 1, 3 do
				if a >= 0.25 + n * 0.2 then
					beat = n
					blow(n, up)
					feathers:Emit(20)
				end
			end
			view(0.34 * sin(a * PI), 25 - 4 * a, 5 + 1.5 * a, 5.4 + 2.4 * a, 62, dt)
			turnRoom(dt)
		end) then
			return
		end
		local top = mid + V3(0, 3.6, 0)
		if not implode(top, 0.6, function(a, dt)
			heaven(dt, 2, 1, 1 + 0.6 * a)
			crown(top, 1 - 0.9 * a * a, 2, clock)
		end) then
			return
		end
		-- ---- the giant between its wings, in front of the sun
		clear()
		isle = prop("Isle", 1.9, rgb(244, 222, 226))
		clouds, avenue = {}, {}
		for i = 1, 14 do
			local s = if i % 2 == 0 then 1 else -1
			clouds[i] = prop("CloudPuff", rng:NextNumber(1, 1.9), HAZE[i % 3 + 1])
			clouds[i]:PivotTo(CF(C + V3(s * rng:NextNumber(11, 30), rng:NextNumber(-7, -2), 6 - i * 2.2)) * ANG(0, i, 0))
		end
		for i = 1, 6 do
			local s = if i % 2 == 0 then 1 else -1
			avenue[i] = prop(if fish then "WaterSpout" else "Column", 1.1, if fish then RAIN[i]:Lerp(WHITE, 0.45) else nil)
			avenue[i]:PivotTo(CF(C + V3(s * (15 + math.ceil(i / 2) * 2.4), -2, -2 - math.ceil(i / 2) * 7)))
		end
		sun, rays, core = prop("HaloSun", 2.5), board("rays", pale, 0.2), board("soft", WHITE, 0.3)
		wings = { prop("WingL", 0.1), prop("WingR", 0.1) }
		local over = prop("HaloSun", 0.55)
		rainbow = {}
		for i, c in RAIN do
			local p = (shows.ShockRing :: any).Main:Clone() :: BasePart
			local r = (34 - i * 1.9) * 2
			p.Material, p.Color, p.Transparency, p.Size, p.CFrame = Enum.Material.Neon, c, 0.12, V3(r, 1.2, r), CF(C + V3(0, -4, -38 + i * 1.3)) * ANG(PI / 2, 0, 0)
			p.Parent = folder
			rainbow[i] = p
		end
		feathers = sprites("feather", C + V3(0, 26, 0), V3(46, 1, 30), { A = WHITE, B = pale, Size = 1.8, Speed = 4, Spread = 30, Face = Enum.NormalId.Bottom, Pull = V3(0, -4, 0), Life = 3.2, Rate = 34, Light = 0.4 })
		feathers:Emit(30)
		local stars = sprites("star", C + V3(0, 4, 0), V3(20, 4, 10), { A = pale, B = gold, Size = 1.5, Speed = 26, Pull = V3(0, -18, 0), Light = 0.5 })
		local pops = 0
		if not giant(W.Giant[rarity], 12.5, function(_, t)
			isle:PivotTo(CF(C))
			sun:PivotTo(CF(C + V3(0, 10, -11)) * ANG(0, 0, t * 0.4))
			rays(C + V3(0, 10, -15), 74 + 4 * sin(t * 5), t * 14, 0.2)
			core(C + V3(0, 8, -12), 34, 0, 0.4)
			over:PivotTo(CF(C + V3(0, 15.5 + 0.3 * sin(t * 2), 0)) * ANG(PI / 2 - 0.2, 0, 0) * ANG(0, 0, t))
			local open = backOut((t - 0.35) / 0.7)
			for i, w in wings do
				local s = if i == 1 then -1 else 1
				w:ScaleTo(math.max(1.5 * open, 0.05))
				w:PivotTo(CF(C + V3(s * 3.2, 4.5, -4.5)) * ANG(0, s * (0.2 + 0.16 * sin(t * 2.6)), 0))
			end
			if t > 0.5 + pops * 0.7 then
				pops += 1
				stars:Emit(26)
				ShowWorld.Shock(folder, CF(C + V3(0, 0.6, 0)), RAIN[(pops - 1) % 6 + 1], 60, 1)
			end
		end) then
			return
		end
	end
	if title then
		for _, d in title:GetDescendants() do
			if d:IsA("UIScale") then
				tween(d, 0.2, { Scale = 1.4 })
			elseif d:IsA("TextLabel") then
				tween(d, 0.2, { TextTransparency = 1 })
			elseif d:IsA("UIStroke") then
				tween(d, 0.2, { Transparency = 1 })
			end
		end
	end
end

-- Runs the show in its own world and comes back to the camera where it was. Whatever happens in it, everything is put back.
-- Returns whether it was seen to the end.
function ShowWorld.Run(ctx: Context): boolean
	if not ShowWorld.Has(ctx.Rarity) then
		return false
	end
	local cam = ctx.Camera
	local home, fov = cam.CFrame, cam.FieldOfView
	local g = ShowWorld.Glass(ctx.Gui)
	local folder = Instance.new("Folder")
	folder.Name = "ShowWorld"
	folder.Parent = workspace
	local stars: { Star } = {}
	local make = ctx.Star
	ctx.Star = function(tall: number): Star?
		local s = make(tall)
		if s then
			table.insert(stars, s)
			if not s.Model.Parent then
				s.Model.Parent = folder
			end
		end
		return s
	end
	Lighting:SetAttribute("ShowStage", true) -- (DayNightController: clear noon light, whatever the hour)
	-- notices and alerts wait until you are back (they are also in the chat)
	local quiet: { ScreenGui } = {}
	for _, name in { "Notifications", "EventAlerts" } do
		local s = ctx.Gui.Parent and ctx.Gui.Parent:FindFirstChild(name)
		if s and s:IsA("ScreenGui") and s.Enabled then
			s.Enabled = false
			table.insert(quiet, s)
		end
	end
	local ok, err = pcall(perform, ctx, g, folder)
	for _, s in quiet do
		s.Enabled = true
	end
	if not ok then
		warn("[ShowWorld] " .. tostring(err))
	end
	local seen = ok and not ctx.Over()
	-- white, and home again
	if seen then
		tween(g.White, 0.22, { BackgroundTransparency = 0 })
		task.wait(0.24)
	end
	g.White.BackgroundTransparency = 0
	g.Black.BackgroundTransparency, g.Edge.ImageTransparency, g.Speed.ImageTransparency, g.Crack.ImageTransparency = 1, 1, 1, 1
	for _, d in g.Gui:GetChildren() do
		if d ~= g.White and d ~= g.Black and d ~= g.Edge and d ~= g.Speed and d ~= g.Crack then
			d:Destroy()
		end
	end
	for _, s in stars do
		pcall(s.Drop)
	end
	Lighting:SetAttribute("ShowStage", nil)
	folder:Destroy()
	cam.CFrame, cam.FieldOfView = home, fov
	if ctx.Bars then
		ctx.Bars(false)
	end
	if ctx.White then
		ctx.White()
	end
	tween(g.White, 0.55, { BackgroundTransparency = 1 })
	task.delay(0.6, g.Gui.Destroy, g.Gui)
	return seen
end

return ShowWorld
