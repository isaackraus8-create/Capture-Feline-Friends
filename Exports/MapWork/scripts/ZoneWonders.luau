-- The big set pieces of the six older zones (owner request 2026-12-23: as detailed and unique as the newest zones). Each zone has its own idea:
-- the meadow is a farm of cats, the desert a lost cat kingdom with a camp and a market, the snow a ski village, the lagoon a sunken world,
-- the crystal garden a wizard's garden. The castle was rich already and only gets a carriage and knights. Models: Exports/MapWork/zone_j.py, zone_k.py.
-- ZoneDress calls it (its Extra) for the desert to the castle; the hand-placed meadow: require(ServerStorage.ZoneWonders:Clone()).Meadow().
local CS = game:GetService("CollectionService")
local K = require(game.ServerStorage.ValleyKit:Clone())
local V3, PI = Vector3.new, math.pi
local W = {}

-- side: -1 / 1; turned toward the middle, `extra` = also toward the players who come from the spawn
local function face(side, extra) return -side * (PI / 2 + (extra or 0.4)) end

local function flyers(folder, kind, count, size, at)
	local q = K.part(folder, "Flyers", size, CFrame.new(at), nil, { Transparency = 1 })
	q:SetAttribute("Kind", kind) q:SetAttribute("Count", count) CS:AddTag(q, "Flyers")
end

-- { model, x, z from the zone's start, radius kept free, yaw, scale, height }; a light at night if it has lit glass
local LIT = { MeadowTreehouse = 20, DesertCamp = 22, DesertBazaar = 20, SnowIcePalace = 26, SnowChalet = 22, LagoonClam = 20, CrystalGreenhouse = 22, CrystalWizard = 22, CrystalMusicBox = 20, CrystalGeode = 22 }
W.Places = {
	SunnyDesert = {
		{ "DesertSphinx", -57, 55, 23, face(-1, 0.95), 1.3 }, { "DesertTomb", 80, 170, 15, face(1, 0), 1 }, { "DesertCamp", -58, 124, 14, face(-1), 1.15 }, { "DesertBazaar", 52, 38, 11, face(1), 1 },
		{ "DesertColossus", -60, 190, 17, face(-1), 1.25 }, { "DesertSundial", 46, 210, 10.5, face(1), 1 }, { "DesertJar", 34, 138, 5, face(1, 1), 1 },
		{ "DesertDuneA", 66, 132, 13, 0.4, 1 }, { "DesertDuneB", -40, 150, 9, 0.2, 1 }, { "DesertDuneA", -64, 238, 13, -0.3, 0.9 }, { "DesertDuneB", 62, 244, 9, 0.1, 1 },
	},
	SnowyPeaks = {
		{ "SnowIcePalace", -69, 82, 23, face(-1, 0.35), 1.3 }, { "SnowChalet", 60, 62, 13, face(1), 1 }, { "SnowCocoa", 38, 88, 8, face(1), 1 }, { "SnowIceCave", 75, 158, 14, face(1, 0), 1 },
		{ "SnowFrozenShip", -55, 200, 16, PI - 0.75, 1.15, 0.1, true }, { "SnowFort", 40, 186, 10, face(1), 1 }, { "SnowChalet", -58, 258, 13, face(-1), 1 },
	},
	CoralLagoon = {
		{ "LagoonWreck", -56, 88, 21, PI - 0.7, 1.35 }, { "LagoonTemple", 64, 176, 18, face(1), 1.3 }, { "LagoonOctopus", -58, 164, 14, face(-1), 1.25 }, { "LagoonClam", 58, 52, 10, face(1), 1.05 },
		{ "LagoonSandcastle", 40, 222, 11, face(1), 1.05 }, { "LagoonSeahorse", -30, 62, 5, PI / 2 + 0.6, 0.95 }, { "LagoonSeahorse", 34, 262, 5, PI / 2 + 0.6, 0.95 }, { "LagoonClam", -62, 236, 10, face(-1), 0.9 },
	},
	CrystalGarden = {
		{ "CrystalGeode", 72, 92, 15, face(1, 0.3), 1.3 }, { "CrystalGreenhouse", -58, 84, 13, face(-1), 1.4 }, { "CrystalMusicBox", 52, 152, 11, face(1), 1.2 }, { "CrystalHarp", -46, 158, 8.5, face(-1), 1.05 },
		{ "CrystalWizard", -60, 246, 13, face(-1), 1.35 }, { "CrystalGeode", 74, 300, 13, face(1, 0.2), 0.95 }, { "CrystalHarp", 44, 240, 8, face(1), 0.9 },
	},
	CatCastle = {
		{ "RoyalCarriage", 36, 330, 8, PI + 0.5, 1.05 }, { "RoyalKnight", -23, 420, 3, PI - 0.25, 1.15 }, { "RoyalKnight", 23, 420, 3, PI + 0.25, 1.15 }, { "RoyalKnight", -23, 366, 3, PI - 0.25, 1.15 }, { "RoyalKnight", 23, 366, 3, PI + 0.25, 1.15 },
		{ "RoyalKnight", -23, 60, 3, PI - 0.25, 1.15 }, { "RoyalKnight", 23, 60, 3, PI + 0.25, 1.15 },
	},
}
local WAVES = { SunnyDesert = 1, SnowyPeaks = 2, CoralLagoon = 2, CrystalGarden = 2, CatCastle = 0 }
W.Log = {}

local function finish(m)
	local lit = LIT[m.Name]
	if lit and m:FindFirstChild("Glow") then K.light(m.Glow, nil, lit) end
	if m.Name == "CrystalMusicBox" then -- the dancer turns
		local r = m.Rotor
		r:SetAttribute("SpinAxis", V3(0, 1, 0)) r:SetAttribute("SpinSpeed", 0.7)
		r:SetAttribute("SpinPivot", r.CFrame:PointToObjectSpace(m.WorldPivot.Position))
		CS:AddTag(r, "Spin")
	end
end

-- zone: the zone's name; put, folder, a, b, off: what ZoneDress gives an Extra
function W.Place(zone, put, folder, a, b, off)
	local done = {}
	for _, p in W.Places[zone] do
		local z = a + p[3]
		local gap = math.abs(p[2] - K.pathX(WAVES[zone], a, b, z)) - p[4]
		if gap < 7 then table.insert(W.Log, `{p[1]} stands {math.round(gap)} from the path`) end
		for _, q in done do
			local d = ((q[2] - p[2]) ^ 2 + (q[3] - p[3]) ^ 2) ^ 0.5 - q[4] - p[4]
			if d < 0 then table.insert(W.Log, `{p[1]} and {q[1]} overlap by {math.round(-d)}`) end
		end
		table.insert(done, p)
		local m = put(p[1], p[2], z, p[5], p[6], p[4], { Force = true, Y = p[7] })
		if not p[8] then K.keepOut(m, V3(p[2], 0, z), p[4] * 1.75) end
		finish(m)
	end
	if zone == "SunnyDesert" then
		flyers(folder, "Carpet", 2, V3(110, 8, 190), V3(0, 21, (a + b) / 2))
	elseif zone == "SnowyPeaks" then -- the ski lift along the right wall
		local s, x = 1.25, 68
		for i = 0, 2 do
			local z = a + 98 + i * 78 * s
			put("SnowLiftPylon", x, z, 0, s, 3.4, { Force = true })
			if i < 2 then
				local l = K.put("SnowLiftLine", folder, CFrame.new(x, 24 * s, z + 39 * s), { Scale = s })
				l:SetAttribute("LodKeep", true)
			end
		end
	elseif zone == "CoralLagoon" then
		flyers(folder, "Jelly", 9, V3(140, 12, 150), V3(0, 21, a + 90))
		flyers(folder, "Jelly", 9, V3(140, 12, 150), V3(0, 21, b - 90))
	elseif zone == "CrystalGarden" then
		flyers(folder, "PrismButterfly", 9, V3(130, 9, 160), V3(0, 9, a + 95))
		flyers(folder, "PrismButterfly", 9, V3(130, 9, 160), V3(0, 9, b - 95))
	end
end

-- the meadow was placed by hand: its plants make room for the new pieces, everything else stays
local PLANTS = { "^Oak", "^Blossom", "^Bush", "^Flowers", "^Lupine", "^Sunflowers", "^Clover", "^Grass", "^Fern", "^Mushrooms", "^RockPile", "^FallenLog", "^RockMossy" }
W.MeadowPlaces = {
	{ "MeadowTreehouse", 73, 270, 12, face(1), 1.1 }, { "MeadowScarecrow", -73, 262, 10, face(-1, 0.5), 1 }, { "MeadowYarn", -45, 304, 10, face(-1), 1 }, { "MeadowHives", 48, 300, 7, face(1), 1 },
	{ "MeadowTeaParty", 62, 382, 10.5, 0.4, 1 }, { "MeadowHayCart", -66, 338, 10, face(-1, 0.7), 1 }, { "MeadowWell", 36, 270, 5, face(1), 1 },
}
function W.Meadow()
	local folder = workspace.Map.Decorations.CatMeadow
	for _, m in folder:GetChildren() do if m:GetAttribute("Wonder") then m:Destroy() end end
	local gone = 0
	for _, p in W.MeadowPlaces do
		for _, m in folder:GetChildren() do
			for _, n in PLANTS do
				if m:IsA("Model") and string.find(m.Name, n) then
					local q = m.WorldPivot.Position
					local own = if string.find(m.Name, "^OakBig") then 5 elseif string.find(m.Name, "^Oak") or string.find(m.Name, "^Blossom") then 3.5 else 0.5
					if (V3(q.X, 0, q.Z) - V3(p[2], 0, p[3])).Magnitude < p[4] + own then m:Destroy() gone += 1 end
					break
				end
			end
		end
		local m = K.put(p[1], folder, CFrame.new(p[2], -0.05, p[3]) * CFrame.Angles(0, p[5], 0), { Scale = p[6] })
		m:SetAttribute("Wonder", true)
		K.keepOut(m, V3(p[2], 0, p[3]), p[4] * 1.75)
		finish(m)
	end
	for i, z in { 286, 352 } do -- the fair's flags over the path (they hang 11 studs up)
		local m = K.put("MeadowBunting", folder, CFrame.new(K.pathX(1, 240, 400, z), -0.05, z) * CFrame.Angles(0, if i == 1 then 0.12 else -0.15, 0))
		m:SetAttribute("Wonder", true)
	end
	return gone
end

return W
