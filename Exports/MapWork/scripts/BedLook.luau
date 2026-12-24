-- Dresses the six cat beds in the plush look of Exports/MapWork/beds.py (owner request 2026-12-23).
-- ServerStorage.MapModels.CatBed and BedStep are painted near-white; TINT gives every plot its own colours. The old parts (BedBase, Cushion,
-- FluffyRim balls, ears, paw print) stay as invisible colliders, because the game reads them. The new parts lie in the FluffyRim folder,
-- so PlotService.SizeBed grows them with the bed. Run in Edit: require(ServerStorage.BedLook:Clone()).Build()
local M = {}
local lib = game:GetService("ServerStorage").MapModels
local hex = Color3.fromHex
local TRIM = hex("FFF6EA")
M.TINT = { -- Rim, Shell (the foot), Cushion, Print, Paw
	{ "FF9CC8", "D978AC", "FFE6F1", "FFB0D2", "FFF4F8" }, -- pink
	{ "B8A0FF", "8E78D8", "EEE8FF", "CDBBFF", "F8F5FF" }, -- lilac
	{ "7FDDBA", "56B595", "E2FAEF", "A6EACF", "F4FFFA" }, -- mint
	{ "FFB37E", "DB8A58", "FFEEDD", "FFCBA4", "FFF9F2" }, -- peach
	{ "84C4FF", "5A9ADB", "E2F2FF", "AAD8FF", "F5FBFF" }, -- sky
	{ "FFD76A", "DDAA45", "FFF7DC", "FFE59A", "FFFDF4" }, -- butter
}
local INNER = hex("FF8DBB")

function M.Dress(plot: Model)
	local rim, base = plot:FindFirstChild("FluffyRim"), plot:FindFirstChild("BedBase")
	for _, p in rim:GetChildren() do
		if p.Name:sub(1, 5) == "Plush" then
			p:Destroy()
		end
	end
	local ends = Vector3.zero
	for _, p in plot:GetDescendants() do
		if p:IsA("BasePart") and (p.Parent == rim or p.Parent == plot and (p.Name == "BedBase" or p.Name == "Cushion" or p.Name:sub(1, 6) == "BedEar" or p.Name:sub(1, 3) == "Paw")) then
			p.Transparency, p.CastShadow = 1, false
			if p.Name == "FluffEnd" then
				ends += (p.Position - base.Position) * Vector3.new(1, 0, 1)
			end
		end
	end
	local at = CFrame.new(base.Position.X, base.Position.Y - base.Size.X / 2, base.Position.Z) * CFrame.Angles(0, math.atan2(ends.X, ends.Z), 0) -- its front (+Z) looks out of the entrance
	local t = M.TINT[plot:GetAttribute("PlotId")]
	local color = { Rim = hex(t[1]), Shell = hex(t[2]), Cushion = hex(t[3]), Print = hex(t[4]), Paw = hex(t[5]), Trim = TRIM, Inner = INNER, Step = hex(t[4]), StepTrim = TRIM }
	for _, name in { "CatBed", "BedStep" } do
		for _, p in lib[name]:GetChildren() do
			local q = p:Clone()
			q.Name = "Plush" .. p.Name
			q.CFrame = at * CFrame.new(0, 0, if name == "BedStep" then base.Size.Y / 2 else 0) * p.CFrame
			q.Color = color[p.Name]
			local solid = p.Name == "Rim" or p.Name == "Paw" -- the camera only stops at parts that are solid and visible: without this it goes through the rim
			q.Anchored, q.CanCollide, q.CanTouch, q.CanQuery = true, solid, false, solid
			q.CastShadow = solid
			q.Transparency = if name == "BedStep" then 1 else 0 -- PlotService shows the step on beds that have grown
			q.Parent = rim
		end
	end
end

function M.Build()
	for _, plot in workspace.Map.PlayerPlots:GetChildren() do
		M.Dress(plot)
	end
end

return M
