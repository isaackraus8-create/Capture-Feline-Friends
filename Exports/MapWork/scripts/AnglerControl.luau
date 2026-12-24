-- The angler's pose (two hands since 2026-12-23, owner: "both hands should be on it"). Local only, written over the animation
-- every frame while the rod is out by poseStep(): CastMotion says where the rod is, AnglerPose puts both hands on it and moves
-- the body. Numbers: Config.Fishing.Hold and .CastAnim. The cast and catch code only set the goals below.
local POSE = F.Pose
local ANIM = F.CastAnim
local HOLD = F.Hold
local lineSag, lineSagGoal, lineAt = 0, 0, 0 -- how far the line hangs down (CastMotion.Line)
local pose = {
	Cast = nil :: CastMotion.Cast?, CrankUntil = 0,
	Arm = 0, -- the catch show's swing on top (+ = the rod goes up and back)
	Lean = 0, -- ... and the body's (+ = back)
	Crank = 0, CrankPhase = 0, -- the left hand on the reel, turning it
	Reel = 0, Fight = 0, Weight = 0, Legs = 0, ArmNow = 0, LeanNow = 0,
	Fighting = false, -- a fish is on the line (catchShow)
	Applied = false,
}
local rig: AnglerPose.Rig? = nil
local rigTry = 0

local function setArm(angle: number)
	pose.Arm = angle
end

local function rigOf(character: Model): AnglerPose.Rig?
	if rig and rig.Model == character then
		return rig
	end
	rig = nil
	if os.clock() > rigTry then
		rigTry = os.clock() + 0.5 -- (a character that is still loading: look again soon)
		rig = AnglerPose.Read(character)
	end
	return rig
end

local function resetPose()
	if rig and pose.Applied then
		AnglerPose.Reset(rig)
	end
	pose.Applied = false
	pose.Arm, pose.Lean, pose.Crank, pose.Weight, pose.Legs, pose.Cast = 0, 0, 0, 0, 0, nil
end

local HANDLE = CFrame.new(0, 0, 0.05) * CFrame.Angles(0, math.pi / 2, 0) -- the Handle in rod space (FishingService.buildRod)

-- every frame: ease toward the goals and pose the body
local function poseStep(dt: number)
	local tool = rodTool()
	local character = player.Character
	if not tool or not character or riding then
		if pose.Applied then
			resetPose()
		end
		return
	end
	local r = rigOf(character)
	local function ease(from: number, to: number, rate: number): number
		return from + (to - from) * (1 - math.exp(-dt * rate))
	end
	local winding = state == "Reeling" or pose.Fighting
	pose.Crank = ease(pose.Crank, if winding or os.clock() < pose.CrankUntil then 1 else 0, 12)
	pose.Reel = ease(pose.Reel, if winding or state == "Bite" or state == "Bar" then 1 else 0, 8)
	pose.Fight = ease(pose.Fight, if pose.Fighting or state == "Bar" or pose.Arm > 0.5 then 1 else 0, 9)
	pose.Weight = ease(pose.Weight, 1, HOLD.BlendIn)
	pose.ArmNow, pose.LeanNow = ease(pose.ArmNow, pose.Arm, 16), ease(pose.LeanNow, pose.Lean, 12)
	pose.CrankPhase = (pose.CrankPhase + dt * POSE.CrankSpeed) % (math.pi * 2)
	local root = character:FindFirstChild("HumanoidRootPart")
	local walking = root ~= nil and root:IsA("BasePart") and (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude > 2
	pose.Legs = ease(pose.Legs, if pose.Cast and not walking then 1 else 0, if pose.Cast then HOLD.BlendIn else HOLD.BlendOut)
	if r then
		local c = CastMotion.Values(pose.Cast, pose.Reel, pose.Fight)
		c.Pitch += pose.ArmNow * HOLD.ArmPitch
		c.GripY += pose.ArmNow * HOLD.ArmLift + math.sin(os.clock() * 1.7) * HOLD.Breath
		c.Lean += pose.LeanNow
		AnglerPose.Apply(r, c, tool.Grip, HANDLE, pose.Weight, pose.Crank, pose.CrankPhase, pose.Legs, dt)
		pose.Applied = true
	end
	if pose.Cast and CastMotion.Done(pose.Cast) then
		pose.Cast = nil
	end
	-- the rod bends: whipped by the cast, or pulled down by whatever is on the line
	local load = if pose.Fighting then ANIM.FightBend + math.sin(os.clock() * 13) * ANIM.FightShake
		elseif state == "Bite" or state == "Bar" then ANIM.BiteBend + math.sin(os.clock() * 17) * ANIM.BiteShake
		elseif state == "Reeling" then ANIM.ReelBend
		else 0
	CastMotion.Rod(tool, dt, load)
end

-- Everyone else's angler nearby: the same hold, and the cast when the server says they cast (player attribute CastAt)
type Other = { Rig: AnglerPose.Rig, Cast: CastMotion.Cast?, Seen: number, Weight: number }
local others: { [Player]: Other } = {}
local function poseOthers(dt: number)
	local me = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	for _, p in Players:GetPlayers() do
		local character = p.Character
		local tool = character and character:FindFirstChild("FishingRod")
		local o = others[p]
		local at = character and character:FindFirstChild("HumanoidRootPart")
		if p == player or not character or not tool or not tool:IsA("Tool") or not me or not at or ((at :: BasePart).Position - (me :: BasePart).Position).Magnitude > HOLD.OthersWithin then
			if o then
				AnglerPose.Reset(o.Rig)
				others[p] = nil
			end
			continue
		end
		local castAt = (p:GetAttribute("CastAt") or 0) :: number
		if not o or o.Rig.Model ~= character then
			local r = AnglerPose.Read(character)
			if not r then
				continue
			end
			o = { Rig = r, Cast = nil, Seen = castAt, Weight = 0 }
			others[p] = o
		end
		if o.Seen ~= castAt then
			o.Seen = castAt
			local now = os.clock()
			o.Cast = { Start = now, Throw = now + CastMotion.WindUp() }
		end
		if o.Cast and CastMotion.Done(o.Cast) then
			o.Cast = nil
		end
		o.Weight += (1 - o.Weight) * (1 - math.exp(-dt * HOLD.BlendIn))
		AnglerPose.Apply(o.Rig, CastMotion.Values(o.Cast, 0, 0), tool.Grip, HANDLE, o.Weight, 0, 0, if o.Cast then 1 else 0, dt)
	end
end

-- the throw's drama: a swoosh behind the rod's tip, and the camera leans in while the rod loads, then kicks back
local function castDrama(motion: CastMotion.Cast, tip: Attachment)
	local handle = tip.Parent
	if not handle then
		return
	end
	local under = handle:FindFirstChild("SwooshEnd") :: Attachment?
	if not under then
		under = Instance.new("Attachment")
		under.Name = "SwooshEnd"
		under.Parent = handle
	end
	local trail = Instance.new("Trail")
	trail.Attachment0, trail.Attachment1 = tip, under
	trail.Lifetime, trail.LightEmission, trail.FaceCamera, trail.MinLength = ANIM.SwooshLife, 0.6, false, 0.05
	trail.Color = ColorSequence.new(Color3.new(1, 1, 1), Color3.fromRGB(190, 230, 255))
	trail.Transparency = NumberSequence.new(1 - ANIM.SwooshAlpha, 1)
	trail.WidthScale = NumberSequence.new(1, 0.3)
	trail.Enabled = false
	trail.Parent = handle
	local camera = workspace.CurrentCamera
	local base = camera.FieldOfView
	local windUp = CastMotion.WindUp()
	while pose.Cast == motion and not motion.Cancel do
		local now = os.clock()
		local fov
		if motion.Throw then
			local t = now - motion.Throw
			trail.Enabled = t < ANIM.WhipTime + ANIM.FollowTime
			local up = math.clamp(t / ANIM.WhipTime, 0, 1)
			local back = math.clamp((t - ANIM.WhipTime) / ANIM.ZoomBack, 0, 1)
			fov = if t < ANIM.WhipTime then -ANIM.ZoomIn + (ANIM.ZoomIn + ANIM.ZoomKick) * up * up else ANIM.ZoomKick * (1 - back) ^ 3
			if back >= 1 then
				break
			end
		else
			local x = math.clamp((now - motion.Start) / windUp, 0, 1)
			fov = -ANIM.ZoomIn * x * x
		end
		camera.FieldOfView = base + fov
		RunService.RenderStepped:Wait()
	end
	camera.FieldOfView = base
	trail:Destroy()
end

-- Studio tests: change a number of the hold or of the cast live (stage "Back", "Load", ..., or nil for the top level), and hold
-- one stage to look at it
function FishingController.SetPose(key: string, value: any)
	(HOLD :: any)[key] = value
end
function FishingController.SetCast(stage: string?, key: string, value: any)
	local t = if stage then ANIM[stage] else ANIM
	t[key] = value
end
function FishingController.FreezeCast(stage: string?)
	pose.Cast = if stage then { Start = os.clock(), Freeze = stage } else nil
end
-- how far the left hand is from the rod (studs beyond its reach)
function FishingController.HoldError(): number
	return if rig then rig.Error else -1
end

