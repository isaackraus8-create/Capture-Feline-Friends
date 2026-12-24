-- Builds Toucan Tropics, the rainforest fishing island (owner request 2026-12-23): Workspace.Map.RainforestIsland at Config.Fishing.Islands.Tropics.Center.
-- It has the first island's shape: the docks, pads, walls and floor are copies of Workspace.Map.FishingIsland; everything you see on it is its own
-- (Exports/MapWork/tropics.py, tropics_ground.py). Running it again rebuilds the whole island: require(ServerStorage.TropicsDress:Clone()).Build()
-- .Sea() makes the water and the sea floor (once).
local CS = game:GetService("CollectionService")
local SS = game:GetService("ServerStorage")
local K = require(SS.ValleyKit:Clone())
local V3, RGB, PI = Vector3.new, Color3.fromRGB, math.pi
local OLD, NEW = V3(6000, 0, -2500), V3(6000, 0, -6500)
local M = {}

function M.Sea()
	local T = workspace.Terrain
	for x = 4500, 7250, 250 do
		for z = -8000, -5250, 250 do
			T:FillBlock(CFrame.new(x + 125, -6, z + 125), V3(250, 12, 250), Enum.Material.Water)
			T:FillBlock(CFrame.new(x + 125, -16, z + 125), V3(250, 8, 250), Enum.Material.Sand)
		end
		task.wait()
	end
	-- the hills under the island, exactly as they are under the first one
	local a, b = OLD - V3(160, 24, 160), OLD + V3(160, 16, 160)
	local region = T:CopyRegion(Region3int16.new(Vector3int16.new(a.X // 4, a.Y // 4, a.Z // 4), Vector3int16.new(b.X // 4, b.Y // 4, b.Z // 4)))
	local c = a + (NEW - OLD)
	T:PasteRegion(region, Vector3int16.new(c.X // 4, c.Y // 4, c.Z // 4), true)
	region:Destroy()
end

-- the hut stands so that its counters are under the rods and the fish
M.HutAt = CFrame.new(NEW + V3(102.85, 3.6, -6)) * CFrame.Angles(0, -PI / 2, 0)

-- the words of the shop's three signs lie on the painted boards of the hut (they floated in front of it before, 2026-12-23)
function M.FixShop(shop)
	local function onBoard(p, y, z, x, size)
		p.Size, p.Transparency, p.CanCollide, p.CastShadow = size, 1, false, false
		p.CFrame = CFrame.new(NEW + V3(x, y, z)) * p.CFrame.Rotation
	end
	onBoard(shop.ShopSign, 17.8, -6, 102.85 - 11.92, V3(9.8, 2.6, 0.1))
	for _, p in shop:GetChildren() do
		if p.Name == "CounterSign" then
			onBoard(p, 5.55, if p.Position.Z - NEW.Z > -6 then 1 else -13, 102.85 - 12.16, V3(5.2, 1.15, 0.1))
		elseif p.Name == "Walls" then
			-- the invisible walls as deep as the hut itself
			p.Size, p.CFrame = V3(18.6, 11, 25), CFrame.new(NEW + V3(102.85, 9.1, -6))
		end
	end
end

-- no decorations on the paths (owner decision 2026-12-23): how far a spot is from the painted path (path() in island.py; below 0 = on it)
local SEGS = { { 0, 66, 0, 50, 4.6 }, { 0, 50, 2, 40, 4.6 }, { 2, 40, 0, 12, 4 }, { 0, 12, 24, 0, 3.6 }, { 24, 0, 40, -6, 3.6 }, { 40, -6, 58, -6, 3.7 }, { 0, 12, -24, 2, 3.6 }, { -24, 2, -42, -10, 3.6 }, { -42, -10, -60, -10, 3.7 } }
function M.PathDistance(x, z)
	local best = math.sqrt(x ^ 2 + (z - 10) ^ 2) - 8.6
	for _, s in SEGS do
		local dx, dz = s[3] - s[1], s[4] - s[2]
		local t = math.clamp(((x - s[1]) * dx + (z - s[2]) * dz) / (dx ^ 2 + dz ^ 2), 0, 1)
		best = math.min(best, math.sqrt((x - s[1] - dx * t) ^ 2 + (z - s[2] - dz * t) ^ 2) - s[5] - 0.6)
	end
	return best
end

-- moves everything that stands on a path or reaches over its edge out onto the grass, straight away from the path
local NEED = { TropicLamp = 2.4, TikiTorch = 1.6, TropicTotem = 4.4, TropicPerch = 3.6, TropicBanana = 3.2, JungleGiant = 6, JungleGiantB = 8.5, JungleFig = 6, JungleTree = 4.6, JunglePalm = 2.6 }
function M.ClearPaths(isl)
	local rp = RaycastParams.new()
	rp.FilterType = Enum.RaycastFilterType.Include
	rp.FilterDescendantsInstances = { isl.IslandFloor }
	local function ground(x, z)
		local h = workspace:Raycast(NEW + V3(x, 60, z), V3(0, -90, 0), rp)
		return if h then h.Position.Y else nil
	end
	local moved = {}
	for _, g in { isl.Garden, isl.Grove } do
		for _, m in g:GetChildren() do
			if not m:IsA("Model") or m.Name == "TropicFalls" then continue end
			local _, size = m:GetBoundingBox()
			local need = NEED[m.Name] or math.max(size.X, size.Z) / 2 + 0.4
			local at = m.WorldPivot.Position - NEW
			local x, z = at.X, at.Z
			for _ = 1, 200 do
				if M.PathDistance(x, z) >= need then break end
				local gx = M.PathDistance(x + 0.05, z) - M.PathDistance(x - 0.05, z)
				local gz = M.PathDistance(x, z + 0.05) - M.PathDistance(x, z - 0.05)
				local l = math.max(math.sqrt(gx ^ 2 + gz ^ 2), 1e-4)
				x += gx / l * 0.1
				z += gz / l * 0.1
			end
			if (V3(x, 0, z) - V3(at.X, 0, at.Z)).Magnitude > 0.01 then
				local a, b = ground(at.X, at.Z), ground(x, z)
				m:PivotTo(m.WorldPivot + V3(x - at.X, if a and b then b - a else 0, z - at.Z))
				table.insert(moved, string.format("%s %.1f,%.1f -> %.1f,%.1f need %.1f d %.1f y %s", m.Name, at.X, at.Z, x, z, need, M.PathDistance(x, z), tostring(b)))
			end
		end
	end
	-- pineapples that ended up at the foot of a lamp
	for _, q in { { 11.9, -2.3, 8.5, -5.5 }, { 9.6, 44.7, 14, 45 } } do
		for _, m in isl.Grove:GetChildren() do
			local at = m.WorldPivot.Position - NEW
			if m.Name == "TropicPineapple" and (at.X - q[1]) ^ 2 + (at.Z - q[2]) ^ 2 < 0.2 then
				local y = ground(q[3], q[4])
				m:PivotTo(m.WorldPivot + V3(q[3] - at.X, y - 0.15 - at.Y, q[4] - at.Z))
			end
		end
	end
	-- the barrel on the narrow fishing pier
	local barrel = isl.FishingPier:FindFirstChild("Barrel")
	if barrel then barrel:Destroy() end
	return moved
end

-- flowing water over a painted fall (AmbienceController): f = lip forward, lip height, foot forward, foot height, width at the lip, at the foot
function M.Flow(parent, cf, scale, x, f, lift)
	local h = (f[2] - f[4]) * scale
	local p = K.part(parent, "WaterFall", Vector3.new(f[5] * scale, h, 0.2), cf * CFrame.new(x * scale, f[4] * scale + h / 2, (f[1] + lift) * scale) * CFrame.Angles(0, math.pi, 0), nil, { Transparency = 1 })
	p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = false, false, false, false
	p:SetAttribute("Out", (f[3] - f[1]) * scale)
	p:SetAttribute("FootWidth", f[6] * scale)
	p:AddTag("WaterFall")
	return p
end
-- the three falls of the cat's head, and the one of TropicIsletA
M.FALLS = { { 0, { 5.9, 10.0, 9.2, 0.65, 4.25, 6.3 }, 1.2 }, { -10.2, { 3.0, 13.3, 5.8, 0.65, 3.05, 3.9 }, 0.85 }, { 10.4, { 2.7, 15.7, 5.7, 0.65, 2.65, 3.5 }, 0.7 } }
M.ISLET = { -1.45, { 5.6, 14.75, 8.6, 0.1, 2.65, 4 }, 0.5 }


function M.Build()
	local map = workspace.Map
	local src = map.FishingIsland
	local old = map:FindFirstChild("RainforestIsland")
	if old then old:Destroy() end
	local isl = Instance.new("Model")
	isl.Name = "RainforestIsland"
	local shift = NEW - OLD
	local function copy(name)
		local c = src[name]:Clone()
		for _, d in c:GetDescendants() do
			if d:GetAttribute("LodAt") then d:SetAttribute("LodAt", nil) d:SetAttribute("LodSize", nil) end
		end
		if c:IsA("BasePart") then c.CFrame += shift else
			local f = if c:IsA("Model") then c else nil
			if f then f:PivotTo(f:GetPivot() + shift) else for _, d in c:GetDescendants() do if d:IsA("BasePart") then d.CFrame += shift end end end
		end
		c.Parent = isl
		return c
	end
	-- what the game uses, unchanged
	for _, n in { "BoatDock", "Arrival", "SwimWall", "IslandFloor", "SandSlope", "Ferry", "Dock", "FishingPier", "ShopWalk", "BuoyRing", "RodPad", "MarketPad", "CoveShop" } do
		copy(n)
		task.wait()
	end
	isl.Parent = map
	-- mossy wood for the docks
	for _, n in { "Dock", "FishingPier", "ShopWalk", "CoveShop" } do
		for _, d in isl[n]:GetDescendants() do
			if d:IsA("MeshPart") and d:FindFirstAncestor("DeckModels") then d.Color = RGB(186, 190, 176)
			elseif d:IsA("MeshPart") and d:FindFirstAncestor("Railing") and not d:FindFirstAncestor("DockLantern") then d.Color = RGB(176, 190, 160) end
		end
	end
	-- the buoys in toucan colours
	local BUOY = { RGB(255, 190, 80), RGB(190, 240, 90), RGB(255, 140, 130), RGB(120, 230, 230) }
	for i, b in isl.BuoyRing:GetChildren() do
		if b:IsA("Model") then for _, d in b:GetDescendants() do if d:IsA("MeshPart") then d.Color = BUOY[i % 4 + 1] end end end
	end
	local rp = RaycastParams.new()
	rp.FilterType = Enum.RaycastFilterType.Include
	rp.FilterDescendantsInstances = { isl.IslandFloor }
	local function ground(x, z)
		local h = workspace:Raycast(NEW + V3(x, 60, z), V3(0, -90, 0), rp)
		return if h then h.Position.Y else -9.8
	end
	local function at(x, z, yaw, dy) return CFrame.new(NEW + V3(x, ground(x, z) + (dy or -0.06), z)) * CFrame.Angles(0, yaw or 0, 0) end
	local function group(name) local g = Instance.new("Model") g.Name = name g.Parent = isl return g end
	-- the ground
	local gr = K.put("TropicsGround", isl, CFrame.new(NEW), { Name = "IslandGround" })
	for _, p in gr:GetChildren() do p.CastShadow = false p.CanCollide, p.CanQuery = false, false for _, t in src.IslandGround[p.Name]:GetTags() do p:AddTag(t) end p.DoubleSided = src.IslandGround[p.Name].DoubleSided end
	for k, v in src.IslandGround:GetAttributes() do gr:SetAttribute(k, v) end
	gr:SetAttribute("LodKeep", true)
	-- the shop: another house, tropical fish and rods on its counters
	local shop = isl.CoveShop
	local cf = M.HutAt
	shop.CoveHouse:Destroy()
	local hut = K.put("TropicHut", shop, cf, { Name = "CoveHouse" })
	hut:SetAttribute("LodKeep", true)
	local fishes = { Clownfish = "RainbowDiscus", Koi = "PeacockBass", Salmon = "Piranha", Sardine = "BananaBarb" }
	local A = game.ReplicatedStorage.Assets
	for a, b in fishes do
		local o = shop[a]
		local n = A.Fish[b]:Clone()
		for _, d in n:GetDescendants() do if d:IsA("Light") then d:Destroy() elseif d:IsA("BasePart") then d.Anchored, d.CanCollide, d.CanQuery, d.CanTouch = true, false, false, false end end
		n:ScaleTo(o:GetScale() * 0.92)
		n:PivotTo(o:GetPivot())
		n.Parent = shop
		o:Destroy()
	end
	for i = 1, 6 do
		local o = shop["Rod" .. i]
		local ref, r = A.Rods[tostring(i)], A.Rods[tostring(i + 7)]
		local s = o.Main.Size.Z / ref.Main.Size.Z
		-- where the old rod's grip is: the new one is held there
		local grip = o.Main.CFrame * (CFrame.new(ref.Main.Position * s) * ref.Main.CFrame.Rotation):Inverse()
		local n = Instance.new("Model")
		n.Name = "Rod" .. i
		for _, p in r:GetChildren() do
			local q = p:Clone()
			for _, d in q:GetChildren() do d:Destroy() end
			q.Anchored, q.CanCollide, q.CanQuery, q.CanTouch = true, false, false, false
			q.Size = p.Size * s
			q.CFrame = grip * CFrame.new(p.Position * s) * p.CFrame.Rotation
			q.Parent = n
		end
		n.Parent = shop
		o:Destroy()
	end
	for _, d in shop.ShopSign:GetDescendants() do if d:IsA("TextLabel") then d.Text = "🦜 Toucan Shop" end end
	M.FixShop(shop)
	-- signs
	local W = group("Welcome")
	local arch = K.put("TropicArch", W, CFrame.new(NEW + V3(0, 2.4, 60.4)), {})
	arch:SetAttribute("LodKeep", true)
	arch.Main.DoubleSided = true
	for _, s in { -1, 1 } do K.solid(arch, V3(2.6, 14, 2.4), CFrame.new(NEW + V3(s * 8, 7, 60.4))) end
	local ws = src.WelcomeSign:Clone()
	ws.WelcomeFrame:Destroy()
	local wcf = at(-15, 45, math.rad(18), -0.3)
	local frame = K.put("TropicWelcome", ws, wcf, { Name = "WelcomeFrame" })
	ws.Board.Size = V3(8.8, 2.6, 0.2)
	ws.Board.CFrame = wcf * CFrame.new(0, 5, 0.18) * CFrame.Angles(0, PI, 0)
	ws.Board.Transparency = 1
	ws.Board:FindFirstChildWhichIsA("TextLabel", true).Text = "🦜 Toucan Tropics"
	K.solid(ws, V3(10, 8, 0.8), wcf * CFrame.new(0, 4, -0.5))
	ws.Parent = isl
	-- the waterfall in the middle
	local G = group("Garden")
	local FS, fz, fy = 0.86, -34, 9.75 -- (the pool has to lie above the grass, which is up to 10 high there)
	local fcf = CFrame.new(NEW + V3(0, fy, fz))
	local falls = K.put("TropicFalls", G, fcf, { Scale = FS })
	falls:SetAttribute("LodKeep", true)
	local function fb(x, y, z, sx, sy, sz) K.solid(falls, V3(sx, sy, sz) * FS, fcf * CFrame.new(V3(x, y, z) * FS)) end
	fb(0, 11, -3, 23, 26, 14) fb(-12, 5, -3, 16, 18, 12) fb(12, 6, -3, 15, 20, 12) fb(-18.5, 1, 1, 10, 12, 9) fb(18.5, 1, 1, 10, 10, 9) fb(-14.5, 0, 7, 7, 8, 6) fb(14.5, 0, 7, 7, 8, 6)
	-- rock below it where the hill falls away behind
	K.part(falls, "Foot", V3(40, 8, 17), CFrame.new(NEW + V3(0, 5, -36.5)), RGB(112, 122, 110), { CanCollide = true })
	for i, r in { { -20, -45, 1.2 }, { -9, -47, 1.35 }, { 2, -47.5, 1.25 }, { 12, -47, 1.35 }, { 21, -44, 1.15 }, { -22.5, -35, 1.05 }, { 22.5, -34, 1.05 } } do
		K.put(if i % 2 == 0 then "Jungle_BoulderB" else "Jungle_BoulderA", G, at(r[1], r[2], i * 1.3, -0.8), { Scale = r[3] })
	end
	for _, w in M.FALLS do
		M.Flow(falls, fcf, FS, w[1], w[2], w[3])
	end
	local snd = K.part(falls, "AmbientSound", V3(1, 1, 1), fcf * CFrame.new(0, 4, 6), nil, { Transparency = 1 })
	snd:SetAttribute("SoundName", "WaterFall")
	snd:AddTag("AmbientSound")
	local rain = K.part(G, "AmbientSound", V3(1, 1, 1), CFrame.new(NEW + V3(0, 20, 0)), nil, { Transparency = 1 })
	rain:SetAttribute("SoundName", "Rainforest")
	rain:AddTag("AmbientSound")
	-- plants: name, x, z, yaw, scale, solid radius
	local P = group("Grove")
	local function tree(name, x, z, s, r, tint, h)
		local m = K.put(name, P, at(x, z, x * 1.7 + z, -0.5), { Scale = s, Tint = tint, Solid = if r then V3(r, h or 14, r) else nil })
		return m
	end
	-- a green roof round the edge of the clearing, open over the paths and the docks
	for _, t in { { "JungleGiant", -30, -27, 0.62, 5 }, { "JungleGiantB", 33, -25, 0.6, 5 }, { "JungleFig", -31, 24, 0.62, 5 }, { "JungleTree", 31, 25, 0.85, 3 }, { "JungleTree", -40, -36, 0.8, 3 }, { "JungleTree", 26, -47, 0.8, 3 },
		{ "JungleTree", -18, -52, 0.75, 3 }, { "JunglePalm", 40, 12, 0.95, 2 }, { "JunglePalm", -40, 9, 1, 2 }, { "JunglePalm", 20, 40, 0.9, 2 }, { "JunglePalm", -30, 40, 1, 2 }, { "JunglePalm", 43, -28, 0.9, 2 }, { "JunglePalm", -46, -24, 0.85, 2 },
		{ "TropicBanana", -20, 25, 1, 2 }, { "TropicBanana", 22, 14, 0.95, 2 }, { "TropicBanana", 25, -14, 0.9, 2 }, { "TropicBanana", -34, -10, 0.9, 2 }, { "TropicBanana", 5, -55, 0.85, 2 } } do
		tree(t[1], t[2], t[3], t[4], t[5])
	end
	-- the canopy: more trees in the gaps, big ones behind the falls
	for _, t in { { "JungleGiantB", -44, -4, 0.55, 4 }, { "JungleFig", 24, -36, 0.6, 5 }, { "JungleGiant", -21, -41, 0.62, 5 }, { "JungleTree", 44, -8, 0.7, 2.6 }, { "JungleTree", -42, 22, 0.75, 3 }, { "JungleFig", 41, 25, 0.5, 4 }, { "JungleTree", -21, 38, 0.7, 2.6 }, { "JungleTree", 21, 27, 0.7, 2.6 }, { "JunglePalm", 12, 47, 0.8, 1.6 }, { "JunglePalm", -13, 38.5, 0.75, 1.6 }, { "JunglePalm", 47, 12, 0.85, 1.6 } } do
		tree(t[1], t[2], t[3], t[4], t[5])
	end
	task.wait()
	-- undergrowth over all the grass, off the paths, the plaza and the pool
	do
		local rng, spots = Random.new(77), {}
		local function clear(x, z, r)
			if (x ^ 2 + (z - 10) ^ 2) < (9.5 + r) ^ 2 or (math.abs(x) < 4.6 + r and z > 8) then return false end
			for _, l in { { V3(0, 0, 10), V3(50, 0, -6) }, { V3(0, 0, 10), V3(-52, 0, -10) } } do
				local a, d = l[1], l[2] - l[1]
				local t = math.clamp((V3(x, 0, z) - a):Dot(d) / d:Dot(d), 0, 1)
				if (V3(x, 0, z) - a - d * t).Magnitude < 5 + r then return false end
			end
			if math.abs(x) < 20 and z < -12 and z > -48 then return false end
			for _, q in spots do if (q[1] - x) ^ 2 + (q[2] - z) ^ 2 < (q[3] + r) ^ 2 then return false end end
			return true
		end
		local KINDS = { { "JungleFern", 0.62, 1.7 }, { "JungleBigLeaf", 0.62, 1.8 }, { "JungleFlowers", 0.7, 1.4 }, { "JungleHeliconia", 0.72, 1.6 }, { "JungleFern", 0.85, 2.1 }, { "JungleBush", 0.5, 2 }, { "TropicPineapple", 0.55, 1.6 }, { "JungleBigLeaf", 0.85, 2.3 } }
		local made = 0
		for i = 1, 2400 do
			if made >= 92 then break end
			local k = KINDS[made % #KINDS + 1]
			local x, z = rng:NextNumber(-50, 50), rng:NextNumber(-54, 46)
			if ground(x, z) > 4.6 and clear(x, z, k[3]) then
				made += 1
				table.insert(spots, { x, z, k[3] })
				K.put(k[1], P, at(x, z, rng:NextNumber(0, 6.28), -0.15), { Scale = k[2] * rng:NextNumber(0.85, 1.2), Shadow = false })
			end
		end
	end
	task.wait()
	local low = { { "TropicPineapple", -13, 27, 0.75 }, { "TropicPineapple", 33, 6, 0.7 }, { "TropicPineapple", -37, 33, 0.7 }, { "TropicOrchidLog", 14, 30, 0.95, 0.4 }, { "TropicOrchidLog", -28, -15, 0.85, 1.2 }, { "JungleBigLeaf", 12, 22, 0.8 }, { "JungleBigLeaf", -26, 12, 0.85 },
		{ "JungleBigLeaf", 24, -22, 0.9 }, { "JungleBigLeaf", -25, -24, 0.8 }, { "JungleBigLeaf", 37, 27, 0.8 }, { "JungleHeliconia", -10, 21, 0.8 }, { "JungleHeliconia", 28, 32, 0.85 }, { "JungleHeliconia", -34, 2, 0.8 }, { "JungleHeliconia", 18, -13, 0.75 }, { "JungleHeliconia", -23, -11, 0.75 },
		{ "JungleFern", 8, 32, 0.7 }, { "JungleFern", -22, 34, 0.75 }, { "JungleFern", 36, -14, 0.75 }, { "JungleFern", -40, 18, 0.7 }, { "JungleFern", 15, -18, 0.65 }, { "JungleFern", -16, -15, 0.65 }, { "JungleFern", 32, -38, 0.8 }, { "JungleFern", -30, -45, 0.8 }, { "JungleFern", 45, 4, 0.6 },
		{ "JungleFlowers", 9, 43, 0.8 }, { "JungleFlowers", -9, 40, 0.8 }, { "JungleFlowers", 26, 5, 0.75 }, { "JungleFlowers", -19, 12, 0.75 }, { "JungleFlowers", 37, 19, 0.8 }, { "JungleFlowers", -44, 27, 0.8 }, { "JungleFlowers", -45, -3, 0.75 }, { "JungleFlowers", 40, -20, 0.8 }, { "JungleFlowers", 15, -53, 0.8 },
		{ "JungleBush", 27, 19, 0.6 }, { "JungleBush", -27, 30, 0.65 }, { "JungleBush", 38, -36, 0.65 }, { "JungleBush", -36, -40, 0.65 }, { "JungleBush", -46, 14, 0.55 }, { "JunglePitcher", -36, -20, 0.8 }, { "JunglePitcher", 30, 12, 0.8 } }
	for _, l in low do
		K.put(l[1], P, at(l[2], l[3], l[5] or l[2] * 2.3 + l[3], -0.15), { Scale = l[4], Shadow = l[4] > 0.8 })
	end
	task.wait()
	-- lamps with fireflies
	for _, l in { { 6.5, 24, -PI / 2 }, { -6.5, 34, PI / 2 }, { 14, 2, PI }, { -15, 13, 0 }, { 33, -9, 0 }, { -33, -12, 0 }, { 5.6, 44, -PI / 2 } } do
		local m = K.put("TropicLamp", G, at(l[1], l[2], l[3], -0.1), { Shadow = false, Solid = V3(0.8, 9, 0.8) })
		m.Main.CastShadow = true
		m.Glow.Color = RGB(200, 214, 150)
		local a = Instance.new("PointLight")
		a.Name, a.Brightness, a.Range, a.Color, a.Shadows, a.Enabled = "NightLight", 1, 18, RGB(214, 255, 150), false, false
		a.Parent = m.Glow
	end
	-- things to look at
	local function thing(name, x, z, yaw, s, solid, dy) return K.put(name, G, at(x, z, yaw, dy), { Scale = s, Solid = solid }) end
	thing("TropicTotem", -17, 3, math.rad(60), 0.95, V3(4.4, 13, 4.2))
	thing("TropicPerch", 10.5, 15, math.rad(-40), 1, V3(1.2, 7, 1.2))
	thing("TropicPerch", -12, -13, math.rad(50), 0.95, V3(1.2, 7, 1.2))
	thing("TropicParasol", 26, 37, 0.4, 0.9, V3(3.4, 3, 3.4))
	thing("TropicParasol", -39, 41, 1.4, 0.85, V3(3.2, 3, 3.2))
	thing("TropicHammock", 47, 21, math.rad(70), 0.9, nil, -0.2)
	thing("TropicCanoe", -24, 49, math.rad(120), 0.95, V3(3.2, 2.6, 6))
	thing("JungleIdol", 34, -3 + 20, math.rad(-120), 0.7, V3(4.6, 6, 4))
	thing("TikiTorch", 5.4, 54, 0, 0.9) thing("TikiTorch", -5.4, 54, 0, 0.9)
	-- in the water: mangroves on their roots, lily pads that bob, islets
	local S = group("Ocean")
	S:SetAttribute("Sea", true)
	local reef = src.Ocean.Reef:Clone()
	for _, d in reef:GetDescendants() do if d:GetAttribute("LodAt") then d:SetAttribute("LodAt", nil) d:SetAttribute("LodSize", nil) end end
	reef:PivotTo(reef:GetPivot() + shift)
	reef.Parent = S
	for i, t in { { "A", -56, 34, 0.9 }, { "B", -63, 25, 1 }, { "A", 47, -47, 0.95 }, { "B", 57, -40, 1 }, { "B", 36, 56, 1 }, { "A", -52, -50, 1 }, { "B", -44, -60, 0.9 }, { "A", 62, 34, 0.9 }, { "B", 69, 27, 0.9 } } do
		K.put("TropicMangrove" .. t[1], S, CFrame.new(NEW + V3(t[2], -1.2, t[3])) * CFrame.Angles(0, i * 1.9, 0), { Scale = t[4], Solid = V3(3, 12, 3) })
	end
	for i, l in { { -30, 74, 1.1 }, { 40, 78, 0.9 }, { -78, 44, 1.15 }, { 78, 52, 1 }, { -72, -48, 1 }, { 30, -78, 1.15 }, { -14, -80, 0.9 }, { 88, -52, 1 }, { -96, 14, 0.9 } } do
		local m = K.put("TropicLilies", S, CFrame.new(NEW + V3(l[1], -0.06, l[2])) * CFrame.Angles(0, i * 2.1, 0), { Scale = l[3], Shadow = false })
		for _, p in m:GetChildren() do p:SetAttribute("BobPivot", p.CFrame:PointToObjectSpace(m.WorldPivot.Position)) p:SetAttribute("BobHeight", 0.08) p:SetAttribute("BobSpeed", 0.7) CS:AddTag(p, "Bob") end
	end
	for _, l in { { "TropicIsletA", -122, -124, 1.5, 0.75 }, { "TropicIsletB", 62, -160, 1.2, 0.3 }, { "TropicIsletA", 172, -36, 1.2, -1.2 }, { "TropicIsletB", -164, 98, 1.4, 2.2 }, { "TropicIsletB", 152, 122, 1.2, -2.4 }, { "TropicIsletA", -60, -186, 1.7, 0.3 }, { "TropicIsletA", -190, -20, 1.3, 1.5 } } do
		local m = K.put(l[1], S, CFrame.new(NEW + V3(l[2], 0, l[3])) * CFrame.Angles(0, l[5], 0), { Scale = l[4], Shadow = false })
		m:SetAttribute("LodKeep", true)
		if l[1] == "TropicIsletA" then
			M.Flow(m, CFrame.new(NEW + V3(l[2], 0, l[3])) * CFrame.Angles(0, l[5], 0), l[4], M.ISLET[1], M.ISLET[2], M.ISLET[3])
		end
	end
	-- creatures
	local function flyers(kind, count, size, p)
		local q = K.part(G, "Flyers", size, CFrame.new(NEW + p), nil, { Transparency = 1 })
		q:SetAttribute("Kind", kind) q:SetAttribute("Count", count)
		CS:AddTag(q, "Flyers")
	end
	flyers("Toucan", 5, V3(120, 14, 110), V3(0, 34, 0))
	flyers("Morpho", 6, V3(70, 4, 70), V3(0, 15, 6))
	flyers("Parrot", 3, V3(140, 10, 130), V3(0, 42, -10))
	M.ClearPaths(isl)
	return #isl:GetDescendants()
end
return M
