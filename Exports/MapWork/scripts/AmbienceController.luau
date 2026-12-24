--!strict
-- Makes the map feel alive (owner request 2026-12-22): plants sway in the wind and bend away from your feet, waterfalls run,
-- butterflies by day, fireflies by night, birds high up, and quiet sounds that come from a place.
-- Purely visual and local. The map says what does what with tags (Sway, Spin, Bob, WaterFall, Butterflies, Birds,
-- AmbientSound) and attributes; parts may stream in and out at any time. Tunables: Config.Ambience.
-- One loop moves everything: every ScanEvery seconds it lists what is near and in view, and each frame it moves at most
-- MaxParts of that list in one BulkMoveTo. Nothing near means nothing to do.
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Config = require(ReplicatedStorage.Shared.Config)
local A = Config.Ambience
local SW, RE, WF = A.Sway, A.React, A.WaterFall

local AmbienceController = {}

local player = Players.LocalPlayer
local rng = Random.new()
local folder: Folder

local WIND = SW.Wind.Unit
local MAX_STEP = 0.1 -- a part that waited longer than this carries on where it was (seconds)

local function isNight(): boolean
	return ReplicatedStorage:GetAttribute("Phase") == "Night"
end

-- an attribute, or the default when it is missing or of the wrong type
local function attr(inst: Instance, name: string, default: any): any
	local v = inst:GetAttribute(name)
	return if typeof(v) == typeof(default) then v else default
end

local function newPart(class: string, name: string, size: Vector3, color: Color3): BasePart
	local p = Instance.new(class) :: BasePart
	p.Name = name
	p.Size = size
	p.Color = color
	p.Material = Enum.Material.SmoothPlastic
	p.Anchored = true
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	p.CastShadow = false
	return p
end

-- an invisible part that carries beams, particles or a sound
local function newHolder(name: string, cf: CFrame, size: Vector3): BasePart
	local p = newPart("Part", name, size, Color3.new(1, 1, 1))
	p.Transparency = 1
	p.CFrame = cf
	return p
end

-- What the camera sees (measured once per scan) -----------------------------------------------------------------------

local camPos, camLook = Vector3.zero, Vector3.zAxis
local viewSlope = 1 -- how fast the view widens with distance

local function lookAround()
	local cam = workspace.CurrentCamera
	if not cam then
		return
	end
	local cf = cam.CFrame
	camPos, camLook = cf.Position, cf.LookVector
	local size = cam.ViewportSize
	local aspect = size.X / math.max(size.Y, 1)
	viewSlope = math.tan(math.rad(cam.FieldOfView) / 2) * math.sqrt(1 + aspect * aspect) * A.ViewSlack
end

-- could a ball at `at` be on the screen?
local function inView(at: Vector3, radius: number): boolean
	local v = at - camPos
	local ahead = v:Dot(camLook)
	if ahead < -radius then
		return false
	end
	local aside = math.sqrt(math.max(0, v:Dot(v) - ahead * ahead))
	return aside < math.max(ahead, 0) * viewSlope + radius * 1.5 + 4
end

-- The parts moved this frame (the same two arrays every frame) --------------------------------------------------------

local moveParts: { BasePart } = {}
local moveFrames: { CFrame } = {}
local moveCount, lastCount = 0, 0
local checkParts = false -- a move failed: leave out parts that are no longer in the world

local function move(part: BasePart, cf: CFrame)
	moveCount += 1
	moveParts[moveCount] = part
	moveFrames[moveCount] = cf
end

-- Map parts that move: Sway, Spin, Bob --------------------------------------------------------------------------------

type Cell = { X: number, Z: number, Movers: { [any]: boolean } }
type Mover = {
	Part: BasePart,
	Kind: string,
	Home: CFrame,
	Cell: Cell,
	At: Vector3, -- the pivot in the world: distances and the wind's wave count from here
	Radius: number, -- everything of the part is within this of At
	Rest: CFrame, -- the home as seen from the pivot
	T: number, -- when it last moved
	Gone: boolean,
	-- Sway
	Amount: number,
	Rate: number,
	Off: number,
	LeanX: number,
	LeanZ: number,
	React: boolean,
	PushX: number,
	PushZ: number,
	VelX: number,
	VelZ: number,
	-- Spin and Bob
	Hinge: CFrame,
	Axis: Vector3,
	Speed: number,
	Phase: number,
}

local cells: { [number]: Cell } = {}
local moverOf: { [Instance]: Mover } = {}
local near: { Mover } = {} -- moved every frame
local far: { Mover } = {} -- take turns
local nearAt, farAt = 0, 0 -- whose turn it is

-- the wind: phases that only ever grow, shared by all plants
local windPhase, gustPhase = 0, 0

-- who is walking near the plants
local pushers: { BasePart } = {}
local pushX: { number } = {}
local pushY: { number } = {}
local pushZ: { number } = {}
local REACT_ANGLE = math.rad(RE.Angle)

local function addMover(d: Instance, kind: string)
	if moverOf[d] or not d:IsDescendantOf(workspace) then
		return
	end
	if not d:IsA("BasePart") or not d.Anchored then
		if RunService:IsStudio() then
			warn(`[AmbienceController] {kind} works only on anchored parts: {d:GetFullName()}`)
		end
		return
	end
	local part = d :: BasePart
	local home = part.CFrame
	local pivot = Vector3.zero
	if kind == "Sway" then
		pivot = attr(part, "SwayPivot", Vector3.new(0, -part.Size.Y / 2, 0))
	elseif kind == "Spin" then
		pivot = attr(part, "SpinPivot", Vector3.zero)
	elseif kind == "Bob" then
		pivot = attr(part, "BobPivot", Vector3.zero) -- (the same point for every part of a model: it floats as one)
	end
	local at = home * pivot
	local react = kind == "Sway" and attr(part, "SwayReact", false)
	local axis = attr(part, "SpinAxis", Vector3.yAxis) :: Vector3

	local x, z = math.floor(at.X / A.Cell), math.floor(at.Z / A.Cell)
	local key = x * 1e6 + z
	local cell = cells[key]
	if not cell then
		cell = { X = (x + 0.5) * A.Cell, Z = (z + 0.5) * A.Cell, Movers = {} }
		cells[key] = cell
	end
	local m: Mover = {
		Part = part,
		Kind = kind,
		Home = home,
		Cell = cell,
		At = at,
		Radius = part.Size.Magnitude / 2 + (home.Position - at).Magnitude,
		Rest = CFrame.new(-at) * home,
		T = 0,
		Gone = false,
		-- (what hangs from above swings the other way round)
		Amount = math.rad(attr(part, "SwayAmount", SW.Amount)) * (if at.Y > home.Y then -1 else 1),
		Rate = if react then SW.SmallRate else 1,
		-- only from the pivot, so the layers of one tree move as one
		Off = -at:Dot(WIND) * SW.Wave + (at.X * WIND.Z - at.Z * WIND.X) * SW.Wave * 0.4,
		LeanX = 0,
		LeanZ = 0,
		React = react,
		PushX = 0,
		PushZ = 0,
		VelX = 0,
		VelZ = 0,
		Hinge = home * CFrame.new(pivot),
		Axis = if axis.Magnitude > 0.001 then axis.Unit else Vector3.yAxis,
		Speed = if kind == "Spin" then attr(part, "SpinSpeed", A.Spin.Speed) else attr(part, "BobSpeed", A.Bob.Speed),
		Phase = if kind == "Bob" then (at.X * 0.37 + at.Z * 0.61) % (math.pi * 2) else 0,
	}
	if kind == "Spin" then
		m.Rest = CFrame.new(-pivot)
	elseif kind == "Bob" then
		m.Amount = attr(part, "BobHeight", A.Bob.Height)
	end
	cell.Movers[m] = true
	moverOf[part] = m
end

local function removeMover(d: Instance)
	local m = moverOf[d]
	if m then
		moverOf[d] = nil
		m.Gone = true
		m.Cell.Movers[m] = nil
		-- back home: a part that streams in again is the same one, and its home is read anew
		m.Part.CFrame = m.Home
	end
end

local function pose(m: Mover, now: number)
	if m.Gone then
		return
	end
	local dt = math.clamp(now - m.T, 0, MAX_STEP)
	m.T = now
	if m.Kind == "Sway" then
		local gust = SW.GustMin + (1 - SW.GustMin) * (0.5 + 0.5 * math.sin(gustPhase + m.Off * 0.35))
		local wind = windPhase * m.Rate
		local along = m.Amount * gust * (SW.Bias + math.sin(wind + m.Off))
		local across = m.Amount * gust * SW.Across * math.sin(wind * 0.73 + m.Off * 1.9)
		-- it eases toward the wind, so a plant that comes into view never jumps
		local k = math.min(1, dt * SW.Ease)
		m.LeanX += (along * WIND.X - across * WIND.Z - m.LeanX) * k
		m.LeanZ += (along * WIND.Z + across * WIND.X - m.LeanZ) * k
		if m.React then
			local toX, toZ = 0, 0
			local at = m.At
			for i = 1, #pushers do
				local dx, dz = at.X - pushX[i], at.Z - pushZ[i]
				local away = math.sqrt(dx * dx + dz * dz)
				if away < RE.Radius and math.abs(at.Y - pushY[i]) < RE.Height then
					local s = (1 - away / RE.Radius) * REACT_ANGLE / math.max(away, 0.2)
					toX += dx * s
					toZ += dz * s
				end
			end
			if toX ~= 0 or toZ ~= 0 or m.PushX ~= 0 or m.PushZ ~= 0 then
				local step = math.min(dt, 1 / 30) -- (longer steps would make the spring jumpy)
				m.VelX += ((toX - m.PushX) * RE.Stiffness - m.VelX * RE.Damping) * step
				m.VelZ += ((toZ - m.PushZ) * RE.Stiffness - m.VelZ * RE.Damping) * step
				m.PushX += m.VelX * step
				m.PushZ += m.VelZ * step
				if toX == 0 and toZ == 0 and math.abs(m.PushX) + math.abs(m.PushZ) + math.abs(m.VelX) + math.abs(m.VelZ) < 0.002 then
					m.PushX, m.PushZ, m.VelX, m.VelZ = 0, 0, 0, 0
				end
			end
		end
		move(m.Part, (CFrame.Angles(m.LeanZ + m.PushZ, 0, -m.LeanX - m.PushX) + m.At) * m.Rest)
	elseif m.Kind == "Spin" then
		m.Phase = (m.Phase + dt * m.Speed) % (math.pi * 2)
		move(m.Part, m.Hinge * CFrame.fromAxisAngle(m.Axis, m.Phase) * m.Rest)
	else
		m.Phase += dt * m.Speed
		local tilt = math.rad(A.Bob.Tilt)
		local turn = CFrame.Angles(math.sin(m.Phase * 0.8 + 1) * tilt, 0, math.sin(m.Phase * 0.6) * tilt)
		move(m.Part, (turn + m.At + Vector3.new(0, math.sin(m.Phase) * m.Amount, 0)) * m.Rest)
	end
end

-- moves up to `quota` of the list, going on from where it stopped last time
local function takeTurns(list: { Mover }, at: number, quota: number, now: number): number
	local total = #list
	for _ = 1, math.min(quota, total) do
		at = at % total + 1
		pose(list[at], now)
	end
	return at
end

local function scanMovers()
	table.clear(near)
	table.clear(far)
	local reach = math.max(SW.Far, A.Spin.Far) + A.Cell
	for _, cell in cells do
		local dx, dz = cell.X - camPos.X, cell.Z - camPos.Z
		if dx * dx + dz * dz < reach * reach then
			for m in cell.Movers do
				local away = (m.At - camPos).Magnitude
				local limit = if m.Kind == "Spin" then A.Spin.Far else SW.Far
				-- (LocalTransparencyModifier: hidden by DecorLodController)
				if away < limit and inView(m.At, m.Radius) and m.Part.LocalTransparencyModifier < 1
					and (not checkParts or m.Part:IsDescendantOf(workspace)) then
					table.insert(if away < SW.Near or m.Kind == "Spin" then near else far, m)
				end
			end
		end
	end
	checkParts = false
	-- the walkers who could touch a plant
	table.clear(pushers)
	if #near > 0 then
		for _, p in Players:GetPlayers() do
			local char = p.Character
			local root = char and char:FindFirstChild("HumanoidRootPart")
			if root and root:IsA("BasePart") and #pushers < RE.MaxPlayers and (root.Position - camPos).Magnitude < RE.Far then
				table.insert(pushers, root)
			end
		end
	end
end

-- Waterfalls: a sheet of water, streaks running down it and a little mist at the foot ---------------------------------

type Fall = { Holder: BasePart, Beams: { Beam }, Mists: { ParticleEmitter }, At: Vector3, Radius: number, On: boolean, MistOn: boolean }
local falls: { [Instance]: Fall } = {}

-- A fall that pours over a lip in a curve. Its part stands upright on the lip: top and foot of the part are the lip's and the
-- pool's height, Out is how far in front (-Z) of the lip the water lands, FootWidth its width down there.
local function addFlow(d: BasePart)
	local FL = WF.Flow
	local w0, h, out = d.Size.X, d.Size.Y, d:GetAttribute("Out") :: number
	local w1 = attr(d, "FootWidth", w0)
	local holder = newHolder("WaterFlow", d.CFrame, Vector3.new(w0, 0.2, 0.2))
	local beams: { Beam } = {}
	local function sheet(forward: number, narrow: number): Beam
		local a, b = Instance.new("Attachment"), Instance.new("Attachment")
		-- it leaves the lip straight ahead and lands straight down
		a.CFrame = CFrame.fromMatrix(Vector3.new(0, h / 2 + forward, 0), -Vector3.zAxis, Vector3.xAxis)
		b.CFrame = CFrame.fromMatrix(Vector3.new(0, -h / 2, -out - forward), -Vector3.yAxis, Vector3.xAxis)
		a.Parent, b.Parent = holder, holder
		local beam = Instance.new("Beam")
		beam.Attachment0, beam.Attachment1 = a, b
		beam.CurveSize0, beam.CurveSize1 = out * 0.73, h * 0.53
		beam.Width0, beam.Width1 = w0 * narrow, w1 * narrow
		beam.FaceCamera = false
		beam.Segments = 14
		beam.LightInfluence, beam.LightEmission = 1, 0
		beam.ZOffset = forward
		beam.Enabled = false
		beam.Parent = holder
		table.insert(beams, beam)
		return beam
	end
	local water = sheet(0, 1)
	water.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, FL.Top), ColorSequenceKeypoint.new(0.7, FL.Top:Lerp(FL.Foot, 0.35)), ColorSequenceKeypoint.new(1, FL.Foot) })
	water.Transparency = NumberSequence.new(FL.Transparency)
	for _, l in FL.Layers do
		local b = sheet(l[1], 0.97)
		b.Texture = FL.Texture
		b.TextureMode = Enum.TextureMode.Wrap
		b.TextureLength = l[2]
		b.TextureSpeed = l[3] / l[2]
		b.Transparency = NumberSequence.new(l[4])
	end
	-- the foot: drops jumping up, a little mist, and rings spreading over the pool
	local foot = newHolder("Foot", d.CFrame * CFrame.new(0, -h / 2 + 0.15, -out - 0.3), Vector3.new(w1 * 0.85, 0.1, 0.8))
	local function emitter(texture: string, rate: number): ParticleEmitter
		local e = Instance.new("ParticleEmitter")
		e.Texture, e.Rate = texture, rate
		e.LightInfluence, e.LightEmission = 1, 0
		e.EmissionDirection = Enum.NormalId.Top
		e.Enabled = false
		e.Parent = foot
		return e
	end
	local drops = emitter(WF.MistTexture, FL.DropRate * w1)
	drops.Size = NumberSequence.new(0.55, 0.2)
	drops.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.7, 0.1), NumberSequenceKeypoint.new(1, 1) })
	drops.Lifetime = NumberRange.new(0.45, 0.75)
	drops.Speed = NumberRange.new(4, 7.5)
	drops.SpreadAngle = Vector2.new(38, 38)
	drops.Acceleration = Vector3.new(0, -20, 0)
	local mist = emitter(WF.MistTexture, 1.3 * w1)
	mist.Color = ColorSequence.new(FL.Foot)
	mist.Size = NumberSequence.new(1, 2.6)
	mist.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.3, 0.6), NumberSequenceKeypoint.new(1, 1) })
	mist.Lifetime = NumberRange.new(0.9, 1.5)
	mist.Speed = NumberRange.new(0.8, 1.8)
	mist.SpreadAngle = Vector2.new(35, 35)
	local rings = emitter(FL.Ring, FL.RingRate * w1)
	rings.Orientation = Enum.ParticleOrientation.VelocityPerpendicular
	rings.Speed = NumberRange.new(0.02)
	rings.Size = NumberSequence.new(0.6, math.min(5.5, w1 * 1.1))
	rings.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.3), NumberSequenceKeypoint.new(0.6, 0.55), NumberSequenceKeypoint.new(1, 1) })
	rings.Lifetime = NumberRange.new(1.7, 2.3)
	rings.Rotation = NumberRange.new(0, 360)
	foot.Parent = holder
	holder.Parent = folder
	falls[d] = { Holder = holder, Beams = beams, Mists = { drops, mist, rings }, At = d.Position, Radius = d.Size.Magnitude / 2, On = false, MistOn = false }
end

local function addFall(d: Instance)
	if falls[d] or not d:IsA("BasePart") or not d:IsDescendantOf(workspace) then
		return
	end
	if d:GetAttribute("Out") then
		addFlow(d)
		return
	end
	local width, height = d.Size.X, d.Size.Y
	local holder = newHolder("WaterFall", d.CFrame, Vector3.new(width, 0.2, 0.2))
	-- both ends point down the fall (X) and are wide across it
	local turn = if WF.WidthAxis == "Z"
		then CFrame.fromMatrix(Vector3.zero, -Vector3.yAxis, Vector3.zAxis, -Vector3.xAxis)
		else CFrame.fromMatrix(Vector3.zero, -Vector3.yAxis, Vector3.xAxis, Vector3.zAxis)
	local beams: { Beam } = {}
	local function sheet(x: number, forward: number, wide: number): Beam
		local ends = {}
		for i, y in { height / 2, -height / 2 } do
			local a = Instance.new("Attachment")
			a.CFrame = CFrame.new(x, y, -forward) * turn
			a.Parent = holder
			ends[i] = a
		end
		local b = Instance.new("Beam")
		b.Attachment0, b.Attachment1 = ends[1], ends[2]
		b.Width0, b.Width1 = wide, wide
		b.CurveSize0, b.CurveSize1 = 0, 0
		b.FaceCamera = false
		b.Segments = 6
		b.LightInfluence = 1
		b.LightEmission = 0
		b.Enabled = false
		b.Parent = holder
		table.insert(beams, b)
		return b
	end
	local water = sheet(0, 0, width)
	-- (lava and glowing falls bring their own colours)
	local footColor = attr(d, "FootColor", WF.FootColor)
	water.Color = ColorSequence.new(attr(d, "WaterColor", WF.Color), footColor)
	water.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, WF.Transparency),
		NumberSequenceKeypoint.new(0.85, WF.Transparency),
		NumberSequenceKeypoint.new(1, math.min(1, WF.Transparency + 0.35)),
	})
	local strip = width * WF.StreakWidth / math.max(WF.Streaks, 1)
	for i = 1, WF.Streaks do
		local b = sheet((i - (WF.Streaks + 1) / 2) * strip, WF.StreakForward, strip)
		b.Texture = WF.StreakTexture
		b.TextureMode = Enum.TextureMode.Wrap
		b.TextureLength = WF.StreakLength
		b.TextureSpeed = WF.StreakSpeed * (1 + 0.17 * (i % 3))
		b.Color = ColorSequence.new(attr(d, "StreakColor", WF.StreakColor))
		b.Transparency = NumberSequence.new(WF.StreakTransparency)
		b.LightEmission = 0.2
	end

	local foot = newHolder("Foot", d.CFrame * CFrame.new(0, -height / 2, -0.5), Vector3.new(width * 0.9, 0.4, 1))
	local e = Instance.new("ParticleEmitter")
	e.Texture = WF.MistTexture
	e.Color = ColorSequence.new(footColor)
	e.LightInfluence = 1
	e.Size = NumberSequence.new(WF.MistSize * 0.5, WF.MistSize)
	e.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(0.3, 0.7),
		NumberSequenceKeypoint.new(1, 1),
	})
	e.Lifetime = NumberRange.new(1.4, 2.2)
	e.Speed = NumberRange.new(0.8, 1.8)
	e.SpreadAngle = Vector2.new(35, 35)
	e.EmissionDirection = Enum.NormalId.Top
	e.Rate = math.min(WF.MistMaxRate, WF.MistRate * width / 10)
	e.Enabled = false
	e.Parent = foot
	foot.Parent = holder
	holder.Parent = folder
	falls[d] = { Holder = holder, Beams = beams, Mists = { e }, At = d.Position, Radius = d.Size.Magnitude / 2, On = false, MistOn = false }
end

local function removeFall(d: Instance)
	local f = falls[d]
	if f then
		falls[d] = nil
		f.Holder:Destroy()
	end
end

local function scanFalls()
	for _, f in falls do
		local away = (f.At - camPos).Magnitude - f.Radius
		local on = away < WF.Far
		if on ~= f.On then
			f.On = on
			for _, b in f.Beams do
				b.Enabled = on
			end
		end
		local mist = away < WF.MistFar
		if mist ~= f.MistOn then
			f.MistOn = mist
			for _, e in f.Mists do
				e.Enabled = mist
			end
		end
	end
end

-- Butterflies (fireflies at night) and birds --------------------------------------------------------------------------

type Flyer = {
	Left: BasePart,
	Right: BasePart,
	Body: BasePart?,
	LeftAt: CFrame, -- the wings on their hinges
	RightAt: CFrame,
	P: Vector3, -- three phases of its wandering
	Dir: Vector3,
	Pos: Vector3,
	Dodge: Vector3,
	Flap: number,
	Glide: number,
	Offset: Vector3,
}
type Area = {
	Kind: string, -- "Butterflies" or "Birds"
	Frame: CFrame,
	Size: Vector3,
	Radius: number,
	Flyers: { Flyer },
	Show: boolean,
	Seen: boolean,
	Fade: number, -- 1 = invisible
	Drawn: number, -- the Fade the parts have now
	Angle: number,
	Glow: ParticleEmitter?,
	GlowHolder: BasePart?,
}
local areas: { [Instance]: Area } = {}

-- a pair of three-cornered wings (thin wedges): their long side sits on the hinge, the tip is in front or behind
local function makeFlyer(size: Vector3, color: Color3, tipBehind: boolean, body: Vector3?): Flyer
	local s = if tipBehind then 1 else -1
	local X, Y, Z = Vector3.xAxis, Vector3.yAxis, Vector3.zAxis
	local gap = if body then body.X * 0.3 else 0.03
	local out = size.Y / 2 + gap
	local f: Flyer = {
		Left = newPart("WedgePart", "Wing", size, color),
		Right = newPart("WedgePart", "Wing", size, color),
		Body = nil,
		LeftAt = CFrame.fromMatrix(-X * out, Y * s, -X, Z * s),
		RightAt = CFrame.fromMatrix(X * out, -Y * s, X, Z * s),
		P = Vector3.new(rng:NextNumber(0, 6.28), rng:NextNumber(0, 6.28), rng:NextNumber(0, 6.28)),
		Dir = Vector3.zAxis,
		Pos = Vector3.zero,
		Dodge = Vector3.zero,
		Flap = rng:NextNumber(0, 6.28),
		Glide = rng:NextNumber(0, 6.28),
		Offset = Vector3.zero,
	}
	if body then
		local b = newPart("Part", "Body", body, color)
		local mesh = Instance.new("SpecialMesh")
		mesh.MeshType = Enum.MeshType.Sphere
		mesh.Parent = b
		f.Body = b
	end
	return f
end

local function setFade(f: Flyer, fade: number)
	f.Left.LocalTransparencyModifier = fade
	f.Right.LocalTransparencyModifier = fade
	if f.Body then
		f.Body.LocalTransparencyModifier = fade
	end
end

local function fillArea(a: Area)
	local birds = a.Kind == "Birds"
	local B = if birds then A.Birds else A.Butterflies
	local first = rng:NextInteger(1, #B.Colors)
	for i = 1, rng:NextInteger(B.Count[1], B.Count[2]) do
		local color = B.Colors[(first + i) % #B.Colors + 1]
		local f = makeFlyer(B.Wing, color, birds, if birds then A.Birds.Body else nil)
		if birds then
			-- a loose V behind the first one
			local side = if i % 2 == 0 then 1 else -1
			local row = i // 2
			f.Offset = Vector3.new(side * row, rng:NextNumber(-0.25, 0.25), row * 0.9) * A.Birds.Spread
		end
		setFade(f, 1)
		f.Left.Parent, f.Right.Parent = folder, folder
		if f.Body then
			f.Body.Parent = folder
		end
		table.insert(a.Flyers, f)
	end
	a.Drawn = 1
end

local function emptyArea(a: Area)
	for _, f in a.Flyers do
		f.Left:Destroy()
		f.Right:Destroy()
		if f.Body then
			f.Body:Destroy()
		end
	end
	table.clear(a.Flyers)
end

local function addArea(d: Instance, kind: string)
	if areas[d] or not d:IsA("BasePart") or not d:IsDescendantOf(workspace) then
		return
	end
	areas[d] = {
		Kind = kind,
		Frame = d.CFrame,
		Size = d.Size,
		Radius = d.Size.Magnitude / 2,
		Flyers = {},
		Show = false,
		Seen = false,
		Fade = 1,
		Drawn = 1,
		Angle = rng:NextNumber(0, 6.28),
		Glow = nil,
		GlowHolder = nil,
	}
end

local function removeArea(d: Instance)
	local a = areas[d]
	if a then
		areas[d] = nil
		emptyArea(a)
		if a.GlowHolder then
			a.GlowHolder:Destroy()
		end
	end
end

local function makeFireflies(a: Area): ParticleEmitter
	local F = A.Fireflies
	local holder = newHolder("Fireflies", a.Frame, a.Size)
	local e = Instance.new("ParticleEmitter")
	e.Texture = F.Texture
	e.Color = ColorSequence.new(F.Color)
	e.LightEmission = 1
	e.LightInfluence = 0
	e.Size = NumberSequence.new(F.Size)
	-- they glow up twice before they go
	e.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(0.2, 0.25),
		NumberSequenceKeypoint.new(0.45, 0.85),
		NumberSequenceKeypoint.new(0.7, 0.25),
		NumberSequenceKeypoint.new(1, 1),
	})
	e.Lifetime = NumberRange.new(F.Life[1], F.Life[2])
	e.Speed = NumberRange.new(F.Speed[1], F.Speed[2])
	e.SpreadAngle = Vector2.new(180, 180)
	e.Rate = math.clamp(a.Size.X * a.Size.Z / 100 * F.PerArea, 0.4, F.MaxRate)
	e.Enabled = false
	e.Parent = holder
	holder.Parent = folder
	a.Glow, a.GlowHolder = e, holder
	return e
end

local function scanAreas(night: boolean)
	for _, a in areas do
		local away = (a.Frame.Position - camPos).Magnitude - a.Radius
		local reach = if a.Kind == "Birds" then A.Birds.Far else A.Butterflies.Far
		-- (a little slack, so standing on the edge doesn't flicker)
		a.Show = not night and away < reach + (if a.Show then 10 else 0)
		a.Seen = inView(a.Frame.Position, a.Radius + 8)
		if a.Show and #a.Flyers == 0 then
			fillArea(a)
		end
		if a.Kind == "Butterflies" then
			local on = night and away < A.Fireflies.Far
			local glow = a.Glow
			if on and not glow then
				glow = makeFireflies(a)
			end
			if glow and glow.Enabled ~= on then
				glow.Enabled = on
			end
		end
	end
end

-- wings up by `up` radians
local function placeFlyer(f: Flyer, cf: CFrame, up: number)
	move(f.Left, cf * CFrame.Angles(0, 0, -up) * f.LeftAt)
	move(f.Right, cf * CFrame.Angles(0, 0, up) * f.RightAt)
	if f.Body then
		move(f.Body, cf)
	end
end

local function flutter(a: Area, dt: number, playerAt: Vector3?)
	local B = A.Butterflies
	local half = a.Size / 2
	for _, f in a.Flyers do
		-- each way at about the same speed, however big the area is
		local p = f.P + Vector3.new(B.Speed / math.max(half.X, 1), B.Speed * 0.6 / math.max(half.Y, 1), B.Speed * 0.83 / math.max(half.Z, 1)) * dt
		f.P = p
		local at = a.Frame * Vector3.new(half.X * 0.9 * math.sin(p.X), half.Y * 0.9 * math.sin(p.Y), half.Z * 0.9 * math.sin(p.Z))
		local dodge = Vector3.zero
		if playerAt then
			local v = at + f.Dodge - playerAt
			local away = v.Magnitude
			if away < B.FleeRadius then
				-- away from the player and a little up
				local flat = Vector3.new(v.X, math.max(v.Y, 0) + 1.5, v.Z)
				dodge = flat.Unit * B.Flee * math.min(1, 2 * (1 - away / B.FleeRadius))
			end
		end
		f.Dodge += (dodge - f.Dodge) * math.min(1, dt * B.FleeEase)
		f.Flap += dt * B.Flap * (1 + f.Dodge.Magnitude / B.Flee * 0.6)
		local pos = at + f.Dodge + Vector3.new(0, math.sin(f.Flap * 0.31) * 0.2, 0)
		local step = pos - f.Pos
		f.Pos = pos
		local flatStep = Vector3.new(step.X, 0, step.Z)
		if flatStep.Magnitude > 0.001 and flatStep.Magnitude < 3 then
			local dir = f.Dir + (flatStep.Unit - f.Dir) * math.min(1, dt * 5)
			if dir.Magnitude > 0.05 then
				f.Dir = dir
			end
		end
		placeFlyer(f, CFrame.lookAlong(pos, f.Dir) * CFrame.Angles(0.25, 0, 0), 0.45 + math.sin(f.Flap) * 0.85)
	end
end

local function glide(a: Area, dt: number)
	local B = A.Birds
	local radius = math.max(8, math.min(a.Size.X, a.Size.Z) / 2)
	a.Angle = (a.Angle + dt * B.Speed / radius) % (math.pi * 2)
	local c, s = math.cos(a.Angle), math.sin(a.Angle)
	local frame = CFrame.lookAlong(a.Frame.Position + Vector3.new(c * radius, 0, s * radius), Vector3.new(-s, 0, c))
	local bank = CFrame.Angles(0, 0, -math.rad(B.Bank))
	for _, f in a.Flyers do
		f.Flap += dt * B.Flap
		f.Glide += dt * B.FlapEvery
		local flapping = math.clamp(math.sin(f.Glide) * 2 - 0.6, 0, 1) -- (0 = gliding)
		local drift = Vector3.new(math.sin(f.Glide * 0.7) * 0.8, math.sin(f.Glide * 1.1) * 0.8, 0)
		placeFlyer(f, frame * CFrame.new(f.Offset + drift) * bank, 0.14 + math.sin(f.Flap) * 0.5 * flapping)
	end
end

local function flyAreas(dt: number)
	local playerAt: Vector3? = nil
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if root and root:IsA("BasePart") then
		playerAt = root.Position
	end
	for _, a in areas do
		if #a.Flyers > 0 then
			a.Fade = math.clamp(a.Fade + (if a.Show then -dt else dt) / A.FadeTime, 0, 1)
			if a.Fade ~= a.Drawn then
				a.Drawn = a.Fade
				for _, f in a.Flyers do
					setFade(f, a.Fade)
				end
			end
			if a.Fade >= 1 and not a.Show then
				emptyArea(a)
			elseif a.Seen then
				if a.Kind == "Birds" then
					glide(a, dt)
				else
					flutter(a, dt, playerAt)
				end
			end
		end
	end
end

-- Sounds from a place: one AudioPlayer per sound feeds an AudioEmitter at every spot that has it. The 2D sounds of
-- SoundController go straight to their own output, so the two don't touch each other. -----------------------------------

type SoundInfo = { Asset: string, Volume: number, Near: number, Far: number, When: string? }
type Source = { Info: SoundInfo, Player: AudioPlayer, Spots: { [Instance]: BasePart }, On: boolean }
local sources: { [string]: Source } = {}
local sourceOf: { [Instance]: Source } = {}
local listening = false

-- the engine already makes a listener at the camera; only without one, make our own
local function needListener()
	if listening then
		return
	end
	listening = true
	-- (the engine makes its own shortly after joining; scripts may not read DefaultListenerLocation)
	task.wait(5)
	local cam = workspace.CurrentCamera
	if cam and not cam:FindFirstChildWhichIsA("AudioListener", true) then
		local listener = Instance.new("AudioListener")
		listener.Parent = cam
		local output = Instance.new("AudioDeviceOutput")
		output.Parent = folder
		local wire = Instance.new("Wire")
		wire.SourceInstance = listener
		wire.TargetInstance = output
		wire.Parent = listener
	end
end

local function addSound(d: Instance)
	if sourceOf[d] or not d:IsA("BasePart") or not d:IsDescendantOf(workspace) then
		return
	end
	local name = d:GetAttribute("SoundName")
	local info = if typeof(name) == "string" then (A.Sounds :: { [string]: SoundInfo })[name] else nil
	if not info then
		if RunService:IsStudio() then
			warn(`[AmbienceController] no sound "{name}" in Config.Ambience.Sounds: {d:GetFullName()}`)
		end
		return
	end
	if info.Asset == "" then
		return
	end
	task.spawn(needListener)
	local source = sources[name :: string]
	if not source then
		local p = Instance.new("AudioPlayer")
		p.Name = "Ambient_" .. name :: string
		p.Asset = info.Asset
		p.Looping = true
		p.Volume = 0
		p.Parent = folder
		source = { Info = info, Player = p, Spots = {}, On = false }
		sources[name :: string] = source
	end
	local spot = newHolder("AmbientSound", d.CFrame, Vector3.one)
	local emitter = Instance.new("AudioEmitter")
	-- full up to Near, then quickly softer, silent from Far on
	emitter:SetDistanceAttenuation({
		[info.Near] = 1,
		[info.Near + (info.Far - info.Near) * 0.3] = 0.45,
		[info.Near + (info.Far - info.Near) * 0.65] = 0.12,
		[info.Far] = 0,
	})
	emitter.Parent = spot
	local wire = Instance.new("Wire")
	wire.SourceInstance = source.Player
	wire.TargetInstance = emitter
	wire.Parent = emitter
	spot.Parent = folder
	source.Spots[d] = spot
	sourceOf[d] = source
end

local function removeSound(d: Instance)
	local source = sourceOf[d]
	if source then
		sourceOf[d] = nil
		local spot = source.Spots[d]
		source.Spots[d] = nil
		spot:Destroy()
	end
end

local wasNight: boolean? = nil
local changedAt = -math.huge
local function scanSounds(night: boolean)
	if wasNight ~= nil and wasNight ~= night then
		changedAt = os.clock()
	end
	wasNight = night
	local quiet = os.clock() - changedAt < A.PhaseQuiet
	-- (EffectsOff: the sound effects button, set by SoundController)
	local muted = player:GetAttribute("EffectsOff") == true
	for _, source in sources do
		local info, p = source.Info, source.Player
		local on = false
		if not muted and (info.When == nil or (info.When == "Night") == night and (source.On or not quiet)) then
			for _, spot in source.Spots do
				if (spot.Position - camPos).Magnitude < info.Far then
					on = true
					break
				end
			end
		end
		if on and not source.On and p.IsReady then
			source.On = true
			if not p.IsPlaying then
				p:Play()
			end
			TweenService:Create(p, TweenInfo.new(A.SoundFade), { Volume = info.Volume * Config.Sounds.Master }):Play()
		elseif not on and source.On then
			source.On = false
			local tw = TweenService:Create(p, TweenInfo.new(A.SoundFade), { Volume = 0 })
			tw.Completed:Once(function(state)
				if not source.On and state == Enum.PlaybackState.Completed then
					p:Stop()
				end
			end)
			tw:Play()
		end
	end
end

------------------------------------------------------------------------------------------------------------------------

local function watch(tag: string, add: (Instance, string) -> (), remove: (Instance) -> ())
	CollectionService:GetInstanceAddedSignal(tag):Connect(function(d)
		add(d, tag)
	end)
	CollectionService:GetInstanceRemovedSignal(tag):Connect(remove)
	for _, d in CollectionService:GetTagged(tag) do
		add(d, tag)
	end
end

local nextScan = 0
local frameTime = 1 / 60 -- averaged

local function scan()
	lookAround()
	local night = isNight()
	scanMovers()
	scanFalls()
	scanAreas(night)
	scanSounds(night)
end

local function step(dt: number)
	local now = os.clock()
	if now >= nextScan then
		nextScan = now + A.ScanEvery
		scan()
	end
	frameTime += (dt - frameTime) * 0.05
	windPhase += dt * SW.Speed
	gustPhase += dt * SW.GustSpeed
	moveCount = 0

	local nearCount, farCount = #near, #far
	if nearCount + farCount > 0 then
		for i, root in pushers do
			local p = root.Position
			pushX[i], pushY[i], pushZ[i] = p.X, p.Y - RE.Feet, p.Z
		end
		local budget = if frameTime > A.SlowFrame then A.SlowParts else A.MaxParts
		local forFar = math.min(math.ceil(farCount / A.FarEvery), budget // 4)
		nearAt = takeTurns(near, nearAt, budget - forFar, now)
		farAt = takeTurns(far, farAt, forFar, now)
	end
	flyAreas(math.min(dt, MAX_STEP))

	-- (last frame's leftovers must go: both arrays have to be equally long)
	for i = moveCount + 1, lastCount do
		moveParts[i] = nil :: any
		moveFrames[i] = nil :: any
	end
	lastCount = moveCount
	if moveCount > 0 then
		-- a part that is just being removed must not stop the others: look again next frame
		local ok = pcall(workspace.BulkMoveTo, workspace, moveParts, moveFrames, Enum.BulkMoveMode.FireCFrameChanged)
		if not ok then
			checkParts = true
			nextScan = 0
		end
	end
end

-- for playtests: ClientDebug:Invoke("AmbienceController", "Stats")
function AmbienceController.Stats(): string
	local movers, areaCount, fallCount, playing = 0, 0, 0, 0
	for _ in moverOf do
		movers += 1
	end
	for _ in areas do
		areaCount += 1
	end
	for _ in falls do
		fallCount += 1
	end
	for _, s in sources do
		playing += if s.On then 1 else 0
	end
	return `movers {movers} (near {#near}, far {#far}), moved this frame {lastCount}, areas {areaCount}, falls {fallCount}, sounds playing {playing}, frame {math.round(frameTime * 1000)} ms`
end

function AmbienceController.Start(_all: any)
	folder = Instance.new("Folder")
	folder.Name = "Ambience"
	folder.Parent = workspace
	watch("Sway", addMover, removeMover)
	watch("Spin", addMover, removeMover)
	watch("Bob", addMover, removeMover)
	watch("WaterFall", addFall, removeFall)
	watch("Butterflies", addArea, removeArea)
	watch("Birds", addArea, removeArea)
	watch("AmbientSound", addSound, removeSound)
	RunService.PreRender:Connect(step)
end

return AmbienceController
