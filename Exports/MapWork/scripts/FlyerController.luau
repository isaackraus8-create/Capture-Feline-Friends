--!strict
-- Creatures that fly round in a zone: parrots under the jungle's roof, bats in the cavern, flying saucers in the galaxy
-- (owner request 2026-12-23). Purely visual and local. Invisible parts tagged "Flyers" (ZoneDressNew places them) say where,
-- which kind and how many; the numbers are in Config.Flyers, the models in Assets.Flyers.
-- It also opens the jungle's roof of leaves (tag "Canopy") while the camera is above it, so you always see your character.
local CollectionService = game:GetService("CollectionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage.Shared.Config)
local F, C = Config.Flyers, Config.Canopy

local FlyerController = {}

type Kind = { [string]: any }
type Piece = { Part: BasePart, Offset: CFrame, Side: number, Size: Vector3 }
type Flyer = { Model: Model, Pieces: { Piece }, Scale: number, Speed: number, Flap: number, Phase: number, Offset: Vector3, Dir: Vector3, Bank: number, Glide: number, Turn: number, Shown: number }
type Area = { Part: BasePart, Kind: Kind, Flyers: { Flyer } }

local areas: { [Instance]: Area } = {}
local rng = Random.new()
local folder: Folder
local models: Instance

local function newFlyer(kind: Kind, i: number): Flyer?
	local names = kind.Models
	local source = models:FindFirstChild(names[(i - 1) % #names + 1])
	if not source then
		return nil
	end
	local model = source:Clone() :: Model
	local scale = rng:NextNumber(kind.Scale[1], kind.Scale[2])
	local pieces: { Piece } = {}
	for _, p in model:GetChildren() do
		if p:IsA("BasePart") then
			p.Anchored, p.CanCollide, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false, false
			local side = if p.Name == "WingL" then 1 elseif p.Name == "WingR" then -1 else 0
			table.insert(pieces, { Part = p, Offset = p.CFrame.Rotation + p.Position * scale, Side = side, Size = p.Size * scale })
		end
	end
	model.Parent = folder
	return {
		Model = model, Pieces = pieces, Scale = scale, Speed = rng:NextNumber(kind.Speed[1], kind.Speed[2]), Flap = rng:NextNumber(0, 6), Phase = rng:NextNumber(0, 60),
		Offset = Vector3.new(rng:NextNumber(0, 6.28), rng:NextNumber(0, 6.28), rng:NextNumber(0, 6.28)), Dir = Vector3.zAxis, Bank = 0, Glide = rng:NextNumber(0, 6), Turn = rng:NextNumber(0, 6), Shown = -1,
	}
end

local parts: { BasePart }, frames: { CFrame } = {}, {}

-- a wandering loop through the area: three slow waves that never line up
local function at(f: Flyer, area: Area, t: number): Vector3
	local h = area.Part.Size / 2
	return area.Part.Position + Vector3.new(h.X * math.sin(t + f.Offset.X), h.Y * math.sin(t * 1.63 + f.Offset.Y), h.Z * math.sin(t * 0.73 + f.Offset.Z))
end

local function fly(area: Area, dt: number, camPos: Vector3)
	local kind = area.Kind
	for _, f in area.Flyers do
		-- the same speed everywhere on the loop
		local here = at(f, area, f.Phase)
		local slope = (at(f, area, f.Phase + 0.02) - here) / 0.02
		f.Phase += math.min(f.Speed / math.max(slope.Magnitude, 4), 0.6) * dt
		local want = Vector3.new(slope.X, slope.Y * 0.6, slope.Z)
		if want.Magnitude > 0.1 then
			local before = f.Dir
			local dir = f.Dir + (want.Unit - f.Dir) * math.min(1, dt * 2.5)
			f.Dir = if dir.Magnitude > 0.05 then dir.Unit else want.Unit
			-- lean into the turn
			local turn = (before.Z * f.Dir.X - before.X * f.Dir.Z) / math.max(dt, 0.001)
			f.Bank += (math.clamp(turn * 1.6, -1, 1) - f.Bank) * math.min(1, dt * 3)
		end
		local pos = here + Vector3.new(0, math.sin(f.Phase * 9 + f.Offset.X) * kind.Bob, 0)
		local frame: CFrame
		if kind.Turn then -- a saucer keeps level and turns round itself
			f.Turn += dt * kind.Turn
			frame = CFrame.new(pos) * CFrame.Angles(math.rad(kind.Bank) * f.Dir.Z, 0, -math.rad(kind.Bank) * f.Dir.X) * CFrame.Angles(0, f.Turn, 0)
		else -- (the models look along +Z)
			frame = CFrame.lookAlong(pos, -f.Dir) * CFrame.Angles(0, 0, -math.rad(kind.Bank) * f.Bank)
		end
		local near = math.clamp((F.Far - (pos - camPos).Magnitude) / F.FadeRange, 0, 1)
		if near ~= f.Shown then
			f.Shown = near
			for _, p in f.Pieces do
				p.Part.Size = p.Size * math.max(near, 0.02)
			end
		end
		local wing = 0
		if kind.Flap then
			f.Glide += dt * 0.9
			local flapping = math.clamp((math.sin(f.Glide) + 1 - kind.Glide * 2) * 4, 0, 1)
			f.Flap += dt * kind.Flap * (0.35 + 0.65 * flapping)
			local beat = math.sin(f.Flap) * flapping + 0.22 * (1 - flapping)
			wing = math.rad(if beat > 0 then beat * kind.Up else beat * kind.Down)
		end
		for _, p in f.Pieces do
			local offset = if near < 1 then p.Offset.Rotation + p.Offset.Position * near else p.Offset
			if p.Side ~= 0 then
				local hinge = Vector3.new(p.Side * kind.Hinge[1], kind.Hinge[2], 0) * f.Scale * near
				table.insert(frames, frame * CFrame.new(hinge) * CFrame.Angles(0, 0, p.Side * wing) * CFrame.new(-hinge) * offset)
			else
				table.insert(frames, frame * offset)
			end
			table.insert(parts, p.Part)
		end
	end
end

local function clear(area: Area)
	for _, f in area.Flyers do
		f.Model:Destroy()
	end
	table.clear(area.Flyers)
end

-- the jungle's roof
local roof: { [BasePart]: boolean } = {}
local roofShown = 1

local function step(dt: number)
	local cam = workspace.CurrentCamera
	if not cam then
		return
	end
	dt = math.min(dt, 0.1)
	local camPos = cam.CFrame.Position
	table.clear(parts)
	table.clear(frames)
	for _, area in areas do
		local rel = area.Part.CFrame:PointToObjectSpace(camPos)
		local h = area.Part.Size / 2
		local away = Vector3.new(math.max(math.abs(rel.X) - h.X, 0), math.max(math.abs(rel.Y) - h.Y, 0), math.max(math.abs(rel.Z) - h.Z, 0)).Magnitude
		if away < F.Far then
			if #area.Flyers == 0 then
				for i = 1, area.Part:GetAttribute("Count") :: number or 1 do
					local f = newFlyer(area.Kind, i)
					if f then
						table.insert(area.Flyers, f)
					end
				end
			end
			fly(area, dt, camPos)
		elseif #area.Flyers > 0 then
			clear(area)
		end
	end
	if #parts > 0 then
		workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
	end
	local want = if camPos.Y > C.OpenAbove then 0 else 1
	if want ~= roofShown then
		roofShown = if want > roofShown then math.min(1, roofShown + dt / C.FadeTime) else math.max(0, roofShown - dt / C.FadeTime)
		for p in roof do
			p.LocalTransparencyModifier = 1 - roofShown
		end
	end
end

function FlyerController.Start(_all: any)
	folder = Instance.new("Folder")
	folder.Name = "Flyers"
	folder.Parent = workspace
	models = ReplicatedStorage.Assets:WaitForChild("Flyers")
	local function add(d: Instance)
		local kind = F.Kinds[d:GetAttribute("Kind") :: string]
		if d:IsA("BasePart") and d:IsDescendantOf(workspace) and kind and not areas[d] then
			areas[d] = { Part = d, Kind = kind, Flyers = {} }
		end
	end
	CollectionService:GetInstanceAddedSignal("Flyers"):Connect(add)
	CollectionService:GetInstanceRemovedSignal("Flyers"):Connect(function(d)
		local area = areas[d]
		if area then
			areas[d] = nil
			clear(area)
		end
	end)
	for _, d in CollectionService:GetTagged("Flyers") do
		add(d)
	end
	local function addRoof(d: Instance)
		if d:IsA("BasePart") then
			roof[d] = true
			d.LocalTransparencyModifier = 1 - roofShown
		end
	end
	CollectionService:GetInstanceAddedSignal("Canopy"):Connect(addRoof)
	CollectionService:GetInstanceRemovedSignal("Canopy"):Connect(function(d)
		roof[d :: BasePart] = nil
	end)
	for _, d in CollectionService:GetTagged("Canopy") do
		addRoof(d)
	end
	RunService.PreRender:Connect(step)
end

return FlyerController
