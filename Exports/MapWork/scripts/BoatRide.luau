-- The ferry ride (redone 2026-12-22, owner request: more dramatic, still short). FishingController calls Play and does the
-- housekeeping. Everything here is drawn on this client only: the course is measured in studs along a curve (s). A swell
-- grows out of the flat sea under the boat, lifts it, carries it along with fish jumping beside it and through the cat-eared
-- arch, and sinks away before the dock (2026-12-24, owner request; before, the boat leapt off a wave that stood still).
-- Numbers: Config.Fishing.Ride. Models: Assets.Ride (Exports/MapWork/ride.py, swell.py: the wave's skin and its bones).
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local Config = require(ReplicatedStorage.Shared.Config)
local FishMotion = require(ReplicatedStorage.Shared.FishMotion)
local UIKit = require(script.Parent.UIKit)
local SoundController = require(script.Parent.SoundController)
local F = Config.Fishing
local R = F.Ride
local Assets = ReplicatedStorage:WaitForChild("Assets")
local player = Players.LocalPlayer

local BoatRide = {}

local function smooth(x: number): number
	x = math.clamp(x, 0, 1)
	return x * x * (3 - 2 * x)
end
local function lerp(a: number, b: number, k: number): number
	return a + (b - a) * k
end

-- ---------------------------------------------------------------- the course

type Course = { L: number, Pos: { Vector3 }, Time: { number }, Speed: { number }, Crest: number, Arch: number }

-- positions every stud along a smooth curve through R.Course (offsets from the dock), and when the boat is there
local function makeCourse(dock: Vector3, home: boolean, rideTime: number): Course
	local P = {}
	for _, p in R.Course do
		table.insert(P, dock + Vector3.new(p[1], 0, p[2]))
	end
	table.insert(P, 1, P[1] * 2 - P[2])
	table.insert(P, P[#P] * 2 - P[#P - 1])
	local fine = {}
	for i = 2, #P - 2 do
		for k = 0, 39 do
			local t = k / 40
			local a, b, c, d = P[i - 1], P[i], P[i + 1], P[i + 2]
			table.insert(fine, (b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * (t * t) + (b * 3 - a - c * 3 + d) * (t * t * t)) * 0.5)
		end
	end
	table.insert(fine, P[#P - 1])
	local pos = { fine[1] }
	local left = 1
	for i = 2, #fine do
		local a, b = fine[i - 1], fine[i]
		local len = (b - a).Magnitude
		local at = left
		while at <= len do
			table.insert(pos, a:Lerp(b, at / len))
			at += 1
		end
		left = at - len
	end
	if home then
		local r = {}
		for i = #pos, 1, -1 do
			table.insert(r, pos[i])
		end
		pos = r
	end
	local L = #pos - 1
	local crest = if home then R.WaveAt else L - R.WaveAt
	local arch = if home then R.ArchAt else L - R.ArchAt
	-- the speed: slow motion over the wave, a gentle start from the dock or stop at it
	local time, speed = { 0 }, {}
	for i = 1, L + 1 do
		local s = i - 1
		local v = 1
		local fly = (s - crest) / R.Flight
		v *= 1 - (1 - R.SlowMotion) * smooth((fly + 0.02) / 0.18) * (1 - smooth((fly - 0.8) / 0.2))
		if home then
			v *= math.min(1, math.sqrt(s / 70) + 0.12)
		else
			v *= math.min(1, math.sqrt((L - s) / 130) + 0.04)
		end
		speed[i] = v
		if i > 1 then
			time[i] = time[i - 1] + 2 / (v + speed[i - 1])
		end
	end
	local k = rideTime / time[L + 1]
	for i = 1, L + 1 do
		time[i] *= k
	end
	return { L = L, Pos = pos, Time = time, Speed = speed, Crest = crest, Arch = arch }
end

local function posAt(c: Course, s: number): Vector3
	s = math.clamp(s, 0, c.L)
	local i = math.min(math.floor(s), c.L - 1)
	return c.Pos[i + 1]:Lerp(c.Pos[i + 2], s - i)
end
local function dirAt(c: Course, s: number): Vector3
	return (posAt(c, math.min(s + 5, c.L)) - posAt(c, math.max(s - 5, 0))).Unit
end

-- ---------------------------------------------------------------- effects

local function emitter(parent: Instance, props: { [string]: any }): ParticleEmitter
	local e = Instance.new("ParticleEmitter")
	for k, v in props do
		(e :: any)[k] = v
	end
	e.Parent = parent
	return e
end
local FOAM = ColorSequence.new(Color3.fromRGB(240, 252, 255))
local function keys(...: number): NumberSequence
	local a = { ... }
	local k = {}
	for i = 1, #a, 2 do
		table.insert(k, NumberSequenceKeypoint.new(a[i], a[i + 1]))
	end
	return NumberSequence.new(k)
end
local function part(folder: Instance, size: Vector3, cf: CFrame): Part
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
	p.Transparency = 1
	p.Size = size
	p.CFrame = cf
	p.Parent = folder
	return p
end
local function drops(parent: Instance, size: number, speed: number): ParticleEmitter
	return emitter(parent, {
		Texture = "rbxasset://textures/particles/sparkles_main.dds", Color = FOAM, Size = keys(0, size, 0.7, size * 0.7, 1, 0), Transparency = keys(0, 0, 0.7, 0.1, 1, 1),
		Lifetime = NumberRange.new(0.6, 1.3), Speed = NumberRange.new(speed * 0.5, speed), SpreadAngle = Vector2.new(38, 38), Acceleration = Vector3.new(0, -46, 0),
		EmissionDirection = Enum.NormalId.Top, Rate = 0, LightEmission = 0.3,
	})
end
local function mist(parent: Instance, size: number, speed: number): ParticleEmitter
	return emitter(parent, {
		Texture = "rbxasset://textures/particles/smoke_main.dds", Color = FOAM, Size = keys(0, size * 0.4, 1, size), Transparency = keys(0, 0.45, 0.5, 0.7, 1, 1),
		Lifetime = NumberRange.new(0.6, 1.1), Speed = NumberRange.new(speed * 0.4, speed), SpreadAngle = Vector2.new(50, 50), Drag = 2, RotSpeed = NumberRange.new(-60, 60), Rotation = NumberRange.new(0, 360),
		EmissionDirection = Enum.NormalId.Top, Rate = 0, LightEmission = 0.12,
	})
end
local function bigSplash(folder: Instance, at: Vector3, dir: Vector3, k: number)
	local p = part(folder, Vector3.new(9 * k, 0.4, 7 * k), CFrame.lookAt(at, at + dir))
	drops(p, 1.1 * k, 38 * k):Emit(math.floor(70 * k))
	mist(p, 11 * k, 17 * k):Emit(math.floor(13 * k))
	for i = 1, 2 do
		local ring = part(folder, Vector3.new(0.15, 6, 6), CFrame.new(at + Vector3.new(0, 0.12 * i, 0)) * CFrame.Angles(0, 0, math.rad(90)))
		ring.Shape = Enum.PartType.Cylinder
		ring.Color = Color3.fromRGB(235, 250, 255)
		ring.Material = Enum.Material.SmoothPlastic
		ring.Transparency = 0.35
		local w = (22 + 16 * i) * k
		TweenService:Create(ring, TweenInfo.new(0.9 + 0.3 * i, Enum.EasingStyle.Quart, Enum.EasingDirection.Out), { Size = Vector3.new(0.12, w, w), Transparency = 1 }):Play()
	end
end

-- ---------------------------------------------------------------- the swell

local SW = R.Swell

-- its shape, 0..1: x studs ahead of the crest; a long back and a steeper face
local function shape(x: number): number
	local len = if x < 0 then SW.Back else SW.Front
	if math.abs(x) >= len then
		return 0
	end
	return ((1 + math.cos(math.pi * x / len)) / 2) ^ (if x < 0 then 1.15 else 0.95)
end
-- to the sides it falls off, and its ends hang back a little (three columns of bones, see swell.py; side -1..1)
local function shapeAt(x: number, side: number): number
	local a = math.min(math.abs(side), 1) * 2
	local wing = SW.Wing * shape(x + SW.Lag)
	return if a <= 1 then lerp(shape(x), wing, smooth(a)) else lerp(wing, 0, smooth(a - 1))
end
-- how much of it has formed (0..1) when the boat is at s, and how far ahead of its crest the boat rides
local function grown(c: Course, home: boolean, s: number): number
	local up = smooth((s - c.Crest + SW.Forms) / SW.Forms)
	return if home then up else up * (1 - smooth((s - c.L + SW.Sinks) / (SW.Sinks - SW.Rest)))
end
local function rideAt(c: Course, home: boolean, s: number): number
	local x = lerp(SW.StartAhead, SW.Ahead, smooth((s - c.Crest + SW.Forms) / SW.Forms))
	-- (at the end it rolls on under the boat and sets it down behind itself)
	return if home then x else lerp(x, SW.EndAhead, smooth((s - c.L + SW.Sinks) / (SW.Sinks - SW.Rest)))
end

type Swell = { Pose: (CFrame, number, number, number) -> (), Height: (number, number) -> number }

-- The wave itself. Pose(crest on the sea, grown, studs moved since the last frame, dt); Height(ahead, side) = the water there.
local function makeSwell(folder: Instance): Swell
	local model = Assets.Ride.Swell:Clone()
	local root = model.PrimaryPart :: BasePart
	local foamMesh = model.Foam :: MeshPart
	local bones = {}
	for _, d in root:GetDescendants() do
		local col, row = string.match(d.Name, "^([LCR])(%d%d)$")
		if d:IsA("Bone") and col then
			table.insert(bones, { Bone = d, X = -d.Position.Z, Wing = col ~= "C", Phase = (tonumber(row) :: number) * 0.8 + (if col == "L" then 1.7 elseif col == "R" then 3.9 else 0) })
		end
	end
	model.Parent = folder
	-- flecks of foam that lie on the sea: the wave runs under them, so they climb its face, cross the crest and stay behind
	local flecks = {}
	for i = 1, SW.Flecks do
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
		p.Material = Enum.Material.SmoothPlastic
		p.Color = Color3.fromRGB(236, 250, 255)
		p.Size = Vector3.new(0.7 + math.random() * 1.1, 0.14, 1.6 + math.random() * 2.6)
		local ball = Instance.new("SpecialMesh")
		ball.MeshType = Enum.MeshType.Sphere
		ball.Parent = p
		p.Transparency = 1
		p.Parent = folder
		flecks[i] = { Part = p, X = -SW.Back + (SW.Back + SW.Front) * i / SW.Flecks, Side = math.random() * 1.5 - 0.75, Turn = (math.random() - 0.5) * 0.8 }
	end
	-- spray blown off the crest
	local crests = {}
	for _, side in { -1, 1 } do
		local p = part(folder, Vector3.new(24, 0.4, 2), CFrame.new())
		crests[side] = { Part = p, Drops = drops(p, 0.7, 15), Mist = mist(p, 6, 7) }
	end
	local k, ripple = 0, 0
	local function height(x: number, side: number): number
		return SW.Height * k * shapeAt(x, side)
	end
	return {
		Height = height,
		Pose = function(crest: CFrame, amount: number, moved: number, dt: number)
			k = amount
			ripple += dt * SW.RippleSpeed
			-- (the importer's front is +Z; flat, it lies hidden just under the sea)
			root.CFrame = crest * CFrame.new(0, -SW.Under, 0) * CFrame.Angles(0, math.pi, 0)
			for _, b in bones do
				local high = SW.Height * k * (if b.Wing then SW.Wing else 1)
				local slope = high * (shape(b.X + 1.5) - shape(b.X - 1.5)) / 3
				local y = high * shape(b.X) + SW.Ripple * k * math.sin(ripple - b.Phase)
				b.Bone.Transform = CFrame.new(0, y, if b.Wing then SW.Lag * k else 0) * CFrame.Angles(math.atan(slope), 0, 0)
			end
			local breaking = smooth((k - 0.5) / 0.4)
			foamMesh.Transparency = 1 - breaking
			for _, f in flecks do
				f.X -= moved
				if f.X < -SW.Back then
					f.X += SW.Back + SW.Front
					f.Side = math.random() * 1.5 - 0.75
				end
				local slope = (height(f.X + 1.5, f.Side) - height(f.X - 1.5, f.Side)) / 3
				local edge = math.min(1, (f.X + SW.Back) / 9, (SW.Front - f.X) / 7)
				f.Part.CFrame = crest * CFrame.new(f.Side * SW.HalfWidth, height(f.X, f.Side) - SW.Under + 0.04, -f.X) * CFrame.Angles(math.atan(slope), 0, 0) * CFrame.Angles(0, f.Turn, 0)
				f.Part.Transparency = 1 - 0.8 * math.max(edge, 0) * smooth(k * 2.5)
			end
			for side, c in crests do
				c.Part.CFrame = crest * CFrame.new(side * 12, height(0, 0.28) - 0.4, 1) * CFrame.Angles(math.rad(22), 0, 0)
				c.Drops.Rate = 45 * breaking
				c.Mist.Rate = 11 * breaking
			end
		end,
	}
end

-- a shoulder joint, bent through its Transform (these avatars use AnimationConstraints; nothing animates the copy)
local function shoulders(rider: Model?): { any }
	local found = {}
	if rider then
		for _, d in rider:GetDescendants() do
			if d:IsA("Motor6D") or d:IsA("AnimationConstraint") then
				if d.Name == "RightShoulder" or d.Name == "Right Shoulder" then
					table.insert(found, { Joint = d, Side = 1, R6 = d.Name == "Right Shoulder" })
				elseif d.Name == "LeftShoulder" or d.Name == "Left Shoulder" then
					table.insert(found, { Joint = d, Side = -1, R6 = d.Name == "Left Shoulder" })
				end
			end
		end
	end
	return found
end

-- cinema bars and the name of the place, with the rest of the screen's interface out of the way
local function screen(keep: ScreenGui)
	local gui = UIKit.new("ScreenGui", { Name = "BoatRide", ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = keep.DisplayOrder - 1, ZIndexBehavior = Enum.ZIndexBehavior.Sibling, Parent = player.PlayerGui })
	local bars = {}
	for i, y in { 0, 1 } do
		bars[i] = UIKit.new("Frame", { AnchorPoint = Vector2.new(0, y), Position = UDim2.fromScale(0, y), Size = UDim2.new(1, 0, 0, 0), BackgroundColor3 = Color3.fromRGB(22, 18, 40), BorderSizePixel = 0, Parent = gui })
		UIKit.tween(bars[i], 0.6, { Size = UDim2.new(1, 0, R.Bars, 0) }, Enum.EasingStyle.Sine)
	end
	local title = UIKit.new("TextLabel", {
		BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.24), Size = UDim2.fromScale(0.8, 0.13), Font = Enum.Font.FredokaOne, TextScaled = true,
		Text = "", TextColor3 = Color3.new(1, 1, 1), TextTransparency = 1, Parent = gui,
	})
	local stroke = UIKit.new("UIStroke", { Color = Color3.fromRGB(70, 60, 150), Thickness = 4, Transparency = 1, Parent = title })
	local hidden = {}
	for _, g in player.PlayerGui:GetChildren() do
		if g:IsA("ScreenGui") and g ~= gui and g ~= keep and g.Enabled then
			g.Enabled = false
			table.insert(hidden, g)
		end
	end
	return {
		Title = function(text: string)
			title.Text = text
			title.Position = UDim2.fromScale(0.5, 0.29)
			UIKit.tween(title, 0.6, { TextTransparency = 0, Position = UDim2.fromScale(0.5, 0.24) }, Enum.EasingStyle.Back)
			UIKit.tween(stroke, 0.6, { Transparency = 0 })
		end,
		Close = function()
			for _, g in hidden do
				g.Enabled = true
			end
			for _, b in bars do
				UIKit.tween(b, 0.4, { Size = UDim2.new(1, 0, 0, 0) }, Enum.EasingStyle.Sine)
			end
			UIKit.tween(title, 0.4, { TextTransparency = 1 })
			UIKit.tween(stroke, 0.4, { Transparency = 1 })
			task.delay(0.5, function()
				gui:Destroy()
			end)
		end,
	}
end

-- ---------------------------------------------------------------- the show

-- ctx: To ("Island"/"Home"), Dock (CFrame), Time, Gui (the ScreenGui that stays), Rider, RiderHeight, Cat, SetCat(cf), Finish() -> CFrame? (where the camera ends).
-- Returns a function that ends it and cleans up; the camera must already be Scriptable.
function BoatRide.Play(ctx): () -> ()
	local home = ctx.To == "Home"
	local camera = workspace.CurrentCamera
	local course = makeCourse(ctx.Dock.Position, home, ctx.Time)
	local crest, arch, flight = course.Crest, course.Arch, R.Flight
	local folder = Instance.new("Folder")
	folder.Name = "BoatRideShow"
	folder.Parent = workspace
	local rng = Random.new()
	local screenFx = screen(ctx.Gui)

	local function place(name: string, s: number): Model
		local m = Assets.Ride[name]:Clone()
		local p = posAt(course, s)
		m:PivotTo(CFrame.lookAt(p, p + dirAt(course, s)))
		m.Parent = folder
		return m
	end
	local swell = makeSwell(folder)
	place("CatArch", arch)
	-- the far sea takes a moment to stream in: a sheet of the same blue just under the surface hides the holes
	local sheet = part(folder, Vector3.new(2000, 1, 2000), CFrame.new(posAt(course, course.L / 2) * Vector3.new(1, 0, 1) + Vector3.new(0, F.WaterY - 7, 0)))
	sheet.Material = Enum.Material.SmoothPlastic
	sheet.Color = Color3.fromRGB(60, 190, 215)
	sheet.Transparency = 0
	-- (right under the surface while the sea near the boat is still loading, then out of sight)
	sheet.Position += Vector3.new(0, 5.6, 0)
	task.delay(1.4, function()
		sheet.Position -= Vector3.new(0, 5.6, 0)
	end)

	local boat = Assets.Sailboat:Clone()
	boat.Name = "RideBoat"
	local hull = boat.PrimaryPart :: BasePart
	local helm = (hull:FindFirstChild("Helm") :: Attachment).CFrame
	local catSpot = (hull:FindFirstChild("CatSpot") :: Attachment).CFrame
	boat.Parent = folder
	-- spray at the bow, foam and a ribbon of wake behind (the ribbon lies on the water, whatever the boat does)
	local spray = {}
	for _, side in { -1, 1 } do
		local a = Instance.new("Attachment")
		a.CFrame = CFrame.new(side * 1.9, -0.2, -6.5) * CFrame.Angles(math.rad(35), 0, math.rad(-side * 48))
		a.Parent = hull
		local d = drops(a, 0.75, 22)
		d.Rate = 60
		local m = mist(a, 4.5, 9)
		m.Rate = 16
		table.insert(spray, d)
		table.insert(spray, m)
	end
	local floatPart = part(folder, Vector3.new(4, 0.2, 2), CFrame.new(posAt(course, 0)))
	local foam = mist(floatPart, 5, 4)
	foam.Rate = 14
	local ribbons = {}
	for _, w in { { 0.2, 2.6 }, { -0.2, -2.6 } } do
		local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
		a0.Position, a1.Position = Vector3.new(w[1], 0.12, 0), Vector3.new(w[2], 0.12, 0)
		a0.Parent, a1.Parent = floatPart, floatPart
		local tr = Instance.new("Trail")
		tr.Attachment0, tr.Attachment1 = a0, a1
		tr.Color = FOAM
		tr.Transparency = keys(0, 0.25, 0.4, 0.6, 1, 1)
		tr.WidthScale = keys(0, 0.8, 1, 1.9)
		tr.Lifetime = 1.5
		tr.LightEmission = 0.2
		tr.Parent = floatPart
		table.insert(ribbons, tr)
	end

	-- the fish that leap alongside: each starts somewhere round the crest and arcs forward, a pastel ribbon behind it
	local fish = {}
	for i = 1, R.Fish do
		local kind = F.Ocean.Kinds[(i - 1) % #F.Ocean.Kinds + 1]
		local source = Assets.Fish:FindFirstChild(kind)
		if source then
			local m = source:Clone()
			for _, d in m:GetDescendants() do
				if d:IsA("ParticleEmitter") or d:IsA("Light") or d:IsA("Trail") then
					d:Destroy()
				elseif d:IsA("BasePart") then
					d.Anchored, d.CanCollide, d.CanQuery, d.CanTouch = true, false, false, false
				end
			end
			m:ScaleTo(rng:NextNumber(R.FishSize[1], R.FishSize[2]))
			m:PivotTo(CFrame.new(posAt(course, 0) - Vector3.new(0, 60, 0)))
			m.Parent = folder
			local side = if i % 2 == 0 then 1 else -1
			local from = crest - 14 + (i - 1) / R.Fish * R.FishSpread + rng:NextNumber(0, 6)
			local tail = part(folder, Vector3.new(0.2, 0.2, 0.2), m:GetPivot())
			local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
			a0.Position, a1.Position = Vector3.new(0, 0.45, 0), Vector3.new(0, -0.45, 0)
			a0.Parent, a1.Parent = tail, tail
			local tr = Instance.new("Trail")
			tr.Attachment0, tr.Attachment1 = a0, a1
			tr.Color = ColorSequence.new(Color3.fromHSV((i - 1) / R.Fish, 0.35, 1))
			tr.Transparency = keys(0, 0.2, 1, 1)
			tr.WidthScale = keys(0, 1, 1, 0.2)
			tr.Lifetime = 0.8
			tr.LightEmission = 0.4
			tr.FaceCamera = true
			tr.Enabled = false
			tr.Parent = tail
			table.insert(fish, { Rig = FishMotion.Attach(m), From = from, Len = rng:NextNumber(34, 50), High = rng:NextNumber(9, 17), Side = if side == 1 then rng:NextNumber(7, 11) else -rng:NextNumber(8, 19), Out = rng:NextNumber(0, if side == 1 then 2 else 5), Tail = tail, Trail = tr, Phase = i, State = 0 })
		end
	end

	-- both arms (PreSimulation, like every joint tweak here): one waving, both up in the air during the leap
	local joints = nil
	local arms = 0
	local clock = 0
	local pre = RunService.PreSimulation:Connect(function()
		if not joints or #joints == 0 then
			joints = shoulders(ctx.Rider)
		end
		for _, j in joints do
			local up = if j.Side == 1 then math.max(arms, 0.88) else lerp(0.18, 1, arms)
			local sway = math.sin(clock * 9) * (if j.Side == 1 then 0.28 else 0.12 * arms) + 0.18
			if j.R6 then
				j.Joint.Transform = CFrame.Angles(0, 0, j.Side * up * math.rad(170))
			else
				j.Joint.Transform = CFrame.Angles(up * math.rad(168), 0, j.Side * sway)
			end
		end
	end)

	local t0 = os.clock()
	local idx = 1
	local shot, camPos, camFocus = "", Vector3.zero, Vector3.zero
	local shakeUntil, shakePower = 0, 0
	local rose, broke, titled = false, false, false
	local wasCrest = 0
	local last = t0
	local conn = RunService.RenderStepped:Connect(function()
		local now = os.clock()
		local dt = now - last
		last = now
		local t = math.min(now - t0, ctx.Time)
		while idx < course.L and course.Time[idx + 1] < t do
			idx += 1
		end
		local span = course.Time[idx + 1] - course.Time[idx]
		local s = idx - 1 + (if span > 0 then math.clamp((t - course.Time[idx]) / span, 0, 1) else 0)
		local v = course.Speed[idx]
		clock += dt * v
		-- the boat
		local pos, dir = posAt(course, s), dirAt(course, s)
		local flat = CFrame.lookAt(pos, pos + dir)
		-- the wave under it: the boat slides a little up and down its face
		local k = grown(course, home, s)
		local ride = rideAt(course, home, s) + math.sin(clock * 1.9) * SW.Slide * k
		local crestS = math.max(s - ride, 0)
		local onSea = Vector3.new(0, F.WaterY - pos.Y, 0)
		swell.Pose(flat * CFrame.new(0, onSea.Y, ride), k, crestS - wasCrest, dt)
		wasCrest = crestS
		local bow, stern = swell.Height(ride + 6, 0), swell.Height(ride - 6, 0)
		local y = (bow + stern + 2 * swell.Height(ride, 0)) / 4
		local pitch = math.atan((bow - stern) / 12) * SW.Tilt
		local ahead = dirAt(course, math.min(s + 25, course.L))
		local heel = math.clamp((flat:VectorToObjectSpace(ahead)).X * 0.9, -0.22, 0.22)
		local cf = flat * CFrame.new(0, y + math.sin(clock * 2.6) * 0.3, 0)
			* CFrame.Angles(pitch + math.sin(clock * 5) * 0.03, 0, math.sin(clock * 2.1) * (0.05 + 0.04 * k) - heel)
		boat:PivotTo(cf)
		if ctx.Rider and ctx.RiderRoot then
			ctx.RiderRoot.CFrame = cf * helm * CFrame.new(0, ctx.RiderHeight, 0)
		end
		if ctx.SetCat then
			ctx.SetCat(cf * catSpot)
		end
		arms += ((if k > 0.6 then 1 else 0) - arms) * math.min(dt * 9, 1)
		-- water
		local power = v * (if home then smooth(s / 40) else smooth((course.L - s) / 60 + 0.05))
		for _, e in spray do
			e.Enabled = power > 0.15
			e.TimeScale = 0.35 + 0.65 * v
		end
		foam.Enabled = k < 0.15 and power > 0.1
		floatPart.CFrame = CFrame.new(onSea) * flat * CFrame.new(0, 0, 6)
		for _, r in ribbons do
			r.Enabled = k < 0.1 and power > 0.05 -- (on the wave the foam flecks show the speed)
		end
		if not rose and k > 0.45 then
			rose = true
			SoundController.Play("Splash")
		end
		if not broke and k > 0.8 then
			-- the crest breaks behind the boat
			broke = true
			SoundController.Play("BigSplash")
			for _, side in { -1, 1 } do
				bigSplash(folder, (flat * CFrame.new(side * 15, onSea.Y + swell.Height(0, 0.36), ride + 1)).Position, dir, 0.75)
			end
			shakeUntil, shakePower = now + 0.7, 0.5
		end
		-- fish
		for _, f in fish do
			local u = (s - f.From) / f.Len
			local sea = onSea + Vector3.new(0, swell.Height(ride, f.Side / SW.HalfWidth), 0) -- (they jump out of the wave)
			if u > 0 and u < 1 then
				local p0 = posAt(course, f.From + f.Len * u)
				local d = dirAt(course, f.From + f.Len * u)
				local right = d:Cross(Vector3.yAxis)
				local p = p0 + right * (f.Side + math.sign(f.Side) * f.Out * u) + sea + Vector3.new(0, 4 * f.High * u * (1 - u), 0)
				local vel = d * f.Len + Vector3.new(0, 4 * f.High * (1 - 2 * u), 0)
				f.Phase += dt * 14 * (0.4 + v)
				FishMotion.Pose(f.Rig, CFrame.lookAt(p, p + vel) * CFrame.Angles(0, 0, math.sin(u * math.pi * 2) * 0.5), math.sin(f.Phase) * 0.45)
				f.Tail.CFrame = CFrame.new(p - vel.Unit * 2)
				if f.State == 0 then
					f.State = 1
					bigSplash(folder, p0 + right * f.Side + sea, d, 0.3)
				end
				f.Trail.Enabled = true
			elseif u >= 1 and f.State == 1 then
				f.State = 2
				f.Trail.Enabled = false
				bigSplash(folder, posAt(course, f.From + f.Len) + dirAt(course, s):Cross(Vector3.yAxis) * (f.Side + math.sign(f.Side) * f.Out) + sea, dir, 0.3)
				f.Rig.Model:Destroy()
			end
		end
		-- the camera
		local want, focus, fov
		local name
		local body = flat.Position + Vector3.new(0, y, 0)
		if s < crest - 58 and not (home and s > 95) then
			name = "Bow"
			if home then
				-- casting off: round from the bow to the stern while the boat gathers way
				local k = smooth(s / 95)
				local a = math.rad(lerp(150, 14, k))
				want = body + flat:VectorToWorldSpace(Vector3.new(math.sin(a) * 27, lerp(5, 10, k), math.cos(a) * lerp(27, 32, k)))
				focus = body + Vector3.new(0, 6, 0) + dir * 12 * k
				fov = lerp(58, 68, k)
			else
				-- just above the water beside the bow, the boat charging at you
				local k = s / (crest - 58)
				want = body + flat:VectorToWorldSpace(Vector3.new(lerp(-17, -10, k), lerp(2.2, 4, k), lerp(-33, -17, k)))
				focus = body + Vector3.new(0, 6.5, 0)
				fov = lerp(64, 74, k)
			end
		elseif home and s < crest - 58 then
			name = "Bow" -- (glides on from the start) through the arch
			want = body - dir * 32 + flat.RightVector * 7.7 + Vector3.new(0, 10, 0)
			focus = body + Vector3.new(0, 6, 0) + dir * 12
			fov = 68
		elseif s < crest + flight + 9 then
			-- low on the water ahead of the wave, looking back as it rears up behind the boat; then round to its side
			name = "Surf"
			local q = smooth((s - crest + 58) / (flight + 67))
			want = flat.Position + onSea + dir * lerp(35, 7, q) + flat.RightVector * lerp(15, 31, q) + Vector3.new(0, lerp(3.4, 10, q), 0)
			focus = body + Vector3.new(0, lerp(4, 5, q), 0) - dir * lerp(4, 0, q)
			fov = lerp(66, 72, q)
		elseif home then
			-- it sails off into the light
			name = "Away"
			local q = smooth((s - crest - flight - 9) / math.max(course.L - crest - flight - 9, 1))
			want = flat.Position + onSea - dir * lerp(40, 74, q) + flat.RightVector * 11 + Vector3.new(0, lerp(17, 20, q), 0)
			focus = body + Vector3.new(0, 7, 0)
			fov = 60
		else
			-- behind the boat, through the arch, then up over it for the first look at the island
			name = "Chase"
			local k = smooth((s - arch - 4) / 90)
			want = body - dir * lerp(30, 38, k) + flat.RightVector * lerp(9, -14, k) + Vector3.new(0, lerp(13, 22, k), 0)
			focus = body + dir * lerp(16, 30, k) + Vector3.new(0, lerp(8, 4, k), 0)
			fov = lerp(76, 66, k)
			if not titled and s > arch + 12 then
				titled = true
				screenFx.Title("🏝️ Purrfect Cove")
			end
		end
		if name ~= shot then
			shot, camPos, camFocus = name, want, focus
		else
			local k = 1 - math.exp(-dt * 11)
			camPos = if name == "Chase" or name == "Away" then camPos + (want - camPos) * math.min(1, k * 1.6) else want
			camFocus += (focus - camFocus) * math.min(1, k * 2)
		end
		local c = CFrame.lookAt(camPos, camFocus)
		if now < shakeUntil then
			local p = shakePower * (shakeUntil - now) / 0.7
			c *= CFrame.new(rng:NextNumber(-p, p), rng:NextNumber(-p, p), 0) * CFrame.Angles(0, 0, rng:NextNumber(-p, p) * 0.02)
		end
		-- the last moments: glide to where the player's own camera takes over
		local endCf = ctx.Finish and ctx.Finish()
		if endCf and not home then
			local k = smooth((t - (ctx.Time - R.HandOver)) / R.HandOver)
			c = c:Lerp(endCf, k)
			fov = lerp(fov, 70, k)
		end
		camera.CFrame = c
		camera.FieldOfView = fov
	end)

	return function()
		conn:Disconnect()
		pre:Disconnect()
		screenFx.Close()
		camera.FieldOfView = 70
		folder:Destroy()
	end
end

return BoatRide
