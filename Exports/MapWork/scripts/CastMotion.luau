--!strict
-- How casting a fishing rod moves (2026-12-22; two hands since 2026-12-23, after casting guides: the strong hand at the reel
-- steers and pushes, the other one on the butt pulls, the weight rocks from the back foot to the front one, the line is let go at
-- about eleven o'clock and the rod ends pointing at the target).
-- FishingController runs the cast and asks this module for the numbers of each frame:
--   Values(...)       where the rod is (seen from the chest) and what the body does: Wait -> Dip -> Back -> Load -> Whip -> Follow
--                     -> Wait. All in Config.Fishing.CastAnim; AnglerPose puts both hands on the rod.
--   Rod(tool, dt)     the rod's bones: a springy blank that lags behind the hands and wobbles after they stop.
--   Hang(...)         the bobber dangling from the tip on a short line before it is thrown.
--   Line(...)         the line as a curve: lofted while it flies out, slack when it lands, then nearly straight.
local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config")) :: any
local F = Config.Fishing
local A = F.CastAnim

local CastMotion = {}

export type Cast = { Start: number, Throw: number?, Cancel: number?, Freeze: string? }
-- Grip*: the right hand, from the middle between the shoulders (X in half shoulder widths, Y and Z in arm lengths, - Z = forward)
-- Pitch: 0 = the rod points ahead, 90 up, 150 back over the shoulder. Yaw: + the tip to the right (behind you: to the left)
-- Twist, Hips: + turns left. Lean: + leans back. Shift, Step, Sink: studs the hips and the left foot go forward, and down
local CHANNELS = { "GripX", "GripY", "GripZ", "Pitch", "Yaw", "Twist", "Hips", "Lean", "Shift", "Sink", "Step", "Heel" }
local ANGLES = { Pitch = true, Yaw = true, Twist = true, Hips = true, Lean = true }
local values: { [string]: number } = {}

local function clamp01(x: number): number
	return math.clamp(x, 0, 1)
end
local function smooth(x: number): number
	x = clamp01(x)
	return x * x * (3 - 2 * x)
end
local function out(x: number): number
	return 1 - (1 - clamp01(x)) ^ 2.2
end

local function at(stage: string, ch: string): number
	return A[stage][ch] or 0
end
local function mix(from: number, to: number, x: number): number
	return from + (to - from) * x
end

-- one channel: before the throw (seconds since the start) or after it (seconds since the throw, minus the channel's delay)
local function channel(ch: string, cast: Cast, now: number, rest: number): number
	if cast.Freeze then
		return at(cast.Freeze, ch)
	end
	local throw = cast.Throw
	local u = if throw then now - throw - (A.Delay[ch] or 0) else -1
	if not throw or u < 0 then
		local t = now - cast.Start
		if t < A.DipTime then
			return mix(rest, at("Dip", ch), smooth(t / A.DipTime))
		end
		t -= A.DipTime
		if t < A.BackTime then
			return mix(at("Dip", ch), at("Back", ch), smooth(t / A.BackTime))
		end
		return mix(at("Back", ch), at("Load", ch), out((t - A.BackTime) / A.LoadTime))
	end
	if u < A.WhipTime then
		-- slow to start, fastest just before the end
		return mix(at("Load", ch), at("Whip", ch), (u / A.WhipTime) ^ A.WhipPower)
	end
	u -= A.WhipTime
	if u < A.FollowTime then
		return mix(at("Whip", ch), at("Follow", ch), out(u / A.FollowTime))
	end
	-- the rod stays on the target for a moment while the line flies out
	return mix(at("Follow", ch), rest, smooth((u - A.FollowTime - A.HoldTime) / A.SettleTime))
end

-- every channel (angles in radians). reel, fight: how much of the pose for winding in and for a fish on the line
function CastMotion.Values(cast: Cast?, reel: number, fight: number): { [string]: number }
	local now = os.clock()
	local fade = 1
	if cast and cast.Cancel then
		fade = 1 - smooth((now - cast.Cancel) / A.CancelTime)
	end
	for _, ch in CHANNELS do
		local rest = mix(mix(at("Wait", ch), at("Reel", ch), reel), at("Fight", ch), fight)
		local v = if cast then mix(rest, channel(ch, cast, now, rest), fade) else rest
		values[ch] = if ANGLES[ch] then math.rad(v) else v
	end
	return values
end

-- the cast is over and the arms are back at rest
function CastMotion.Done(cast: Cast): boolean
	local now = os.clock()
	if cast.Cancel then
		return now - cast.Cancel > A.CancelTime
	end
	return cast.Throw ~= nil and now - (cast.Throw :: number) > A.WhipTime + A.FollowTime + A.HoldTime + A.SettleTime + 0.15
end

-- seconds from the start of the cast to the throw
function CastMotion.WindUp(): number
	return A.DipTime + A.BackTime + A.LoadTime
end

-- seconds after the throw starts at which the line is let go
function CastMotion.ReleaseTime(): number
	return A.WhipTime * A.ReleaseAt + (A.Delay.Pitch or 0)
end

-- ---------------------------------------------------------------- the rod
-- Bones Flex1..Flex4 (Exports/MapWork/rodrig.py) turn about the rod's side axis; + bends the tip up and back.
local FLEX: { { Name: string, Share: number } } = {
	{ Name = "Flex1", Share = 0.15 },
	{ Name = "Flex2", Share = 0.225 },
	{ Name = "Flex3", Share = 0.2875 },
	{ Name = "Flex4", Share = 0.3375 },
}
local HINGE, STEP, TIP = 1.9, 1.2, 6.7
local ALONG = CFrame.Angles(0, math.pi / 2, 0) -- the handle is a cylinder turned along the rod (FishingService.buildRod)
local rodOf: Instance? = nil
local bones: { { Bone: Bone, Share: number } } = {}
local flex, speed = 0, 0
local lastLook: Vector3? = nil
local omega = 0

local function findBones(tool: Instance)
	rodOf, bones, flex, speed, lastLook, omega = tool, {}, 0, 0, nil, 0
	for _, d in tool:GetDescendants() do
		if d:IsA("Bone") then
			for _, f in FLEX do
				if d.Name == f.Name then
					table.insert(bones, { Bone = d, Share = f.Share })
				end
			end
		end
	end
end

-- load: a steady bend (radians, - = pulled down by the line), e.g. while a fish is on it
function CastMotion.Rod(tool: Instance, dt: number, load: number)
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return
	end
	if rodOf ~= tool or #bones == 0 then
		findBones(tool)
	end
	dt = math.clamp(dt, 1 / 240, 1 / 20)
	-- how fast the rod is swinging in its own bending plane
	local rod = handle.CFrame * ALONG:Inverse()
	local look = rod.LookVector
	if lastLook then
		local turned = math.asin(math.clamp((look - lastLook):Dot(rod.UpVector), -1, 1)) / dt
		omega += (math.clamp(turned, -A.FlexMaxSpeed, A.FlexMaxSpeed) - omega) * (1 - math.exp(-dt * 40))
	end
	lastLook = look
	-- a damped spring toward "lagging behind the hand", in small steps so it stays stable
	local want = math.clamp(load - omega * A.FlexLag, -A.FlexMax, A.FlexMax)
	local steps = math.ceil(dt / 0.008)
	local h = dt / steps
	for _ = 1, steps do
		speed += ((want - flex) * A.FlexSpring ^ 2 - speed * 2 * A.FlexDamping * A.FlexSpring) * h
		flex += speed * h
	end
	flex = math.clamp(flex, -A.FlexMax, A.FlexMax)
	for _, b in bones do
		b.Bone.Transform = CFrame.Angles(flex * b.Share, 0, 0)
	end
	-- the line's end follows the bent tip
	local tip = handle:FindFirstChild("Tip")
	if tip and tip:IsA("Attachment") then
		local cf = CFrame.new(0, 0, -HINGE)
		for _, f in FLEX do
			cf = cf * CFrame.Angles(flex * f.Share, 0, 0) * CFrame.new(0, 0, -STEP)
		end
		tip.CFrame = ALONG:Inverse() * cf * CFrame.new(0, 0, HINGE + STEP * #FLEX - TIP)
		-- (the swoosh of the throw is drawn between the tip and a point a little down the rod)
		local under = handle:FindFirstChild("SwooshEnd")
		if under and under:IsA("Attachment") then
			under.CFrame = tip.CFrame * ALONG * CFrame.new(0, 0, A.SwooshWidth)
		end
	end
end

-- ---------------------------------------------------------------- the bobber on its short line, before the throw
function CastMotion.Hang(tip: Vector3): (Vector3, number) -> Vector3
	local len = A.HangLength
	local pos, vel = tip - Vector3.new(0, len, 0), Vector3.zero
	return function(top: Vector3, dt: number): Vector3
		dt = math.clamp(dt, 1 / 240, 1 / 20)
		vel = vel * math.exp(-dt * 2.2) - Vector3.new(0, A.HangGravity * dt, 0)
		local want = pos + vel * dt
		local off = want - top
		if off.Magnitude > len then
			want = top + off.Unit * len
		end
		vel = (want - pos) / dt
		if vel.Magnitude > 90 then
			vel = vel.Unit * 90
		end
		pos = want
		return pos
	end
end

-- ---------------------------------------------------------------- the line
local ROT = CFrame.Angles(0, math.pi / 2, 0) -- a Beam curves along its attachments' X axis
local function aim(p: Vector3, d: Vector3): CFrame
	local up = if math.abs(d.Unit.Y) > 0.98 then Vector3.xAxis else Vector3.yAxis
	return CFrame.lookAlong(p, d, up) * ROT
end
-- sag: studs the middle hangs down (- = arched up)
function CastMotion.Line(beam: Beam, top: Attachment, bottom: Attachment, from: Vector3, to: Vector3, sag: number)
	local d = to - from
	if d.Magnitude < 0.05 then
		return
	end
	local down = Vector3.new(0, -sag * 4 / 3, 0)
	local c1, c2 = d / 3 + down, d / 3 - down
	top.WorldCFrame = aim(from, c1)
	bottom.WorldCFrame = aim(to, c2)
	beam.CurveSize0, beam.CurveSize1 = c1.Magnitude, c2.Magnitude
end

return CastMotion
