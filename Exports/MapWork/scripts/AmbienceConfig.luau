-- Paste into ReplicatedStorage.Shared.Config, below Config.DecorLod.

-- The living map (AmbienceController, 2026-12-22): plants sway, waterfalls run, butterflies by day and fireflies by night.
-- Only looks, only on this client, and only near the camera. The map says what moves with tags and attributes.
Config.Ambience = {
	-- how much work it may do
	MaxParts = 250, -- parts moved in one frame at most
	SlowFrame = 1 / 28, -- frames longer than this (seconds, averaged) mean a slow device...
	SlowParts = 90, -- ...which moves only this many
	ScanEvery = 0.2, -- seconds between looks at what is near and in view
	Cell = 40, -- moving things are kept in squares this wide (studs)
	FarEvery = 4, -- things past Sway.Near move only every so many frames
	ViewSlack = 1.25, -- the view is taken this much wider than it is, so turning round shows no frozen plants

	Sway = {
		Amount = 1.5, -- degrees, when a part has no SwayAmount
		Near = 70, -- moved every frame up to here (studs from the camera)
		Far = 140, -- not moved past here
		Wind = Vector3.new(0.8, 0, 0.6), -- where the wind blows to
		Speed = 1.3, -- radians a second
		SmallRate = 1.7, -- small plants (SwayReact) sway this much faster than trees
		Wave = 0.07, -- how far behind the next plant is, radians per stud (gusts travel over the meadow)
		Bias = 0.35, -- plants lean this much with the wind all the time (share of the amount)
		Across = 0.35, -- sideways sway (share of the amount)
		GustSpeed = 0.45, -- radians a second
		GustMin = 0.35, -- the calmest moment between gusts (share of the amount)
		Ease = 8, -- how quickly a plant follows (per second)
	},
	-- small plants bend away from anyone walking by, then spring back
	React = {
		Far = 60, -- studs from the camera
		Radius = 4, -- studs from the plant
		Angle = 26, -- degrees at most
		Height = 5, -- studs between the feet and the foot of the plant
		Feet = 3, -- the feet are this far under the HumanoidRootPart
		Stiffness = 90,
		Damping = 8, -- lower wobbles longer
		MaxPlayers = 6,
	},
	Spin = { Far = 260, Speed = 0.6 }, -- Speed: radians a second, when a part has no SpinSpeed
	Bob = { Height = 0.12, Speed = 1.1, Tilt = 1.5 }, -- studs, radians a second, degrees

	WaterFall = {
		Far = 420, -- the water is drawn up to here
		MistFar = 130,
		Color = Color3.fromRGB(196, 232, 255),
		FootColor = Color3.fromRGB(240, 250, 255), -- it foams toward the foot
		Transparency = 0.35,
		StreakTexture = "rbxassetid://242109931", -- soft round glow (the one in CatFxKit), drawn out into streaks
		StreakColor = Color3.fromRGB(255, 255, 255),
		StreakTransparency = 0.45,
		StreakLength = 13, -- studs
		StreakSpeed = 0.9, -- texture speed
		Streaks = 1, -- strips of streaks side by side
		StreakWidth = 0.8, -- share of the fall's width they cover together
		StreakForward = 0.15, -- studs in front of the water, so the two never flicker
		WidthAxis = "Y", -- which way of the attachments a beam is wide; "Z" if the falls are seen edge-on
		MistTexture = "rbxassetid://242109931",
		MistRate = 3, -- puffs a second for a fall 10 studs wide
		MistMaxRate = 6,
		MistSize = 3.5,
		-- falls that pour in a curve (parts with the attribute Out, Toucan Tropics 2026-12-23): opaque water with running streaks,
		-- splashes at the foot and rings on the pool. Pictures: Exports/MapWork/falls_art.py
		Flow = {
			Top = Color3.fromRGB(96, 196, 236),
			Foot = Color3.fromRGB(206, 242, 255),
			Transparency = 0.12,
			Texture = "rbxassetid://114008666522433",
			-- the layers of streaks: studs in front of the water, length of the picture in studs, studs a second, transparency
			Layers = { { 0.08, 11, 9, 0.35 }, { 0.16, 7, 12, 0.05 } },
			Ring = "rbxassetid://85203996041396",
			RingRate = 0.45, -- for each stud of width, a second
			DropRate = 5, -- for each stud of width, a second
		},
	},

	Butterflies = {
		Far = 110,
		Count = { 3, 5 },
		Colors = {
			Color3.fromRGB(255, 176, 205), Color3.fromRGB(255, 214, 120), Color3.fromRGB(170, 205, 255),
			Color3.fromRGB(205, 180, 255), Color3.fromRGB(255, 250, 240),
		},
		Wing = Vector3.new(0.05, 0.55, 0.6), -- thick, wide, long
		Speed = 2.6, -- studs a second
		Flap = 15, -- radians a second
		FleeRadius = 8, -- studs from the player
		Flee = 5, -- studs they dodge at most
		FleeEase = 2.5, -- per second
	},
	Fireflies = {
		Far = 120,
		Texture = "rbxassetid://242109931",
		Color = Color3.fromRGB(255, 236, 150),
		Size = 0.35,
		PerArea = 0.12, -- a second for every 100 square studs
		MaxRate = 3, -- a second in one area
		Life = { 4, 7 },
		Speed = { 0.3, 0.9 },
	},
	Birds = {
		Far = 600,
		Count = { 3, 5 },
		Colors = { Color3.fromRGB(250, 246, 240), Color3.fromRGB(226, 220, 238) },
		Wing = Vector3.new(0.12, 2.2, 1.1),
		Body = Vector3.new(0.7, 0.6, 2.2),
		Speed = 9, -- studs a second
		Flap = 7, -- radians a second
		FlapEvery = 0.5, -- radians a second: they flap a little, then glide
		Bank = 14, -- degrees they lean into the circle
		Spread = 6, -- studs between them
	},
	FadeTime = 1.5, -- seconds butterflies and birds take to appear or go

	-- Sounds that come from a place (tag AmbientSound, attribute SoundName). An empty Asset is silent.
	-- Volume is multiplied by Config.Sounds.Master. Check a new one with an AudioAnalyzer: it should stay below the music
	-- (peaks under about 0.05 when you stand next to it).
	SoundFade = 1.5, -- seconds
	Sounds = {
		Fountain  = { Asset = "", Volume = 0.2, Near = 8,  Far = 55 },
		WaterFall = { Asset = "", Volume = 0.2, Near = 12, Far = 90 },
		Stream    = { Asset = "", Volume = 0.15, Near = 8,  Far = 50 },
		Shore     = { Asset = "", Volume = 0.15, Near = 15, Far = 100 },
		Breeze    = { Asset = "", Volume = 0.12, Near = 25, Far = 120 },
		SongBirds = { Asset = "", Volume = 0.12, Near = 15, Far = 90, When = "Day" },
	},
}
