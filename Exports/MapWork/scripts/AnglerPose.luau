--!strict
-- Both hands on the fishing rod (2026-12-23, owner request: "when casting the fishing rod, both hands should be on it").
-- FishingController says where the rod is, seen from the chest (CastMotion); this module works out the arms so that the right
-- hand holds the reel seat and the left hand the butt (or the reel's handle), whatever the avatar's size. During a cast it also
-- plants the feet: the hips rock back, then a step forward. Everything is a pose on this client, written after the Animator
-- (PreSimulation) into the joints' Transform, blended over the animation by a weight.
local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config")) :: any
local H = Config.Fishing.Hold

local AnglerPose = {}

type Joint = { J: any, A0: CFrame, A1: CFrame, Base: CFrame, Last: CFrame? }
type Arm = { Shoulder: Joint, Elbow: Joint, Wrist: Joint, Upper: Vector3, Lower: Vector3, Reach: number, Grip: CFrame }
type Leg = { Hip: Joint, Knee: Joint, Ankle: Joint, Upper: Vector3, Lower: Vector3, Foot: CFrame }
export type Rig = {
	Model: Model, Right: Arm, Left: Arm, Legs: { Left: Leg, Right: Leg }, Root: Joint, Waist: Joint, Neck: Joint,
	All: { Joint }, StepWas: number, Lift: number, Error: number,
}

local X, Y = Vector3.xAxis, Vector3.yAxis

local function joint(model: Model, name: string): Joint?
	for _, d in model:GetDescendants() do
		if d.Name == name then
			if d:IsA("AnimationConstraint") and d.Attachment0 and d.Attachment1 then
				return { J = d, A0 = d.Attachment0.CFrame, A1 = d.Attachment1.CFrame, Base = d.Transform, Last = nil }
			elseif d:IsA("Motor6D") then
				return { J = d, A0 = d.C0, A1 = d.C1, Base = d.Transform, Last = nil }
			end
		end
	end
	return nil
end

-- the avatar's measurements, or nil when it isn't an R15 one (then only the rod itself moves)
function AnglerPose.Read(model: Model): Rig?
	local j: { [string]: Joint } = {}
	for _, n in { "RightShoulder", "RightElbow", "RightWrist", "LeftShoulder", "LeftElbow", "LeftWrist", "Root", "Waist", "Neck", "LeftHip", "LeftKnee", "LeftAnkle", "RightHip", "RightKnee", "RightAnkle" } do
		local q = joint(model, n)
		if not q then
			return nil
		end
		j[n] = q
	end
	local function arm(side: string): Arm?
		local s, e, w = j[side .. "Shoulder"], j[side .. "Elbow"], j[side .. "Wrist"]
		local grip = model:FindFirstChild(side .. "GripAttachment", true)
		if not grip or not grip:IsA("Attachment") then
			return nil
		end
		local upper = e.A0.Position - s.A1.Position
		-- (with a straight wrist: from the elbow to the palm)
		local lower = (w.A0 * w.A1:Inverse() * grip.CFrame).Position - e.A1.Position
		return { Shoulder = s, Elbow = e, Wrist = w, Upper = upper, Lower = lower, Reach = upper.Magnitude + lower.Magnitude, Grip = grip.CFrame }
	end
	local function leg(side: string): Leg
		local h, k, a = j[side .. "Hip"], j[side .. "Knee"], j[side .. "Ankle"]
		-- the foot of someone standing still, seen from the HumanoidRootPart
		local foot = j.Root.A0 * j.Root.A1:Inverse() * h.A0 * h.A1:Inverse() * k.A0 * k.A1:Inverse() * a.A0 * a.A1:Inverse()
		return { Hip = h, Knee = k, Ankle = a, Upper = k.A0.Position - h.A1.Position, Lower = a.A0.Position - k.A1.Position, Foot = foot }
	end
	local right, left = arm("Right"), arm("Left")
	if not right or not left then
		return nil
	end
	local all = {}
	for _, q in j do
		table.insert(all, q)
	end
	return { Model = model, Right = right, Left = left, Legs = { Left = leg("Left"), Right = leg("Right") }, Root = j.Root, Waist = j.Waist, Neck = j.Neck, All = all, StepWas = 0, Lift = 0, Error = 0 }
end

-- the animator's pose of this frame, kept apart from ours
local function base(q: Joint): CFrame
	local cur = q.J.Transform
	if q.Last == nil or cur ~= q.Last then
		q.Base = cur
	end
	return q.Base
end
local function set(q: Joint, cf: CFrame)
	q.J.Transform = cf
	q.Last = q.J.Transform
end
local function toward(q: Joint, goal: CFrame, w: number)
	set(q, base(q):Lerp(goal, w))
end
local function add(q: Joint, offset: CFrame)
	set(q, base(q) * offset)
end

function AnglerPose.Reset(rig: Rig)
	for _, q in rig.All do
		if q.Last and q.J.Transform == q.Last then
			q.J.Transform = q.Base
		end
		q.Last = nil
	end
	rig.StepWas, rig.Lift = 0, 0
end

local function frame(down: Vector3, hinge: Vector3): CFrame
	local up = -down.Unit
	local x = (hinge - up * hinge:Dot(up)).Unit
	return CFrame.fromMatrix(Vector3.zero, x, up, x:Cross(up))
end

-- two bones from `from` to `to`: the turns of the upper and the lower one. `pole`: where the elbow (or knee) points; `side`: +1
-- when it folds forward like an elbow, -1 for a knee
local function solve(from: Vector3, to: Vector3, upper: Vector3, lower: Vector3, pole: Vector3, side: number): (CFrame, CFrame, Vector3)
	local a, b = upper.Magnitude, lower.Magnitude
	local d = to - from
	local dist = math.clamp(d.Magnitude, math.abs(a - b) * 1.05 + 0.02, (a + b) * 0.998)
	local dir = if d.Magnitude > 0.01 then d.Unit else -Y
	local p = pole - dir * pole:Dot(dir)
	p = if p.Magnitude > 0.01 then p.Unit else X
	local along = (a * a - b * b + dist * dist) / (2 * dist)
	local out = math.sqrt(math.max(0, a * a - along * along))
	local mid = from + dir * along + p * out
	local hinge = p:Cross(dir) * side
	local r1 = frame(mid - from, hinge) * frame(upper, X):Inverse()
	local r2 = frame(from + dir * dist - mid, hinge) * frame(lower, X):Inverse()
	return r1, r2, mid
end

local function placeArm(arm: Arm, palm: Vector3, hand: CFrame?, w: number)
	local s, e, wr = arm.Shoulder, arm.Elbow, arm.Wrist
	local from = s.A0.Position
	local right = from.X > 0
	local pole = if right then H.RightElbow else H.LeftElbow
	local target, lower = palm, arm.Lower
	if hand then
		target, lower = (hand * wr.A1).Position, wr.A0.Position - e.A1.Position
	end
	local r1, r2, mid = solve(from, target, arm.Upper, lower, pole, 1)
	local upperCF = CFrame.new(from) * r1 * CFrame.new(-s.A1.Position)
	local lowerCF = CFrame.new(mid) * r2 * CFrame.new(-e.A1.Position)
	toward(s, s.A0:Inverse() * upperCF * s.A1, w)
	toward(e, e.A0:Inverse() * upperCF:Inverse() * lowerCF * e.A1, w)
	toward(wr, if hand then wr.A0:Inverse() * lowerCF:Inverse() * hand * wr.A1 else CFrame.identity, w)
end

-- c: the numbers of CastMotion.Values. grip: the Tool's Grip. handle: the Handle in rod space. w: how much of the pose shows,
-- crank: 0 = left hand on the butt, 1 = turning the reel (phase), legs: how much the feet are ours
function AnglerPose.Apply(rig: Rig, c: { [string]: number }, grip: CFrame, handle: CFrame, w: number, crank: number, phase: number, legs: number, dt: number)
	local L, R = rig.Left, rig.Right
	local sl, sr = L.Shoulder.A0.Position, R.Shoulder.A0.Position
	local mid, half = (sl + sr) / 2, (sr.X - sl.X) / 2
	local reach = (L.Reach + R.Reach) / 2
	local turn = CFrame.Angles(0, -c.Yaw, 0) * CFrame.Angles(c.Pitch, 0, 0)
	local hold = (handle * grip).Position.Z -- where the right palm is along the rod
	local at = mid + Vector3.new(c.GripX * half, c.GripY * reach, c.GripZ * reach)
	local butt = Vector3.new(0, 0, H.Butt)
	local reel = H.Reel + Vector3.new(0, math.sin(phase), math.cos(phase)) * H.CrankRadius
	local leftAt = butt:Lerp(reel, crank)
	local rod = CFrame.new(at) * turn * CFrame.new(0, 0, -hold)
	-- never out of reach of either hand, never through the belly
	for _ = 1, 5 do
		local b = rod * butt
		if b.Z > H.Belly and b.Y > -1.2 and b.Y < 0.9 and math.abs(b.X) < half + 0.5 then
			rod += Vector3.new(0, 0, H.Belly - b.Z)
		end
		local l = (rod * leftAt) - sl
		if l.Magnitude > L.Reach * 0.985 then
			rod -= l.Unit * (l.Magnitude - L.Reach * 0.985)
		end
		local r = (rod * Vector3.new(0, 0, hold)) - sr
		if r.Magnitude > R.Reach * 0.95 then
			rod -= r.Unit * (r.Magnitude - R.Reach * 0.95)
		end
	end
	local hand = rod * handle * grip * R.Grip:Inverse()
	placeArm(R, (rod * CFrame.new(0, 0, hold)).Position, hand, w)
	placeArm(L, rod * leftAt, nil, w)
	rig.Error = math.max(0, ((rod * leftAt) - sl).Magnitude - L.Reach)

	add(rig.Waist, CFrame.Angles(c.Lean * w, c.Twist * w, 0))
	add(rig.Neck, CFrame.Angles(-c.Lean * w * H.HeadLevel, 0, 0) * CFrame.Angles(0, -(c.Twist + c.Hips) * w * H.HeadLevel, 0))

	-- hips and feet
	local lw = w * legs
	local rootOffset = CFrame.new(0, -c.Sink * lw, -c.Shift * lw) * CFrame.Angles(0, c.Hips * lw, 0)
	add(rig.Root, rootOffset)
	local speed = math.abs(c.Step - rig.StepWas) / math.max(dt, 1 / 240)
	rig.StepWas = c.Step
	rig.Lift += (math.min(speed * H.StepLift, H.StepLiftMax) - rig.Lift) * (1 - math.exp(-dt * 25))
	if lw < 0.01 then
		for _, leg in { rig.Legs.Left, rig.Legs.Right } do
			for _, q in { leg.Hip, leg.Knee, leg.Ankle } do
				set(q, base(q))
			end
		end
		return
	end
	local torso = rig.Root.A0 * rig.Root.Base * rootOffset * rig.Root.A1:Inverse()
	local function plant(leg: Leg, forward: number, lift: number, heel: number)
		local foot = CFrame.new(0, lift, -forward) * leg.Foot * CFrame.Angles(-heel, 0, 0)
		local inTorso = torso:Inverse() * foot
		local r1, r2, knee = solve(leg.Hip.A0.Position, (inTorso * leg.Ankle.A1).Position, leg.Upper, leg.Lower, Vector3.new(0, 0, -1), -1)
		local up = CFrame.new(leg.Hip.A0.Position) * r1 * CFrame.new(-leg.Hip.A1.Position)
		local low = CFrame.new(knee) * r2 * CFrame.new(-leg.Knee.A1.Position)
		toward(leg.Hip, leg.Hip.A0:Inverse() * up * leg.Hip.A1, lw)
		toward(leg.Knee, leg.Knee.A0:Inverse() * up:Inverse() * low * leg.Knee.A1, lw)
		toward(leg.Ankle, leg.Ankle.A0:Inverse() * low:Inverse() * inTorso * leg.Ankle.A1, lw)
	end
	plant(rig.Legs.Left, c.Step, rig.Lift, 0)
	plant(rig.Legs.Right, 0, c.Heel * H.HeelLift, c.Heel * H.HeelTurn)
end

return AnglerPose
