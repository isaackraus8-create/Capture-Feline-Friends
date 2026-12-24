-- shallow things to walk through: no boxes on them, nothing else on them
local function pools(folder, off, name, list, dia)
	local out = {}
	for i, p in list do
		local m = K.put(name, folder, CFrame.new(p[1], 0, p[2]) * CFrame.Angles(0, i, 0), { Scale = p[3] })
		K.keepOut(m, V3(p[1], 0, p[2]), dia)
		table.insert(off, V3(p[1], 14, p[2]))
		table.insert(out, m)
	end
	return out
end
-- a space some creatures fly round in (FlyerController, Config.Flyers)
local function flyers(folder, kind, count, size, at)
	local q = K.part(folder, "Flyers", size, CFrame.new(at), nil, { Transparency = 1 })
	q:SetAttribute("Kind", kind)
	q:SetAttribute("Count", count)
	CS:AddTag(q, "Flyers")
end
-- a few things of the zone next door between z0 and z1, more of them toward the border (dir 1: it is at z1, -1: at z0)
local function spill(folder, off, waves, a, b, z0, z1, dir, seed, count, kinds)
	local rng, made = Random.new(seed), 0
	for _ = 1, count * 14 do
		if made >= count then break end
		local k = kinds[made % #kinds + 1]
		local u = rng:NextNumber() ^ 1.7
		local z = if dir > 0 then z1 - (z1 - z0) * u else z0 + (z1 - z0) * u
		local x = rng:NextNumber(16, 82) * (if rng:NextNumber() < 0.5 then -1 else 1)
		local ok = math.abs(x - K.pathX(waves, a, b, z)) > 11.5 + k[2] and not (math.abs(math.abs(x) - 36) < 11 + k[2] and math.abs(z - a - 6) < 11 + k[2])
		for _, t in off do ok = ok and (x - t.X) ^ 2 + (z - t.Z) ^ 2 > (k[2] + t.Y) ^ 2 end
		if ok then
			made += 1
			local m = K.put(k[1], folder, CFrame.new(x, -0.05, z) * CFrame.Angles(0, rng:NextNumber(0, 6.28), 0), { Scale = k[3] * rng:NextNumber(0.85, 1.1), Shadow = k[2] > 2.5 })
			if k[2] >= 3 then K.keepOut(m, V3(x, 0, z), k[2] * 1.7) end
			table.insert(off, V3(x, k[2], z))
		end
	end
end
-- the same into the end of the zone before, between the things that stand there already
local function creepBack(folder, zone, z0, z1, seed, count, kinds)
	local off = {}
	for _, d in workspace.Map.Decorations[zone]:GetDescendants() do
		if d:IsA("BasePart") and d.Transparency < 1 and d.Position.Z > z0 - 12 and d.Size.X < 60 and d.Size.Z < 60 and d.Position.Y - d.Size.Y / 2 < 6 and d.Size.Y > 0.6 then
			table.insert(off, V3(d.Position.X, math.max(d.Size.X, d.Size.Z) / 2, d.Position.Z))
		end
	end
	local g = workspace.Map.Zones[zone]
	spill(folder, off, 0, g:GetAttribute("StartZ"), g:GetAttribute("EndZ"), z0, z1, 1, seed, count, kinds)
end

