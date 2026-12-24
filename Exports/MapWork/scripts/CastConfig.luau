	-- both hands on the rod (Controllers.AnglerPose, 2026-12-23), in studs along the rod seen from its middle (+ Z = toward the butt)
	Hold = {
		RightHand = -0.55, -- the reel seat (FishingService puts the tool's Grip there)
		Butt = 0.75, -- the left hand
		Reel = Vector3.new(-0.42, -0.62, -1), CrankRadius = 0.3, -- the reel's handle, which the left hand turns
		Belly = -0.5, -- the butt never goes behind this (through the body)
		RightElbow = Vector3.new(0.8, -0.8, 0.1), LeftElbow = Vector3.new(-0.8, -0.8, 0.1), -- where the elbows point
		HeadLevel = 0.75, -- the head stays on the target by this share
		ArmPitch = 0.75, ArmLift = 0.12, Breath = 0.008, -- the catch show swings the rod; breathing
		OthersWithin = 140, -- studs in which other players are posed too
		StepLift = 0.07, StepLiftMax = 0.3, HeelLift = 0.22, HeelTurn = 0.6, -- the feet in the step
		BlendIn = 14, BlendOut = 7,
	},
	-- how a cast moves (Controllers.CastMotion explains the numbers; 2026-12-23): Wait -> Dip -> Back -> Load -> Whip -> Follow -> Wait
	CastAnim = {
		DipTime = 0.2, BackTime = 0.44, LoadTime = 0.2, WhipTime = 0.21, FollowTime = 0.2, HoldTime = 0.3, SettleTime = 0.75, CancelTime = 0.25,
		WhipPower = 1.7, -- how late in the whip the speed comes
		ReleaseAt = 0.88, -- the line is let go at this share of the rod's whip (about eleven o'clock)
		-- the body leads, then the arms, then the rod
		Delay = { Step = 0, Shift = 0, Heel = 0.03, Hips = 0, Sink = 0, Lean = 0.03, Twist = 0.03, GripX = 0.05, GripY = 0.06, GripZ = 0.05, Yaw = 0.06, Pitch = 0.08 },
		Wait = { GripX = 0.8, GripY = -0.39, GripZ = -0.68, Pitch = 35, Yaw = 32, Twist = 18, Hips = 4, Lean = -2 },
		Dip = { GripX = 0.75, GripY = -0.48, GripZ = -0.8, Pitch = 4, Yaw = 18, Twist = 10, Hips = 2, Lean = -9, Shift = 0.12, Sink = 0.1 },
		Back = { GripX = 1.2, GripY = 0.3, GripZ = -0.06, Pitch = 130, Yaw = -19, Twist = -26, Hips = -14, Lean = 9, Shift = -0.3, Sink = 0.12 },
		Load = { GripX = 1.3, GripY = 0.33, GripZ = 0.04, Pitch = 152, Yaw = -17, Twist = -32, Hips = -18, Lean = 14, Shift = -0.36, Sink = 0.17, Step = 0.25 },
		Whip = { GripX = 0.65, GripY = 0.1, GripZ = -0.78, Pitch = 48, Yaw = 2, Twist = 10, Hips = 8, Lean = -15, Shift = 0.42, Sink = 0.24, Step = 0.95, Heel = 0.8 },
		Follow = { GripX = 0.5, GripY = -0.22, GripZ = -0.88, Pitch = 32, Yaw = 8, Twist = 16, Hips = 10, Lean = -22, Shift = 0.5, Sink = 0.27, Step = 0.95, Heel = 1 },
		Reel = { GripX = 0.7, GripY = -0.3, GripZ = -0.6, Pitch = 42, Yaw = 14, Twist = 8, Hips = 2, Lean = 3 },
		Fight = { GripX = 0.7, GripY = -0.16, GripZ = -0.58, Pitch = 60, Yaw = 12, Twist = 8, Hips = 2, Lean = 9 },
		-- the rod: how much it lags behind a swinging hand, its spring and wobble, and its limits (radians)
		FlexLag = 0.06, FlexSpring = 22, FlexDamping = 0.15, FlexMax = 1.35, FlexMaxSpeed = 24,
		FightBend = -0.8, FightShake = 0.14, BiteBend = -0.3, BiteShake = 0.16, ReelBend = -0.18,
		-- the swoosh the tip draws in the air, and the camera: it leans in while the rod loads and kicks back at the throw (degrees)
		SwooshWidth = 1.5, SwooshLife = 0.2, SwooshAlpha = 0.45, ZoomIn = 5, ZoomKick = 6, ZoomBack = 0.7,
