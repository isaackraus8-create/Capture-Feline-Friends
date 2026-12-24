Zones.Jungle = { Theme = "Jungle", Mix = { nil, "Cavern" }, Waves = 2, Seed = 46, Step = 40, Landmark = "JungleTemple",
	Groups = {
		function(put, x, z, s, r)
			put("JungleGiant", x + s * 4, z, nil, 1, 11)
			put("JunglePitcher", x - s * 13, z + 8, nil, 1, 2.6)
			put("JungleFern", x - s * 11, z - 9, nil, 1, 2.2)
			put("JungleBigLeaf", x + s * 14, z + 15, nil, 1, 2.6)
		end,
		function(put, x, z, s, r)
			put("JungleRuin", x + s * 2, z - 5, facing(s, 0.2), 1.1, 5)
			put("JungleIdol", x - s * 1, z + 8, facing(s), 1.05, 3.6)
			put("JungleHeliconia", x + s * 9, z + 6, nil, 1.1, 2.2)
			put("JungleTree", x + s * 14, z - 12, nil, 1.05, 4)
			put("JungleFern", x - s * 7, z, nil, 0.9, 2)
		end,
		function(put, x, z, s, r)
			put("JungleFig", x + s * 6, z, nil, 1, 10)
			put("JungleStump", x - s * 9, z + 13, nil, 0.8, 6.5)
			put("JungleFlowers", x - s * 9, z - 9, nil, 1, 1.6)
			put("JungleHeliconia", x + s * 3, z - 14, nil, 1, 2)
		end,
		function(put, x, z, s, r)
			put("JungleCave", x + s * 9, z, facing(s, 0.1), 1.1, 12)
			put("JungleFern", x - s * 4, z + 10, nil, 1.1, 2.2)
			put("JungleTree", x + s * 10, z + 17, nil, 1, 3.6)
			put("JunglePalm", x - s * 4, z - 12, nil, 1, 2)
		end,
		function(put, x, z, s, r)
			put("JungleGiantB", x + s * 5, z, nil, 1.05, 11)
			put("JungleBush", x - s * 9, z - 10, nil, 1.1, 3.2)
			put("JungleHollowLog", x - s * 8, z + 14, s * 0.5, 0.85, 7)
		end,
	},
	Singles = { { "JungleGiant", 3, 54, 76, 11, 0.85, 1 }, { "JungleGiantB", 3, 54, 76, 11, 0.85, 1 }, { "JungleTree", 14, 34, 80, 3.6, 0.85, 1.1 }, { "JungleHollowLog", 1, 36, 60, 8, 0.8, 0.9 }, { "JungleStump", 2, 36, 66, 7.5, 0.7, 0.85 },
		{ "JunglePalm", 6, 26, 78, 2 }, { "JunglePitcher", 7, 22, 78, 2.6, 0.8, 1.1 }, { "JungleBigLeaf", 16, 22, 82, 2.4, 0.7, 1.1 }, { "JungleFern", 32, 18, 82, 2, 0.7, 1.1 },
		{ "JungleBush", 9, 24, 82, 3, 0.7, 1.1 }, { "JungleHeliconia", 10, 20, 80, 2, 0.7, 1 }, { "JungleFlowers", 18, 15, 82, 1.5, 0.8, 1.1 } },
	Extra = function(put, folder, a, b, mid, off)
		pools(folder, off, "JunglePond", { { -52, a + 118, 1 }, { 54, mid + 68, 0.9 } }, 28)
		big(put, off, "JungleTreehouse", 56, a + 62, facing(1, 0.3), 1.15, 12)
		big(put, off, "JungleTreehouse", -58, b - 84, facing(-1, 0.3), 1.05, 12)
		big(put, off, "JungleTotem", -40, a + 172, facing(-1), 1.05, 7)
		big(put, off, "JungleTotem", 42, b - 130, facing(1), 1.15, 7)
		lamps(put, "JungleLamp", a, b, { a + 34, mid - 36, mid + 36, b - 80 })
		-- the roof of leaves, nearly closed: light falls through the gaps
		local n, rng = 0, Random.new(9)
		for i = 0, 10 do
			for _, x in (if i % 2 == 0 then { -58, 2, 60 } else { -34, 32 }) do
				local z = a + 14 + i * 45
				if not (math.abs(x) < 10 and math.abs(z - mid) < 34) then
					n += 1
					air(folder, if n % 2 == 0 then "JungleCanopyA" else "JungleCanopyB", x + rng:NextNumber(-5, 5), 63 + rng:NextNumber(-4, 7), math.min(z + rng:NextNumber(-5, 5), b - 14), rng:NextInteger(0, 3) * PI / 2 + rng:NextNumber(-0.3, 0.3), rng:NextNumber(0.95, 1.12))
				end
			end
		end
		for i = 1, 12 do shaft(folder, (if i % 2 == 0 then 1 else -1) * (14 + (i * 23) % 44), a + 16 + i * 36, 10 + i % 3 * 3, rgb(255, 246, 190)) end
		for i, p in { { -48, a + 70 }, { 46, a + 175 }, { -44, mid + 70 }, { 50, b - 60 } } do
			local q = K.part(folder, "Butterflies", V3(26, 5, 26), CFrame.new(p[1], 4, p[2]), nil, { Transparency = 1 }) CS:AddTag(q, "Butterflies")
		end
		for i = 0, 3 do flyers(folder, "Parrot", if i % 2 == 0 then 4 else 3, V3(76, 14, 96), V3(0, 22 + i % 2 * 6, a + 60 + i * 120)) end
		spill(folder, off, 2, a, b, b - 36, b - 3, 1, 31, 26, { { "CavernStalagB", 3.4, 0.9 }, { "CavernGrass", 1, 1.3 }, { "Cavern_BoulderB", 2, 1 }, { "CavernFlowers", 1.6, 1.3 }, { "CavernShroomB", 3.4, 0.7 }, { "Cavern_BoulderA", 3, 0.8 } })
		creepBack(folder, "CatCastle", a - 46, a - 3, 32, 26, { { "JungleFern", 2.2, 0.8 }, { "JungleBush", 3, 0.8 }, { "JungleBigLeaf", 2.4, 0.7 }, { "JungleFlowers", 1.5, 0.9 }, { "JungleHeliconia", 2, 0.8 }, { "JunglePalm", 2, 0.85 } })
	end,
}

Zones.Cavern = { Theme = "Cavern", Mix = { "Jungle", "Volcanic" }, Waves = 2, Seed = 47, Step = 40, Landmark = "CavernHeart",
	Groups = {
		function(put, x, z, s, r)
			put("CavernShroomA", x + s * 5, z, nil, 1.1, 6.4)
			put("CavernShroomB", x - s * 4, z + 9, nil, 0.95, 3.4)
			put("CavernFern", x - s * 3, z - 6, nil, 1.6, 1.5)
			put("CavernFlowers", x - s * 6, z + 1, nil, 1.3, 1.6)
			put("CavernStalagB", x + s * 12, z - 13, nil, 1.1, 3.4)
		end,
		function(put, x, z, s, r)
			put("CavernTimber", x + s * 8, z, facing(s, 0.1), 1.15, 7)
			put("CavernOre", x - s * 1, z + 13, facing(s), 1, 5)
			put("CavernBarrels", x - s * 3, z - 10, facing(s), 0.9, 4.4)
			put("CavernGrass", x - s * 6, z + 3, nil, 1.3, 1)
		end,
		function(put, x, z, s, r)
			put("CavernTunnel", x + s * 9, z, facing(s, 0.1), 1.1, 10)
			put("CavernWeb", x + s * 4, z + 17, facing(s, 0.2), 0.8, 6)
			put("CavernFlowers", x - s * 4, z - 9, nil, 1.3, 1.6)
			put("CavernSnail", x - s * 7, z + 7, facing(s, 1), 0.8, 2.8)
			put("CavernFern", x - s * 4, z + 4, nil, 1.5, 1.4)
		end,
		function(put, x, z, s, r)
			put("CavernPillar", x + s * 8, z, nil, 1, 8.5)
			put("CavernShelf", x - s * 1, z + 13, facing(s), 0.95, 5)
			put("CavernFossil", x - s * 2, z - 13, facing(s, 0.3), 0.9, 4.6)
			put("CavernGrass", x - s * 7, z, nil, 1.3, 1)
		end,
		function(put, x, z, s, r)
			put("CavernRoost", x + s * 6, z, facing(s, 0.1), 1.2, 8)
			put("CavernStalagA", x + s * 12, z + 16, nil, 1, 6)
			put("CavernShroomB", x - s * 4, z - 11, nil, 0.9, 3.2)
			put("Cavern_BoulderA", x - s * 5, z + 9, nil, 1, 3)
		end,
	},
	Singles = { { "CavernStalagA", 4, 46, 80, 6, 0.8, 1.1 }, { "CavernStalagB", 10, 24, 82, 3.4, 0.7, 1.1 }, { "CavernPillar", 2, 60, 78, 8.5, 0.9, 1 }, { "CavernShelf", 4, 34, 78, 5, 0.7, 1 }, { "CavernOre", 3, 32, 76, 5, 0.7, 1 },
		{ "CavernShroomB", 6, 26, 80, 3.2, 0.7, 1 }, { "CavernSnail", 3, 20, 60, 2.8, 0.6, 0.9 }, { "Cavern_BoulderA", 6, 24, 80, 3, 0.7, 1.1 }, { "Cavern_BoulderB", 10, 18, 82, 2, 0.6, 1.1 },
		{ "CavernFlowers", 16, 16, 80, 1.5, 1, 1.5 }, { "CavernFern", 14, 18, 82, 1.4, 1.2, 1.8 }, { "CavernGrass", 26, 14, 84, 0.9, 1, 1.5 } },
	Extra = function(put, folder, a, b, mid, off)
		-- the old mine: a lift, a drill, and rails with a cart on them
		big(put, off, "CavernHoist", -54, b - 100, facing(-1, 0.3), 1.3, 9)
		big(put, off, "CavernDrill", 48, a + 52, facing(1, 0.6), 1.15, 9)
		for i, p in { { 44, b - 78 }, { -44, a + 158 } } do
			big(put, off, "CavernRails", p[1], p[2], PI / 2 + (i - 1.5) * 0.3, 1.1, 11)
			put("MineCart", p[1], p[2], PI / 2 + (i - 1.5) * 0.3, 0.95, 3)
		end
		pools(folder, off, "CavernPool", { { -54, a + 96, 1.15 }, { 56, a + 168, 0.95 } }, 26)
		lamps(put, "CavernLamp", a, b, { a + 50, mid - 36, mid + 36, b - 60 })
		-- the roof: rock spans with dripstones high over the valley, spiders on their threads below
		for i = 0, 6 do air(folder, "CavernSpan", 0, 6 + (i % 3) * 5, a + 36 + i * 68, (i % 2) * PI, 1).Name = "CavernSpan" end
		for i, p in { { -34, 0, 20 }, { 38, 2, 19 }, { -40, 3, 21 }, { 30, 5, 19 }, { -28, 6, 20 } } do air(folder, "CavernSpider", p[1], p[3], a + 36 + p[2] * 68, i, 1.1, 1.6) end
		for i = 1, 4 do shaft(folder, (if i % 2 == 0 then 1 else -1) * (26 + i * 6), a + i * 96, 13, rgb(255, 206, 130)) end
		for i = 0, 3 do flyers(folder, "Bat", 5, V3(84, 14, 96), V3(0, 20 + i % 2 * 5, a + 60 + i * 120)) end
		spill(folder, off, 2, a, b, a + 4, a + 36, -1, 33, 22, { { "JungleFern", 2, 0.8 }, { "JungleBush", 3, 0.7 }, { "JungleBigLeaf", 2.4, 0.7 }, { "JungleFlowers", 1.5, 0.8 }, { "JungleTree", 3.6, 0.8 } })
		spill(folder, off, 2, a, b, b - 36, b - 3, 1, 34, 20, { { "BasaltB", 3.4, 0.9 }, { "CharStump", 4, 0.7 }, { "VolcanicGrass", 1, 1.3 }, { "Volcanic_BoulderB", 2, 1 }, { "VolcanicRopes", 4, 0.7 }, { "CharTreeA", 2.6, 0.75 } })
	end,
}

Zones.Volcanic = { Theme = "Volcanic", Mix = { "Cavern", nil }, Waves = 2, Seed = 48, Step = 40, Landmark = "VolcanoBig", LandmarkScale = 0.9,
	Groups = {
		function(put, x, z, s, r)
			put("BasaltA", x + s * 7, z, facing(s, 0), 1.2, 6.4)
			put("BasaltB", x - s * 3, z + 8, nil, 1.1, 3.4)
			put("CharTreeB", x + s * 2, z - 13, nil, 1.1, 3)
			put("VolcanicLily", x - s * 5, z - 3, nil, 1.1, 1.5)
		end,
		function(put, x, z, s, r)
			put("VolcanicSpout", x + s * 6, z, nil, 1.15, 6.5)
			put("VolcanicRopes", x - s * 5, z + 9, nil, 1, 5)
			put("CharTreeA", x - s * 2, z - 11, nil, 1.05, 2.8)
			put("VolcanicVent", x + s * 11, z + 14, nil, 1, 3.4)
			put("VolcanicGrass", x - s * 6, z - 4, nil, 1.3, 1)
		end,
		function(put, x, z, s, r)
			put("VolcanicCave", x + s * 9, z, facing(s, 0.1), 1.1, 9)
			put("CharTreeA", x + s * 5, z + 16, nil, 1.2, 3)
			put("CharLog", x - s * 5, z + 9, s * 0.6, 0.9, 5)
			put("VolcanicSucculent", x - s * 3, z - 9, nil, 1, 2.2)
		end,
		function(put, x, z, s, r)
			put("CharTreeB", x + s * 8, z + 4, nil, 1.4, 3.6)
			put("CharTreeA", x + s * 2, z - 9, nil, 1.1, 2.8)
			put("CharStump", x - s * 4, z + 5, nil, 1, 4)
			put("VolcanicNest", x + s * 12, z - 13, nil, 1.1, 5)
			put("VolcanicGrass", x - s * 6, z - 4, nil, 1.3, 1)
		end,
	},
	Singles = { { "BasaltA", 4, 60, 80, 6, 0.8, 1.1 }, { "BasaltB", 8, 26, 82, 3.4, 0.7, 1.1 }, { "CharTreeA", 9, 28, 80, 2.8, 0.8, 1.25 }, { "CharTreeB", 8, 30, 80, 3, 0.8, 1.3 }, { "CharStump", 5, 24, 78, 4, 0.7, 1 }, { "CharLog", 3, 26, 74, 6, 0.7, 1 },
		{ "VolcanicRopes", 5, 24, 78, 4.6, 0.7, 1 }, { "VolcanicNest", 2, 40, 74, 4.8, 0.8, 1 }, { "VolcanicSucculent", 8, 18, 82, 2, 0.7, 1.1 }, { "VolcanicLily", 12, 16, 80, 1.5 }, { "VolcanicGrass", 30, 14, 84, 0.9, 1, 1.5 }, { "VolcanicVent", 4, 30, 78, 3.2, 0.7, 1 } },
	Extra = function(put, folder, a, b, mid, off)
		big(put, off, "VolcanicTiki", 44, a + 66, facing(1), 1.15, 7)
		big(put, off, "VolcanicTiki", -44, b - 118, facing(-1), 1.3, 8)
		for i, p in { { -55, mid + 56, 1.35 }, { 58, b - 104, 1.1 } } do -- (warm springs between all the lava)
			big(put, off, "VolcanicSpring", p[1], p[2], facing(if p[1] < 0 then -1 else 1), p[3], 12)
		end
		for _, m in pools(folder, off, "VolcanicPool", { { -54, a + 60, 1 }, { 54, a + 134, 1.25 }, { -56, a + 178, 0.9 }, { -52, b - 50, 1 } }, 26) do
			glowLight(m.Main, rgb(255, 120, 40), 22, 0.8)
		end
		arch(put, "VolcanicArch", 2, a, b, b - 62, -0.2, off)
		lamps(put, "VolcanicLamp", a, b, { mid - 40, mid + 40 })
		-- the big volcanoes behind the walls
		for i, p in { { -190, a + 90, 4.4 }, { 200, a + 210, 5.2 }, { -205, b - 90, 5 }, { 185, b - 20, 3.8 } } do
			local m = air(folder, "VolcanoBig", p[1], -12, p[2], (if p[1] < 0 then PI / 2 else -PI / 2) + 0.3, p[3])
			m.Name = "FarVolcano"
			smoke(m.Main, V3(p[1], 16 * p[3], p[2]), rgb(120, 90, 110), 46, 1.6)
		end
		spill(folder, off, 2, a, b, a + 4, a + 34, -1, 35, 18, { { "CavernStalagB", 3.4, 0.8 }, { "Cavern_BoulderB", 2, 1 }, { "CavernGrass", 1, 1.3 }, { "CavernShroomB", 3.4, 0.7 }, { "Cavern_BoulderA", 3, 0.8 } })
		spill(folder, off, 2, a, b, b - 40, b - 3, 1, 36, 24, { { "SkyCloudB", 2.8, 1.1 }, { "SkyCloudA", 5, 0.8 }, { "SkyCotton", 2, 1 }, { "SkyGrass", 1, 1.4 }, { "SkyCloudB", 2.8, 0.8 } })
		-- the first clouds drift in over the last rocks
		for i = 0, 11 do
			local s = if i % 2 == 0 then 1 else -1
			air(folder, "SkyCloudA", s * (82 + (i * 7) % 14), 1 + (i * 11) % 38, b - 34 + (i * 17) % 40, i, 1.7 + i % 3 * 0.5, 0.8)
		end
	end,
}

Zones.Sky = { Waves = 2, Seed = 49, Step = 40, Landmark = "SkyTemple",
	Groups = {
		function(put, x, z, s, r)
			put("SkyCloudCat", x + s * 5, z, facing(s, 0.2), 1.15, 7)
			put("SkyCotton", x - s * 4, z + 9, nil, 1.1, 2)
			put("SkyCotton", x - s * 2, z + 13, nil, 0.8, 1.6)
			put("SkyFlowers", x - s * 6, z - 6, nil, 1.2, 1.5)
			put("SkyCloudB", x + s * 9, z - 13, nil, 1.2, 3)
		end,
		function(put, x, z, s, r)
			put("SkyColumn", x + s * 3, z - 7, facing(s, 0.2), 1.2, 5)
			put("SkyCloudTower", x + s * 9, z + 8, nil, 1.05, 6)
			put("SkyCloudB", x - s * 5, z + 4, nil, 1.1, 2.6)
			put("SkyFlowers", x - s * 5, z - 13, nil, 1.1, 1.5)
		end,
		function(put, x, z, s, r)
			put("SkyCloudSwirl", x + s * 6, z, nil, 1.2, 6)
			put("SkyChimes", x - s * 3, z + 11, facing(s), 0.85, 4.6)
			put("SkyCloudHeart", x + s * 5, z - 15, facing(s), 0.8, 5)
			put("SkyGrass", x - s * 6, z + 2, nil, 1.4, 1)
		end,
		function(put, x, z, s, r)
			put("SkyCloudStorm", x + s * 6, z + 3, facing(s, 0.2), 1.1, 7.5)
			put("SkyCloudNap", x - s * 1, z - 12, facing(s), 0.85, 6)
			put("SkyFlowers", x - s * 5, z + 9, nil, 1.2, 1.5)
			put("SkyGrass", x - s * 6, z, nil, 1.4, 1)
		end,
		function(put, x, z, s, r)
			put("SkyCloudRain", x + s * 5, z, facing(s, 0.2), 1.1, 6)
			put("SkyCloudFish", x + s * 6, z + 16, facing(s), 0.9, 5.6)
			put("SkyCotton", x - s * 4, z - 7, nil, 1, 2)
			put("SkyColumn", x + s * 2, z - 14, facing(s, 1.2), 0.85, 4)
		end,
	},
	Singles = { { "SkyCloudA", 6, 40, 80, 4.4, 0.7, 1 }, { "SkyCloudB", 14, 22, 82, 2.8, 0.7, 1.2 }, { "SkyCloudTower", 2, 56, 76, 6, 0.8, 1 }, { "SkyCloudHeart", 2, 32, 60, 5, 0.6, 0.8 }, { "SkyChimes", 2, 26, 60, 5, 0.7, 0.85 },
		{ "SkyCotton", 18, 20, 82, 1.9, 0.7, 1.2 }, { "SkyFlowers", 18, 15, 80, 1.5, 1, 1.4 }, { "SkyGrass", 28, 14, 84, 0.9, 1, 1.5 } },
	Walls = function(folder, a, b)
		-- banks of clouds instead of rock
		local n = math.round((b - a) / 40)
		for _, s in { -1, 1 } do
			for i = 1, n do
				local z = a + (b - a) * (i - 0.5) / n
				local m = K.put(if (i + (if s > 0 then 1 else 0)) % 2 == 0 then "SkyBankA" else "SkyBankB", folder, CFrame.lookAt(V3(s * 94, -1, z), V3(s * 200, -1, z)), { Shadow = false })
				m:SetAttribute("LodKeep", true)
			end
		end
	end,
	Extra = function(put, folder, a, b, mid, off)
		big(put, off, "SkyMill", -56, a + 112, facing(-1, 0.3), 1.35, 11)
		big(put, off, "SkyMill", 58, b - 84, facing(1, 0.3), 1.2, 10)
		for i, p in { { 42, 40, 118, 1.2 }, { -50, 52, 262, 1.35 }, { 60, 58, 340, 1.1 }, { -30, 62, 420, 1 }, { -104, 74, 60, 1.6 } } do
			air(folder, "SkyBalloon", p[1], p[2], a + p[3], i * 1.3, p[4], 1.4)
		end
		arch(put, "SkyCloudArch", 2, a, b, a + 46, 0.2, off, 14)
		lamps(put, "SkyLamp", a, b, { mid - 40, mid + 40, b - 90 })
		for i, z in { mid - 66, b - 118 } do air(folder, "SkyRainbow", 0, -2, z, 0.12, 1.95) for _, s in { -1, 1 } do table.insert(off, V3(s * 66, 13, z)) end end
		-- the only trees up here grow on the floating islands
		for i, p in { { -62, 40, 74, "A" }, { 66, 46, 150, "B" }, { -76, 52, 208, "C" }, { 58, 38, 262, "A" }, { -66, 44, 330, "B" }, { 74, 50, 396, "A" }, { -58, 36, 436, "C" }, { 40, 58, 60, "C" }, { -124, 70, 150, "A" }, { 132, 74, 250, "B" }, { -130, 66, 400, "A" } } do
			air(folder, "SkyIsle" .. p[4], p[1], p[2], a + p[3], i * 1.7, if math.abs(p[1]) > 100 then 1.7 else 1)
		end
		air(folder, "SkyWhale", -30, 48, a + 160, 0.9, 1.5, 2)
		air(folder, "SkyWhale", 34, 60, b - 60, -2.3, 1.1, 1.6)
		for i, p in { { 26, 30, 88 }, { -34, 34, 190 }, { 40, 32, 304 }, { -26, 36, 380 } } do air(folder, "SkyKite", p[1], p[2], a + p[3], i * 1.5, 1, 1.4) end
		air(folder, "SkyMoon", -210, 120, b - 120, 0.9, 1.9)
		air(folder, "SkyMoon", 190, 150, a + 150, -0.8, 0.9)
		for i = 1, 14 do air(folder, "SkyCloudA", (if i % 2 == 0 then 1 else -1) * (20 + (i * 37) % 130), 46 + (i * 13) % 40, a + i * 33, i, 1.6 + i % 3 * 0.5, 1.2) end
		spill(folder, off, 2, a, b, a + 4, a + 32, -1, 37, 14, { { "BasaltB", 3.4, 0.8 }, { "Volcanic_BoulderB", 2, 1 }, { "CharStump", 4, 0.7 }, { "VolcanicGrass", 1, 1.3 }, { "VolcanicLily", 1.5, 1 } })
		spill(folder, off, 2, a, b, b - 40, b - 3, 1, 38, 22, { { "GalaxyMoonRockB", 2.4, 1 }, { "GalaxyMoonRockA", 4, 0.8 }, { "GalaxyGrass", 1, 1.4 }, { "GalaxyFlowers", 1.5, 1.2 }, { "GalaxyBulb", 3.4, 0.7 } })
		for i = 0, 6 do air(folder, if i % 3 == 0 then "GalaxyAsteroidA" else "GalaxyAsteroidB", (if i % 2 == 0 then 1 else -1) * (24 + (i * 17) % 50), 18 + (i * 13) % 34, b - 6 - i * 9, i, 0.9, 1.1) end
	end,
}

Zones.Galaxy = { Theme = "Galaxy", Waves = 2, Seed = 50, Step = 40, Landmark = "GalaxyOrrery",
	Groups = {
		function(put, x, z, s, r)
			put("GalaxyCrater", x + s * 4, z, nil, 1, 9.5)
			put("GalaxyMoonRockA", x + s * 12, z + 13, nil, 1.2, 4.4)
			put("GalaxyBulb", x - s * 5, z - 12, nil, 1.1, 3.6)
			put("GalaxyGrass", x - s * 6, z + 11, nil, 1.4, 1)
		end,
		function(put, x, z, s, r)
			put("GalaxyTentacle", x + s * 6, z, nil, 1.2, 6)
			put("GalaxyEyes", x - s * 3, z + 9, facing(s), 1, 3.6)
			put("GalaxyFlowers", x - s * 5, z - 5, nil, 1.2, 1.5)
			put("GalaxyCraterGoo", x + s * 4, z - 17, nil, 0.85, 6.6)
		end,
		function(put, x, z, s, r)
			put("Galaxy_SpireRock", x + s * 9, z - 5, nil, 1.2, 5)
			put("GalaxyMeteor", x - s * 1, z + 6, s, 0.95, 3.4)
			put("GalaxyMoonRockB", x - s * 5, z - 5, nil, 1.2, 2.6)
			put("GalaxyBulb", x + s * 8, z + 13, nil, 1.3, 4)
			put("GalaxyFlowers", x - s * 5, z + 14, nil, 1.1, 1.5)
		end,
		function(put, x, z, s, r)
			put("GalaxyMoonRockA", x + s * 7, z, nil, 1.6, 6)
			put("GalaxyEyes", x + s * 3, z + 13, facing(s), 1.2, 4)
			put("GalaxyCrater", x - s * 1, z - 13, nil, 0.6, 5.8)
			put("GalaxyTentacle", x + s * 14, z - 12, nil, 0.8, 4)
			put("GalaxyGrass", x - s * 5, z + 4, nil, 1.4, 1)
		end,
	},
	Singles = { { "GalaxyCrater", 4, 32, 76, 7, 0.5, 0.75 }, { "GalaxyMoonRockA", 6, 26, 82, 4.2, 0.7, 1.1 }, { "GalaxyMoonRockB", 12, 18, 82, 2.4, 0.8, 1.3 }, { "GalaxyBulb", 7, 24, 80, 3.4, 0.7, 1.1 }, { "GalaxyEyes", 4, 26, 76, 3.4, 0.7, 1 },
		{ "GalaxyTentacle", 3, 40, 78, 5, 0.7, 1 }, { "GalaxyMeteor", 2, 30, 78, 3, 0.7, 1 }, { "GalaxyFlowers", 18, 15, 80, 1.5, 1, 1.4 }, { "GalaxyGrass", 28, 14, 84, 0.9, 1, 1.5 } },
	Extra = function(put, folder, a, b, mid, off)
		-- the moon base on one side, the visitors on the other
		big(put, off, "GalaxyRocket", 56, a + 108, facing(1), 1.25, 13)
		big(put, off, "GalaxyDome", -54, a + 74, facing(-1, 0.3), 1.35, 12)
		big(put, off, "GalaxyDish", -56, a + 132, facing(-1, 0.2), 1.2, 9)
		big(put, off, "GalaxyRover", 36, a + 66, facing(1, 0.9), 0.95, 5.5)
		big(put, off, "GalaxyAstronaut", -38, a + 168, facing(-1), 0.9, 7)
		big(put, off, "GalaxyObservatory", 58, b - 100, facing(1, 0.3), 1.15, 12)
		big(put, off, "GalaxyUFOLanded", -56, b - 124, facing(-1), 1.2, 13)
		pools(folder, off, "GalaxyCraterGoo", { { 54, mid + 58, 1.5 } }, 24)
		lamps(put, "GalaxyLamp", a, b, { mid - 38, mid + 38, b - 90 })
		-- the great portal at the end of the world, in front of the last wall
		local gate = put("GalaxyPortal", 0, b - 15, PI, 2.2, 17, { Force = true })
		K.keepOut(gate, V3(0, 0, b - 15), 34)
		for _, x in { -78, -39, 0, 39, 78 } do
			K.cliff("Galaxy_Cliff" .. (if x == 0 then "Tall" elseif x % 2 == 0 then "B" else "A"), folder, CFrame.lookAt(V3(x, 0, b), V3(x, 0, b + 1)), 1.03, Random.new(x + 100), false):SetAttribute("LodKeep", true)
		end
		for i, p in { { "PlanetA", -170, 96, 90, 2.4 }, { "PlanetB", 180, 120, 170, 3 }, { "PlanetC", -190, 130, 300, 2.6 }, { "Moon", 120, 88, 60, 2 }, { "PlanetA", 165, 92, 400, 1.7 }, { "Moon", -112, 78, 210, 1.6 }, { "PlanetC", 60, 150, 640, 4 }, { "PlanetB", -90, 110, 600, 2.4 } } do
			air(folder, "Galaxy" .. p[1], p[2], p[3], a + p[4], if p[2] < 0 then PI / 2 else -PI / 2, p[5])
		end
		-- space events: a black hole, comets, spiral galaxies far off
		local hole = K.put("GalaxyBlackHole", folder, CFrame.new(-128, 92, a + 372) * CFrame.Angles(0.5, 0.6, -0.55), { Scale = 2.3, Shadow = false })
		hole:SetAttribute("LodKeep", true)
		for i, p in { { 70, 62, 150, 2.2, 1.6 }, { -84, 74, 40, -0.9, 1.3 }, { 96, 96, 330, 2.5, 2.4 } } do air(folder, "GalaxyComet", p[1], p[2], a + p[3], p[4], p[5], 1.2, 0.35) end
		for i, p in { { -230, 170, 230, 2.6, 0.4 }, { 240, 180, 330, 3, -0.5 }, { 0, 210, 720, 4, 0 } } do
			K.put("GalaxySpiral", folder, CFrame.lookAt(V3(p[1], p[2], a + p[3]), V3(0, 20, a + 240)) * CFrame.Angles(PI / 2 + 0.35, 0, p[5]), { Scale = p[4], Shadow = false }):SetAttribute("LodKeep", true)
		end
		for i, p in { { -140, 90, 150, PI / 2 }, { 145, 86, 300, -PI / 2 }, { 0, 96, 560, PI } } do air(folder, "GalaxyConstellation", p[1], p[2], a + p[3], p[4], 2.6) end
		for i = 1, 10 do air(folder, if i % 3 == 0 then "GalaxyAsteroidA" else "GalaxyAsteroidB", (if i % 2 == 0 then 1 else -1) * (18 + (i * 29) % 62), 26 + (i * 11) % 30, a + 14 + i * 44, i, 0.8 + i % 3 * 0.3, 1.1) end
		flyers(folder, "Ufo", 1, V3(110, 10, 150), V3(0, 30, a + 130))
		flyers(folder, "Ufo", 2, V3(120, 14, 150), V3(0, 40, b - 130))
		spill(folder, off, 2, a, b, a + 4, a + 36, -1, 39, 18, { { "SkyCloudB", 2.8, 1 }, { "SkyCloudA", 5, 0.8 }, { "SkyCotton", 2, 1 }, { "SkyGrass", 1, 1.4 } })
		for i = 0, 11 do
			local s = if i % 2 == 0 then 1 else -1
			air(folder, "SkyCloudA", s * (82 + (i * 7) % 14), 1 + (i * 11) % 38, a - 6 + (i * 17) % 42, i, 1.7 + i % 3 * 0.5, 0.8)
		end
	end,
}
end
