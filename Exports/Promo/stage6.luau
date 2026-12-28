-- Stage of the three TikToks of 2026-12-28 (cut6.py). A record of the pieces, in the order they were run with execute_luau in a playtest
-- on a TEMP_ save store (Config.Data.StoreName; set it back afterwards!). NOT one script: run piece by piece; later pieces replace scenes of earlier ones.

--==== piece 11 (Server)
local p=game.Players:GetPlayers()[1] local D=game.ServerStorage.StudioDebug local C=require(game.ReplicatedStorage.Shared.Config)
local src=game.ServerScriptService.Services.FishingService.Source local i=src:find("local function ownedSet",1,true) local out={src:sub(i,i+700)}
local list={{"CloverKitten",12},{"ButtercupKitten",10},{"SnowballCat",12},{"MochiCat",12},{"OpalCat",13},{"FortuneCat",13},{"JellyfishCat",12},{"StardustLeopard",14},{"PebbleKitten",9},{"DaisyKitten",9},{"HoneybeeCat",12},{"KingWhiskers",14},{"StardustPegasusCat",14},{"GingerbreadCat",12},{"PeppermintCat",12}}
local zoneOf={} for _,z in game.ReplicatedStorage.Assets.Cats:GetChildren() do for _,c in z:GetChildren() do zoneOf[c.Name]=z.Name end end
local cats={} for n,v in list do local def=C.CatById[v[1]] if not def then table.insert(out,"no "..v[1]) else
 local zone=def.Zone or zoneOf[v[1]] table.insert(cats,{Id="tt"..n,Type=v[1],Weight=v[2],Rarity=def.Rarity,Zone=zone,Equipped=true,HatchedAt=os.time(),Offset={x=math.cos(n*2.4)*(2+n*.55),z=math.sin(n*2.4)*(2+n*.55)}}) table.insert(out,v[1].." "..tostring(def.Rarity).." "..tostring(zone)) end end
local function set(k,v) D:Invoke("DataService","SetData",k,p,v) end
set("Cats",cats) set("Slots",15) set("Bells",5e9) set("Gold",5e6) set("IntroDone",true) set("TutorialDone",true) set("IslandTutorialDone",true) set("BedFullDone",true) set("IslandUnlocked",true) set("TropicsUnlocked",true) set("PendingStartBonus",0) set("GroupCrateClaimed",true) set("WheelTier",5) set("SpeedPoints",400) set("HouseTutorialDone",true) set("Houses",{Tiny={}}) set("House","Tiny")
set("WeekGift",{Count=1,Last=math.floor(os.time()/86400),GotCat=false})
set("Settings",{MusicOff=true})
local d=D:Invoke("DataService","GetData",p) table.insert(out,"now cats "..#d.Cats.." bells "..d.Bells) return table.concat(out,"\n")

--==== piece 13 (Server)
local p=game.Players:GetPlayers()[1] local D=game.ServerStorage.StudioDebug local C=require(game.ReplicatedStorage.Shared.Config) local out={}
assert(D:Invoke("DataService","GetData",p).Bells<1e6)
local list={{"CloverKitten",12},{"ButtercupKitten",10},{"SnowballCat",12},{"MochiCat",12},{"OpalCat",13},{"FortuneCat",13},{"JellyfishCat",12},{"StardustLeopard",14},{"PebbleKitten",9},{"DaisyKitten",9},{"HoneybeeCat",12},{"KingWhiskers",14},{"StardustPegasusCat",14},{"GingerbreadCat",12},{"PeppermintCat",12}}
local zoneOf={} for _,z in game.ReplicatedStorage.Assets.Cats:GetChildren() do for _,c in z:GetChildren() do zoneOf[c.Name]=z.Name end end
local cats={} for n,v in list do local def=C.CatById[v[1]] if not def then table.insert(out,"no "..v[1]) else
 local zone=def.Zone or zoneOf[v[1]] table.insert(cats,{Id="tt"..n,Type=v[1],Weight=v[2],Rarity=def.Rarity,Zone=zone,Equipped=true,HatchedAt=os.time(),Offset={x=math.cos(n*2.4)*(2+n*.55),z=math.sin(n*2.4)*(2+n*.55)}}) table.insert(out,v[1].." "..tostring(def.Rarity).." "..tostring(zone)) end end
local function set(k,v) D:Invoke("SetData",k,p,v) end
local fish={} for i,t in {"GoldenKoi","Clownfish","PhoenixFish","RainbowTrout","GalaxyGuppy"} do for _,f in C.Fish do if f.Id==t then table.insert(fish,{Id="tf"..i,Type=t,Rarity=f.Rarity,Weight=5,Value=100}) end end end
set("Fish",fish) set("RodTier",7) set("RodsOwned",{["1"]=true,["4"]=true,["5"]=true,["7"]=true,["9"]=true})
set("Cats",cats) set("Slots",15) set("Bells",5e9) set("Gold",5e6) set("IntroDone",true) set("TutorialDone",true) set("IslandTutorialDone",true) set("BedFullDone",true) set("IslandUnlocked",true) set("TropicsUnlocked",true) set("PendingStartBonus",0) set("GroupCrateClaimed",true) set("WheelTier",5) set("SpeedPoints",400) set("HouseTutorialDone",true) set("Houses",{Tiny={}}) set("House","Tiny")
set("WeekGift",{Count=1,Last=math.floor(os.time()/86400),GotCat=false})
local d=D:Invoke("DataService","GetData",p) table.insert(out,"now cats "..#d.Cats.." bells "..d.Bells.." fish "..#d.Fish) return table.concat(out,"\n")

--==== piece 17 (Server)
local R=game.ReplicatedStorage local D=game.ServerStorage.StudioDebug local p=game.Players:GetPlayers()[1]
local e=Instance.new("RemoteEvent") e.Name="PromoMove" e.Parent=R
e.OnServerEvent:Connect(function(pl,cf,loose) local ch=pl.Character local r=ch and ch:FindFirstChild("HumanoidRootPart") if not r then return end r.Anchored=not loose pl:SetAttribute("InHouse",cf.Y< -100 and pl:GetAttribute("PlotId") or nil) ch:PivotTo(cf) end)
local f=Instance.new("RemoteFunction") f.Name="PromoDo" f.Parent=R f.OnServerInvoke=function(pl,s,fn,...) return D:Invoke(s,fn,...) end
_G.keepDay=true task.spawn(function() while true do task.wait(2) if _G.keepDay and D:Invoke("DayNightService","GetPhase")=="Night" then D:Invoke("DayNightService","Skip") end end end)
local o={} local pl=workspace.Map.PlayerPlots.Plot1 for _,c in pl:GetChildren() do local ok,cf=pcall(function() return c:IsA("Model") and c:GetPivot().Position or c.Position end) table.insert(o,c.Name.." "..tostring(ok and cf)) end
for _,m in pl.HouseInside:GetChildren() do table.insert(o," in "..m.Name.." "..m.ClassName) end
local H=pl.HouseInside:GetPivot() for _,m in pl:GetDescendants() do if m:IsA("Model") and m:GetAttribute("K") then local q=H:PointToObjectSpace(m:GetPivot().Position) table.insert(o,string.format("F %s K%s %.1f %.1f %.1f",m.Name,tostring(m:GetAttribute("K")),q.X,q.Y,q.Z)) end end
return table.concat(o,"\n")

--==== piece 18 (Client)
local RS=game:GetService("RunService") local P=game.Players.LocalPlayer local Rep=game.ReplicatedStorage local V=Vector3.new
local Sh=Rep.Shared local Motion,Eyes,Skin=require(Sh.CatMotion),require(Sh.CatEyes),require(Sh.CatSkin)
local S={cats={},things={},scenes={},t=0,once={},names={}} _G.S=S
local F=workspace:FindFirstChild("Promo") or Instance.new("Folder") F.Name="Promo" F.Parent=workspace S.F=F
game.UserInputService.MouseIconEnabled=false game:GetService("ProximityPromptService").Enabled=false
S.mc=workspace:FindFirstChild("MotherCatShows")
local function off(d) if d:IsA("BillboardGui") and not d.Name:find("Heart") then S.names[d.Name]=(S.names[d.Name] or 0)+1 d.Enabled=false d:GetPropertyChangedSignal("Enabled"):Connect(function() if d.Enabled then d.Enabled=false end end) end end
for _,r in {workspace,P.PlayerGui} do for _,d in r:GetDescendants() do off(d) end r.DescendantAdded:Connect(function(d) if d:IsA("BillboardGui") then task.defer(off,d) end end) end
local function gone(a) if a.Name~="TutorialArrow3D" then return end for _,d in a:GetDescendants() do if d:IsA("Highlight") then d.Enabled=false elseif d:IsA("BasePart") then d.Transparency=1 end end end
workspace.ChildAdded:Connect(gone) for _,c in workspace:GetChildren() do gone(c) end
for _,s in workspace.Map.PlayerPlots:GetDescendants() do if s:IsA("SurfaceGui") and s:FindFirstChildWhichIsA("TextLabel",true) then s.Enabled=false s:GetPropertyChangedSignal("Enabled"):Connect(function() if s.Enabled then s.Enabled=false end end) end end
local rp=RaycastParams.new() rp.FilterType=Enum.RaycastFilterType.Exclude
function S.ground(x,z,from,any) rp.RespectCanCollide=not any rp.FilterDescendantsInstances={F,P.Character} local r=workspace:Raycast(V(x,from or 12,z),V(0,-60,0),rp) return r and r.Position.Y or 0 end
function S.seg(t,a,b) return math.clamp((t-a)/(b-a),0,1) end
function S.ease(k) return k*k*(3-2*k) end
function S.lookYaw(from,to) local d=to-from return math.atan2(-d.X,-d.Z) end
function S.clear() for _,c in S.cats do c.m:Destroy() end for _,o in S.things do o:Destroy() end table.clear(S.cats) table.clear(S.things) end
function S.cat(zone,typ,x,z,yaw,scale,mut,y)
 local m=Rep.Assets.Cats[zone][typ]:Clone() m:ScaleTo(scale) if mut then Skin.Apply(m,typ,mut) end
 local root=m:FindFirstChild("Root") root.Anchored=true for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.CanCollide=false d.CanQuery=false d.CanTouch=false end end
 local c={m=m,root=root,scale=scale,h=m:GetAttribute("RootHeight")*scale,pos=V(x,y or S.ground(x,z),z),yaw=yaw or 0,y=0,i={State="Idle"},calm=false}
 root.CFrame=CFrame.new(c.pos) c.rig=Motion.Attach(m) c.eyes=Eyes.Attach(m) c.home={c.pos,c.yaw} m.Parent=F table.insert(S.cats,c) pcall(function() game:GetService("ContentProvider"):PreloadAsync({m}) end) return c end
function S.face(c,p) c.yaw=S.lookYaw(c.pos,p) end
function S.hop(c,a,b,t,t0,d,high) if t<t0 or t>=t0+d then return false end local k=(t-t0)/d c.pos=a:Lerp(b,k) c.y=math.sin(k*math.pi)*high c.i.State="Leap" c.i.Airborne=true return true end
function S.part(shape,size,color,mat) local p=Instance.new("Part") if shape then p.Shape=shape end p.Size=size p.Color=color p.Material=mat or Enum.Material.SmoothPlastic p.Anchored=true p.CanCollide=false p.CanQuery=false p.CanTouch=false p.TopSurface=0 p.BottomSurface=0 p.Parent=F table.insert(S.things,p) return p end
function S.burst(at,color,size,n,speed,down,spread,life) local p=S.part(nil,spread or Vector3.one,color) p.Transparency=1 p.Position=at local e=Instance.new("ParticleEmitter") e.Texture="rbxasset://textures/particles/sparkles_main.dds" e.Color=ColorSequence.new(color) e.Size=NumberSequence.new(size,size*.3) e.Lifetime=NumberRange.new(.5,life or .9) e.Speed=NumberRange.new(speed*.5,speed) e.SpreadAngle=Vector2.new(180,180) e.Acceleration=V(0,-down,0) e.LightEmission=.3 e.Rate=0 e.Parent=p e:Emit(n) task.delay(2,function() p:Destroy() end) end
function S.heart(c,dx) local g=Instance.new("BillboardGui") g.Name="Heart" g.Adornee=c.root g.Size=UDim2.fromScale(c.scale*3.4,c.scale*3.4) g.StudsOffsetWorldSpace=V(dx or 0,c.scale*15,0) g.LightInfluence=0 local l=Instance.new("TextLabel") l.BackgroundTransparency=1 l.Size=UDim2.fromScale(1,1) l.TextScaled=true l.Text="❤️" l.Rotation=90 l.Parent=g g.Parent=P.PlayerGui local ti=TweenInfo.new(1.3,Enum.EasingStyle.Quad,Enum.EasingDirection.Out) local T=game:GetService("TweenService") T:Create(g,ti,{StudsOffsetWorldSpace=g.StudsOffsetWorldSpace+V(0,c.scale*8,0)}):Play() T:Create(l,ti,{TextTransparency=1}):Play() task.delay(1.35,function() g:Destroy() end) end
function S.fill(at,col,b,r) local p=S.part(nil,V(.2,.2,.2),Color3.new(1,1,1)) p.Transparency=1 p.Position=at local l=Instance.new("PointLight") l.Color=col or Color3.fromRGB(255,240,220) l.Brightness=b or .5 l.Range=r or 24 l.Parent=p end
function S.ring(at,s,life) local W=Color3.new(1,1,1) local p=S.part(nil,V(.05,.05,.05),W) local g=Instance.new("CylinderHandleAdornment") g.Adornee=p g.InnerRadius=s*.4 g.Radius=s*.4+.18 g.Height=.03 g.Color3=W g.Transparency=.35 g.CFrame=CFrame.Angles(math.pi/2,0,0) g.Parent=p p.Transparency=1 p.Position=at game:GetService("TweenService"):Create(g,TweenInfo.new(life),{InnerRadius=s,Radius=s+.12,Transparency=1}):Play() task.delay(life,function() p:Destroy() end) end
function S.at(key,t,when,f) if t>=when and not S.once[key] then S.once[key]=true if t<when+.3 then f() end end end
function S.boxes(on) for _,n in {"Boxes","BoxBeams"} do local b=workspace:FindFirstChild(n) or Rep:FindFirstChild(n) if b then b.Parent=on and workspace or Rep end end if S.mc then S.mc.Parent=on and workspace or Rep end end
function S.go(name,t) S.now=nil S.port=nil S.clear() local sc=S.scenes[name] S.boxes(sc.boxes)
 if sc.me then for _=1,2 do Rep.PromoMove:FireServer(CFrame.new(sc.me)) task.wait(.6) pcall(function() P:RequestStreamAroundAsync(sc.me,8) end) end task.wait(1.5) end
 S.state=sc.setup and sc.setup() or {} S.t=t or 0 S.aim=nil S.err=nil table.clear(S.once) S.now=sc task.wait(.3) return S.err or "fine" end
-- sc.eye camera place; sc.aim what it looks at; sc.tall studs high there; sc.body: the player is seen; S.port = k: the game's own camera, turned tall (k times its height)
local function step(dt)
 for _,g in P.PlayerGui:GetChildren() do if g:IsA("ScreenGui") and g.Enabled and g.Name~="Logo" then g.Enabled=false end end
 pcall(function() game.StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end)
 local C=workspace.CurrentCamera
 if S.port then S.real=C.CFrame S.fov=C.FieldOfView local h=math.tan(math.rad(S.fov/2))*S.port C.CFrame=S.real*CFrame.Angles(0,0,math.pi/2) C.FieldOfView=math.deg(2*math.atan(h*812/1340)) return end
 local sc=S.now if not sc then return end
 if P.Character then for _,d in P.Character:GetDescendants() do if d:IsA("BasePart") or d:IsA("Decal") then d.LocalTransparencyModifier=sc.body and 0 or 1 elseif d:IsA("ParticleEmitter") or d:IsA("Fire") or d:IsA("Light") or d:IsA("Sparkles") then d.Enabled=false end end end
 if S.hold then dt=0 end
 S.t+=dt if sc.T and S.t>=sc.T then S.t=0 S.aim=nil table.clear(S.once) for _,c in S.cats do c.pos,c.yaw,c.y=c.home[1],c.home[2],0 c.last=nil c.rig:Reset() end end
 for _,c in S.cats do c.i={State="Idle"} c.mood=nil c.shut=false c.y=0 c.shake=0 end
 if sc.step then local ok,e=pcall(sc.step,S.state,S.t,dt) if not ok and S.err~=e then S.err=e warn("PROMO "..tostring(e)) end end
 for _,c in S.cats do local turn=0 if c.last and dt>0 then turn=((c.yaw-c.last+math.pi)%(2*math.pi)-math.pi)/dt end c.last=c.yaw c.i.Turn=c.i.Turn or turn if c.shake>0 then c.i.Head=V(0,math.sin(S.t*30)*.35,math.sin(S.t*30)*.5)*c.shake end c.i.Mood=c.eyes.Mood
  c.root.CFrame=CFrame.new(c.pos+V(0,c.h+c.y,0))*CFrame.Angles(0,c.yaw+(c.shake>0 and math.sin(S.t*30)*.18*c.shake or 0),0) c.rig:Update(math.max(dt,1e-4),c.i) c.eyes:Update(dt,c.shut,c.calm,c.mood) end
 if sc.after then pcall(sc.after,S.state,S.t,dt) end
 local ok,e=pcall(function()
  local eye=sc.eye(S.state,S.t) local c=S.cats[1] local aim=sc.aim and sc.aim(S.state,S.t) or c.pos+V(0,c.scale*6+c.y*.6,0)
  S.aim=S.aim and S.aim:Lerp(aim,1-math.exp(-(sc.soft or 7)*dt)) or aim local d=(S.aim-eye).Magnitude local tall=type(sc.tall)=="function" and sc.tall(S.state,S.t) or sc.tall*(1-(sc.push or .1)*math.min(1,S.t/(sc.T or 8)))
  local cf=CFrame.lookAt(eye,S.aim)*CFrame.Angles(0,0,math.pi/2) C.CameraType=Enum.CameraType.Scriptable C.CFrame=cf C.FieldOfView=math.deg(2*math.atan(tall/2/d*812/1340)) C.Focus=cf*CFrame.new(0,0,-20) end)
 if not ok and S.err~=e then S.err=e warn("PROMO "..tostring(e)) end
end
if _G.promoOff then _G.promoOff() end
RS:BindToRenderStep("PromoCam",Enum.RenderPriority.Last.Value+5,step)
RS:BindToRenderStep("PromoBack",0,function() if S.port and S.real then local C=workspace.CurrentCamera C.CFrame=S.real C.FieldOfView=S.fov end end)
_G.promoOff=function() RS:UnbindFromRenderStep("PromoCam") RS:UnbindFromRenderStep("PromoBack") end
-- the run: the same framing in every zone, another cat each time, running at the camera
S.run={ -- key, assets zone, cat, x, z of the start, mutation, scale
 {"meadow","CatMeadow","CloverKitten",0,300},{"desert","SunnyDesert","SphinxCat",0,560},{"snow","SnowyPeaks","SnowballCat",0,860},{"lagoon","CoralLagoon","JellyfishCat",0,1200},{"crystal","CrystalGarden","OpalCat",0,1520},{"castle","CatCastle","KingWhiskers",0,2130},{"jungle","Jungle","EmeraldOcelot",0,2590},{"cavern","Cavern","BioluminescentPanther",0,2870},{"volcano","Volcanic","CinderLion",0,3400},{"sky","Sky","StardustPegasusCat",0,3860},{"galaxy","Galaxy","StardustLeopard",0,4360},{"tokyo","Tokyo","FortuneCat",0,4800}}
local o={} for _,z in workspace.Map.Zones:GetChildren() do table.insert(o,z.Name.." "..tostring(z:GetAttribute("StartZ")).." "..tostring(z:GetAttribute("EndZ"))) end
for _,r in S.run do local key,zone,typ,x,z=table.unpack(r)
 S.scenes["run_"..key]={T=4,tall=15,push=0,me=V(x+24,3,z-30),setup=function() local c=S.cat(zone,typ,x,z,math.pi*0,.42) return {c=c,x=x,z=z,g=c.pos.Y} end,
  step=function(s,t) local c=s.c local v=13 local z1=s.z-v*t c.pos=V(s.x,S.ground(s.x,z1,9),z1) c.yaw=0 c.i={State="Move",Speed=v,LookYaw=0,LookPitch=.05} c.mood="Happy" local k=(t-.55)/.62 if k>0 and k<1 then c.y=math.sin(k*math.pi)*3.2 c.i={State="Leap",Airborne=true} c.mood="Laugh" end end,
  aim=function(s,t) return V(s.x,s.g+3.6+s.c.y*.45,s.z-13*t) end,eye=function(s,t) return V(s.x+3.5,s.g+2.6,s.z-13*t-17) end,soft=30} end
return table.concat(o,"\n").." "..S.go("run_meadow")

--==== piece 19 (Client)
local S=_G.S local P=game.Players.LocalPlayer
local g=Instance.new("ScreenGui") g.Name="Logo" g.IgnoreGuiInset=true g.DisplayOrder=1e6 g.ResetOnSpawn=false g.Enabled=false local f=Instance.new("Frame") f.Size=UDim2.fromScale(1,1) f.BackgroundColor3=Color3.fromRGB(255,0,255) f.BorderSizePixel=0 f.Parent=g g.Parent=P.PlayerGui S.cover=g
function S.seq(list,wait0) task.spawn(function() g.Enabled=true task.wait(wait0 or 3) for _,x in list do local n,len=x[1],x[2] g.Enabled=true local ok,e=pcall(function() local r=S.go(n) S.log=(S.log or "")..n.."="..tostring(r).."; " end) if not ok then S.log=(S.log or "")..n.." ERR "..tostring(e).."; " end
 S.t=0 S.aim=nil table.clear(S.once) for _,c in S.cats do c.pos,c.yaw=c.home[1],c.home[2] c.rig:Reset() end task.wait(.1) g.Enabled=false task.wait(len) g.Enabled=true task.wait(.25) end task.wait(2) g.Enabled=false end) end
local l={} for _,r in S.run do table.insert(l,{"run_"..r[1],2.4}) end S.seq(l,6) return #l

--==== piece 20 (Client)
local S=_G.S local V=Vector3.new
local fix={meadow={0,378},desert={0,498},snow={0,955},lagoon={0,1305},crystal={0,1484}} local lit={jungle={1.1,30},cavern={1.6,32},volcano={1.4,32},castle={.3,26},tokyo={.25,24}}
for _,r in S.run do local f=fix[r[1]] if f then r[4],r[5]=f[1],f[2] end local key,zone,typ,x,z=table.unpack(r)
 S.scenes["run_"..key]={T=9,tall=15.5,push=0,soft=30,me=V(x+24,3,z-30),setup=function() local c=S.cat(zone,typ,x,z,0,.42) local l=lit[key] local s={c=c,x=x,z=z,g=c.pos.Y} if l then S.fill(V(x+2,8,z),nil,l[1],l[2]) s.l=S.things[#S.things] end return s end,
  step=function(s,t) local c=s.c local v=13 local z1=s.z-v*t c.pos=V(s.x,S.ground(s.x,z1,9),z1) c.yaw=0 c.i={State="Move",Speed=v,LookYaw=0,LookPitch=.05} c.mood="Happy" for _,a in {.86,2.26} do local k=(t-a)/.66+.5 if k>0 and k<1 then c.y=math.sin(k*math.pi)*3.4 c.i={State="Leap",Airborne=true} c.mood="Laugh" end end if s.l then s.l.Position=V(s.x+3,s.g+7,z1-11) end end,
  aim=function(s,t) return V(s.x,s.g+4+s.c.y*.4,s.z-13*t) end,eye=function(s,t) return V(s.x+3.5,s.g+2.6,s.z-13*t-17) end} end
S.log="" S.seq({{"run_meadow",2.5},{"run_desert",2.5},{"run_snow",2.5},{"run_lagoon",2.5},{"run_crystal",2.5},{"run_castle",2.5}},6) return 1

--==== piece 21 (Client)
local S=_G.S S.seq({{"run_jungle",2.5},{"run_cavern",2.5},{"run_volcano",2.5},{"run_sky",2.5},{"run_galaxy",2.5},{"run_tokyo",2.5}},6) return S.log

--==== piece 22 (Server)
local D=game.ServerStorage.StudioDebug local function ph() return D:Invoke("DayNightService","GetPhase") end
if ph()=="Day" then D:Invoke("DayNightService","Skip") local t=os.clock() while ph()=="Day" and os.clock()-t<5 do task.wait(.1) end end
D:Invoke("DayNightService","Skip") task.wait(1.5) return ph()

--==== piece 23 (Client)
local S=_G.S local V=Vector3.new local Z=S.scenes
local function again(key,zone,typ,x,z,b) Z["run_"..key]={T=9,tall=15.5,push=0,soft=30,me=V(x+24,3,z-30),setup=function() local c=S.cat(zone,typ,x,z,0,.42) if b then S.fill(V(x+2,8,z),nil,b,28) end return {c=c,x=x,z=z,g=c.pos.Y,l=b and S.things[#S.things]} end,step=Z.run_sky.step,aim=Z.run_sky.aim,eye=Z.run_sky.eye} end
again("meadow","CatMeadow","CloverKitten",-9,322) again("meadow2","CatMeadow","CloverKitten",12,392) again("snow","SnowyPeaks","SnowballCat",0,955) again("lagoon","CoralLagoon","JellyfishCat",0,1305) again("crystal","CrystalGarden","OpalCat",0,1488) again("castle","CatCastle","KingWhiskers",0,2130)
Z.fin={T=12,tall=15.5,push=.0,soft=9,me=V(20,3,70),setup=function() local c=S.cat("CatMeadow","CloverKitten",0,62,math.pi,.42) return {c=c,g=c.pos.Y} end,
 step=function(s,t) local c=s.c local v=13 local stop=1.75 local z=62+v*math.min(t,stop) c.pos=V(0,S.ground(0,z,9),z) c.yaw=math.pi s.z=z c.mood="Happy" if t<stop then c.i={State="Move",Speed=v,LookYaw=0,LookPitch=.05} else c.i={State="Sit",LookYaw=0,LookPitch=.05,TailWag=.4,Head=V(0,0,math.sin((t-stop)*2.6)*.16)} c.mood=t<2.6 and nil or (t>3.4 and "Laugh" or "Happy") if t>4.2 then c.i.Paw=2.35+math.sin(t*8)*.3 end S.at("h",t,2.9,function() S.heart(c,1) end) S.at("h2",t,3.8,function() S.heart(c,-1.2) end) end
  local k=(t-.86)/.66+.5 if k>0 and k<1 then c.y=math.sin(k*math.pi)*3.4 c.i={State="Leap",Airborne=true} c.mood="Laugh" end end,
 aim=function(s,t) return V(0,s.g+4+s.c.y*.4+(t>2 and .8*S.ease(S.seg(t,2,3)) or 0),s.z) end,eye=function(s,t) return V(-3.5,s.g+2.6,s.z+17) end}
S.log="" S.seq({{"run_meadow",2.5},{"run_meadow2",2.5},{"run_snow",2.5},{"run_lagoon",2.5},{"run_crystal",2.5},{"run_castle",2.5},{"fin",6.5}},6)
local C=game.Players.LocalPlayer.PlayerScripts return 1

--==== piece 24 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local R=game.ReplicatedStorage
S.now=nil S.clear() S.boxes(false)
local pl=workspace.Map.PlayerPlots.Plot1 local out,ins=pl.House,pl.HouseInside local H=ins:GetPivot() S.H=H S.plot=pl
local o={} local function rel(n,p) local q=H:PointToObjectSpace(p) table.insert(o,string.format("%s %.1f %.1f %.1f",n,q.X,q.Y,q.Z)) end
local ds=out:FindFirstChild("DoorSpot",true) table.insert(o,"out door "..tostring(ds and ds.Position).." look "..tostring(ds and ds.CFrame.LookVector).." house "..tostring(out:GetPivot()))
rel("InSpot",ins.InSpot.Position) rel("DoorSpot",ins.DoorSpot.Position)
R.PromoMove:FireServer(CFrame.new(ds.Position+V(0,3,0)),true) task.wait(1)
local r=R.PromoDo:InvokeServer("HouseService","Go",P,pl,true) task.wait(7)
table.insert(o,"InHouse "..tostring(P:GetAttribute("InHouse"))) rel("me",P.Character:GetPivot().Position)
for _,m in pl:GetDescendants() do if m:IsA("Model") and m:GetAttribute("CatId") then rel(tostring(m:GetAttribute("CatType") or m.Name).." "..m:GetAttribute("CatId").." "..m:GetFullName().." s"..m:GetScale(),m:GetPivot().Position) end end
for k,v in S.names do table.insert(o,k.."x"..v) end return table.concat(o,"\n")

--==== piece 27 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local R=game.ReplicatedStorage local Z=S.scenes local H=S.H
local function h(x,y,z) return H*V(x,y,z) end S.h=h
function S.srv(s,f,...) return R.PromoDo:InvokeServer(s,f,...) end
function S.cd(...) return S.srv("HouseCatService","Do",P,...) end
function S.life(...) return S.srv("HouseLifeService","Do",P,...) end
function S.put(x,z,tx,tz) local a,b=h(x,3.25,z),h(tx,3.25,tz) R.PromoMove:FireServer(CFrame.lookAt(a,b),true) task.wait(.5) end
function S.catm(id) return S.plot.PenItems:FindFirstChild("Cat_"..id) end
local function pos(id) local m=S.catm(id) return m and m:GetPivot().Position or h(0,2,0) end S.posOf=pos
function S.reset() S.cd("Stop") S.cd("Down") S.life("Up") task.wait(.6) end
local function L(name,t) t.T=nil t.push=t.push or .06 t.soft=t.soft or 6 Z[name]=t end
L("hcall",{tall=13,setup=function() S.reset() S.put(18.5,-8,0,-8) task.wait(1) task.delay(.4,function() S.life("Call") require(P.PlayerScripts.Controllers.HouseLifeController) end) P.ClientDebug:Invoke("HouseLifeController","Call") end,aim=function() return h(10,2.6,-8) end,eye=function(s,t) return h(22.5,3.2,-8) end})
L("hpet",{body=true,tall=8.5,setup=function() S.reset() S.put(9,-6,4,-6) S.cd("Start","Pet","tt1") task.wait(3) end,aim=function() return pos("tt1")+V(0,1.3,0) end,eye=function() local c=pos("tt1") local p=P.Character:GetPivot().Position local d=((c-p)*V(1,0,1)).Unit return c+d*3+V(-d.Z,0,d.X)*8+V(0,1.6,0) end})
L("hfive",{body=true,tall=9,setup=function() S.reset() S.put(9,-6,4,-6) S.cd("Start","Trick","tt4","Shake") task.wait(2.2) end,aim=function() return pos("tt4")+V(0,1.6,0) end,eye=function() local c=pos("tt4") local p=P.Character:GetPivot().Position local d=((c-p)*V(1,0,1)).Unit return c+d*2+V(-d.Z,0,d.X)*9+V(0,1.4,0) end})
L("hbath",{body=true,tall=9.5,setup=function() S.reset() S.put(-18.5,16,-23,20) S.cd("Start","Bath","tt3",31) task.wait(9) task.spawn(function() for i=1,13 do S.cd("Scrub") task.wait(.42) end end) end,aim=function() return h(-22.6,4.6,20.3) end,eye=function(s,t) return h(-19.5+t*.1,6.6,10) end})
L("hcook",{body=true,tall=10,setup=function() S.reset() S.put(18,16.5,18,20) S.life("Snack",10,"Pancakes") end,aim=function() return h(18,5,19) end,eye=function(s,t) return h(25,6.6,13) end})
L("htree",{tall=12,setup=function() S.reset() S.put(-6,-6,-19,-21) S.cd("Start","Use","tt2","19:1") S.cd("Start","Use","tt9","19:2") task.wait(9) end,aim=function() return h(-19.5,7.6,-21) end,eye=function(s,t) return h(-10+t*.2,7.6,-9.5) end})
L("hsofa",{tall=11,setup=function() S.reset() S.put(16,0,7,-20) S.cd("Start","Use","tt6","2:1") S.cd("Start","Use","tt10","2:2") task.wait(9) end,aim=function() return h(7,3.7,-20) end,eye=function(s,t) return h(6.5+t*.15,7,-8.5) end})
L("heat",{tall=6.5,setup=function() S.reset() S.put(15,14,27,20) S.cd("Start","Use","tt14","14:1") S.cd("Start","Use","tt12","14:2") task.wait(8) end,aim=function() return h(26.4,1.5,20.6) end,eye=function(s,t) return h(20,2.8,16.5+t*.15) end})
L("hbed",{body=true,tall=12.5,setup=function() S.reset() S.put(-15,-3,-20,-10) S.cd("Start","Use","tt7","15:1") task.wait(1) S.life("Sit",15,2) task.wait(7) end,aim=function() return h(-20.5,3.4,-10) end,eye=function(s,t) return h(-10+t*.1,9,-3.5) end})
S.go=(function(go) return function(n,t) local sc=S.scenes[n] if sc.T then return go(n,t) end S.now=nil S.port=nil S.clear() S.boxes(false) S.state={} S.err=nil local r=sc.setup() if type(r)=="table" then S.state=r end S.t=0 S.aim=nil table.clear(S.once) S.now=sc return S.err or "fine" end end)(S.go)
S.log="" S.seq({{"hcall",4},{"hpet",5},{"hfive",4.5},{"hbath",6}},6) return "ok"

--==== piece 29 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local h=S.h
S.seq({{"hcook",9},{"htree",4},{"hsofa",4},{"heat",4}},5) return "ok"

--==== piece 30 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local h=S.h
Z.hcall.setup=function() S.reset() S.put(11,-8,0,-8) task.wait(1) task.delay(.25,function() P.ClientDebug:Invoke("HouseLifeController","Call") end) end
Z.hcall.eye=function(s,t) return h(23.5,5.2,-8) end Z.hcall.aim=function() return h(9,2.4,-8) end Z.hcall.tall=13.5
local function near(id,side,back,up) return function() local c=S.posOf(id) local p=P.Character:GetPivot().Position local d=((c-p)*V(1,0,1)).Unit local q=p-d*back+V(-d.Z,0,d.X)*side return V(q.X,c.Y+up,q.Z) end end
Z.hpet.setup=function() S.reset() S.put(17,-2.5,8,-2.5) S.cd("Start","Pet","tt1") task.wait(2.2) end Z.hpet.eye=near("tt1",-4,-.5,2.4) Z.hpet.tall=7
Z.hfive.setup=function() S.reset() S.put(17,-2.5,8,-2.5) S.cd("Start","Trick","tt4","Shake") task.wait(1.3) end Z.hfive.eye=near("tt4",-4.5,-1,2.2) Z.hfive.tall=8
Z.hbath.eye=function(s,t) return h(-24.2+t*.1,6.6,11.2) end Z.hbath.aim=function() return h(-22.9,4.7,20) end Z.hbath.tall=8.5
S.seq({{"hcall",4},{"hpet",4.5},{"hfive",4},{"hbath",6.5},{"hbed",4}},5) return S.log.." "..tostring(S.err)

--==== piece 31 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local h=S.h local R=game.ReplicatedStorage local RS=game:GetService("RunService")
pcall(function() RS:UnbindFromRenderStep("PromoOnly") end)
RS:BindToRenderStep("PromoOnly",Enum.RenderPriority.Last.Value+4,function() local sc=S.now local only=sc and sc.only local pen=S.plot:FindFirstChild("PenItems") if not pen or (not only and not S.hid) then return end S.hid=only~=nil
 for _,m in pen:GetChildren() do local id=m:GetAttribute("CatId") if id then local v=(only and not table.find(only,id)) and 1 or 0 for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.LocalTransparencyModifier=v elseif d:IsA("ParticleEmitter") or d:IsA("Light") then if v==1 then d.Enabled=false end end end end end end)
local function side(id,s,b,up,mix) local function pts() local c=S.posOf(id) local p=P.Character:GetPivot().Position return c,p,((c-p)*V(1,0,1)).Unit end
 return function() local c,p,d=pts() local q=p:Lerp(c,.5)+d*b+V(-d.Z,0,d.X)*s return V(q.X,c.Y+up,q.Z) end,function() local c,p,d=pts() local q=p:Lerp(c,mix or .65) return V(q.X,c.Y+1.6,q.Z) end end
Z.hpet.only={"tt1"} Z.hpet.eye,Z.hpet.aim=side("tt1",-8.5,-2,2.2,.7) Z.hpet.tall=7.6
Z.hfive.only={"tt4"} Z.hfive.eye,Z.hfive.aim=side("tt4",-9,-2,2,.6) Z.hfive.tall=8.6
Z.hbath.only={"tt3"} Z.hbath.body=false Z.hbath.eye=function(s,t) return h(-17.4,7,12.6+t*.12) end Z.hbath.aim=function() return h(-22.9,4.7,19.8) end Z.hbath.tall=7
Z.hcook.eye=function(s,t) return h(25.5,8,18.6) end Z.hcook.aim=function() return h(17.2,5.2,19.2) end Z.hcook.tall=9 local hs=Z.hcook.setup
Z.hcook.setup=function() hs() local a=h(12.6,4.55,20.6) local c=S.cat("CatMeadow","CloverKitten",a.X,a.Z,0,.19,nil,a.Y) c.yaw=S.lookYaw(a,h(18,0,19.6)) c.home[2]=c.yaw return {c=c} end
Z.hcook.step=function(s,t) local c=s.c c.yaw=c.home[2] c.i={State="Sit",LookYaw=0,LookPitch=.1+math.sin(t*3)*.05,TailWag=.4} c.mood=t%3>1.8 and "Laugh" or "Wide" end
Z.hbed.only={"tt7","tt8"} Z.hbed.body=false Z.hbed.setup=function() S.reset() S.put(-15,-3,-20,-10) S.cd("Start","Use","tt7","15:1") S.cd("Start","Use","tt8","15:2") task.wait(10) end Z.hbed.eye=function(s,t) return h(-8.5+t*.1,8,-10.2) end Z.hbed.aim=function() return h(-18.6,3.7,-10.1) end Z.hbed.tall=9
Z.hsofa.aim=function() return h(5,3.7,-19.9) end Z.hsofa.eye=function(s,t) return h(4.4+t*.15,6.4,-9.5) end Z.hsofa.tall=8.5 Z.hsofa.only={"tt6","tt10"}
S.log="" S.seq({{"hpet",4.5},{"hfive",4},{"hbath",7},{"hsofa",4}},5) return "ok"

--==== piece 32 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local h=S.h
local hv=S.plot.House:GetPivot().Position local f=V(.707,0,.707)
Z.hyard={body=false,tall=30,soft=6,setup=function() S.reset() S.put(25,-8,28,-8) S.srv("HouseService","Go",P,S.plot,false) task.wait(1.2) end,aim=function() return hv-f*8+V(0,6.5,0) end,eye=function(s,t) return hv+f*(32-t*.8)+V(0,8,0) end}
S.log="" S.seq({{"hcook",9},{"hbed",4},{"hyard",9}},5) return "ok"

--==== piece 33 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local h=S.h local R=game.ReplicatedStorage
S.srv("PetService","SetPet",P,"tt2")
local function again(key,zone,typ,x,z) Z["run_"..key]={T=9,tall=15.5,push=0,soft=30,me=V(x+24,3,z-30),setup=function() local c=S.cat(zone,typ,x,z,0,.42) return {c=c,x=x,z=z,g=c.pos.Y} end,step=Z.run_sky.step,aim=Z.run_sky.aim,eye=Z.run_sky.eye} end
again("snow2","SnowyPeaks","SnowballCat",-22,905) again("snow3","SnowyPeaks","SnowballCat",24,790)
Z.hbed.setup=function() local ds=S.plot.House:FindFirstChild("DoorSpot",true) R.PromoMove:FireServer(CFrame.new(ds.Position+V(0,3,0)),true) task.wait(1) S.srv("HouseService","Go",P,S.plot,true) task.wait(6) S.reset() S.put(-15,-3,-20,-10) S.cd("Start","Use","tt7","15:1") S.cd("Start","Use","tt10","15:2") task.wait(13.5) end Z.hbed.only={"tt7","tt10"} Z.hbed.tall=8.5
S.go=(function(go) return function(n,t) S.port=nil local sc=S.scenes[n] local r=go(n,t) if sc.port then S.now=nil if P.Character then for _,d in P.Character:GetDescendants() do if d:IsA("BasePart") or d:IsA("Decal") then d.LocalTransparencyModifier=0 end end end workspace.CurrentCamera.CameraType=Enum.CameraType.Custom S.real=nil S.port=sc.port end return r end end)(S.go)
S.log="" S.seq({{"run_snow2",2.5},{"run_snow3",2.5},{"hbed",7}},5) return "ok"

--==== piece 35 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local h=S.h local R=game.ReplicatedStorage
Z.hbed={T=30,tall=8,push=.12,setup=function() local s={k={}} for i,q in {{"CatMeadow","ButtercupKitten",-18.7,-11.9,"Paws"},{"CatMeadow","CloverKitten",-17.6,-9.9,"Paws"},{"SnowyPeaks","SnowballCat",-19,-8.1,"Paws"}} do local a=h(q[3],3.12,q[4]) local c=S.cat(q[1],q[2],a.X,a.Z,0,.24,nil,a.Y) c.yaw=S.lookYaw(a,h(-8,0,-10)) c.home[2]=c.yaw s.k[i]=c end return s end,
 me=h(-13,3.3,2),step=function(s,t) for i,c in s.k do c.yaw=c.home[2]+(i-2)*-.12 c.i={State="Sleep",Nap="Paws"} c.shut=true end local k=s.k[2] local q=math.sin(S.seg(t,1.2,2.6)*math.pi) if t<3.2 then k.i={State="Loaf",Head=V(q*.4,0,0),LookYaw=0,LookPitch=.05} k.shut=q>.3 or t>2.8 k.mood=q>.15 and "Yawn" or "Happy" end end,
 aim=function() return h(-18.3,4.2,-10) end,eye=function(s,t) return h(-9.5,6.6,-10) end,only={}}
Z.ferry={port=1.3,setup=function() S.reset() R.PromoMove:FireServer(CFrame.new(-200,4,-45),true) task.wait(2.5) S.o={P.Character:GetPivot().Position} task.delay(.3,function() P.ClientDebug:Invoke("FishingController","Sail","Island") end) end}
S.log="" S.seq({{"hbed",7},{"ferry",22}},5) return "ok"

--==== piece 38 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local R=game.ReplicatedStorage
Z.ferry={port=1.3,setup=function() local a=workspace.Map.StartArea.FishingDock.Ferry:FindFirstChild("PromptAnchor") local at=a and a.Position or V(-266,2,-92) R.PromoMove:FireServer(CFrame.new(-263,4,-103),true) task.wait(2.5) S.log=S.log..tostring(at)..tostring(P.Character:GetPivot().Position) task.delay(.3,function() P.ClientDebug:Invoke("FishingController","Sail","Island") end) end}
S.log="" S.seq({{"ferry",21}},5) return "ok"

--==== piece 40 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local R=game.ReplicatedStorage local RS=game:GetService("RunService") local seg=S.seg
-- the game's camera turned tall, whoever moved it last (S.tall = k); the plain one is put back before the next frame
local C=workspace.CurrentCamera local set,real,fov
local function turn() local k=S.tall if not k then return end C=workspace.CurrentCamera if set and C.CFrame==set then return end real,fov=C.CFrame,C.FieldOfView local h=math.tan(math.rad(fov/2))*k C.CFrame=real*CFrame.Angles(0,0,math.pi/2) C.FieldOfView=math.deg(2*math.atan(h*812/1340)) set=C.CFrame end
local function back() if set and real then C.CFrame=real C.FieldOfView=fov end set=nil end
RS:BindToRenderStep("PromoBack2",-5,back) RS:BindToRenderStep("PromoTall",Enum.RenderPriority.Last.Value+9,turn) RS.RenderStepped:Connect(turn)
S.late=function() if S.lc then S.lc:Disconnect() end S.lc=RS.RenderStepped:Connect(turn) end RS.PreAnimation:Connect(function() end)
S.go=(function(go) return function(n,t) S.tall=nil local r=go(n,t) S.port=nil S.tall=S.scenes[n].tk if S.tall then S.now=nil task.delay(.6,S.late) task.delay(1.5,S.late) end return r end end)(S.go)
local fish=R.Assets:FindFirstChild("Fish") local o={} for _,f in fish:GetChildren() do table.insert(o,f.Name) end
function S.fish(n,k) local m=fish:FindFirstChild(n):Clone() for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored=true d.CanCollide=false d.CanQuery=false d.CanTouch=false elseif d:IsA("Script") then d:Destroy() end end local _,s=m:GetBoundingBox() m:ScaleTo(m:GetScale()*k/math.max(s.X,s.Y,s.Z)) m.Parent=S.F table.insert(S.things,m) return m end
local W=Color3.fromRGB(225,250,255)
Z.fcat={T=14,tall=12,push=.12,me=V(5946,7,-2500),setup=function() local g=S.ground(5916,-2509,14,true) local c=S.cat("CatMeadow","CloverKitten",5916,-2509,math.pi/2,.4,nil,g) return {c=c,g=g,a=S.fish("Clownfish",2.6),b=S.fish("GoldenKoi",3)} end,
 step=function(s,t) local c,g=s.c,s.g local cam=V(5899,0,-2511) c.yaw=S.lookYaw(c.pos,cam) local hid=CFrame.new(5916,-60,-2509)
  local function arc(t0,d,z0,z1,x,hi) local k=(t-t0)/d if k<0 or k>1 then return end local p=V(x,-.5+math.sin(k*math.pi)*hi,z0+(z1-z0)*k) return p,k end
  local p,k=arc(.35,1.15,-2517,-2501,5910.5,9) s.a:PivotTo(p and CFrame.lookAlong(p,V(0,math.cos(k*math.pi)*9*math.pi/16,1)) or hid)
  c.i={State="Sit",LookYaw=0,LookPitch=.05,TailWag=.35} c.mood="Wide" if p then local side=(p.Z+2509)/8 c.i.LookYaw=math.clamp(side,-1,1)*.7 c.i.LookPitch=.15+.2*math.sin(k*math.pi) end
  if t>1.5 and t<1.9 then c.i={State="Crouch",Wiggle=1,TailWag=.5} end
  local kk=(t-1.8)/.95 local l=V(5912.6,g+.35,-2507.2) if kk>0 and kk<1 then local q=V(5906,-1,-2504):Lerp(l,kk)+V(0,math.sin(kk*math.pi)*9.5,0) s.b:PivotTo(CFrame.new(q)*CFrame.Angles(0,0,0)*CFrame.Angles(kk*7,0,0)) c.i={State="Sit",LookYaw=.25*(1-kk),LookPitch=.35*math.sin(kk*math.pi),TailWag=.5} elseif kk>=1 then local f=t-2.75 s.b:PivotTo(CFrame.new(l+V(0,math.abs(math.sin(f*9))*.75*math.exp(-f*.5),0))*CFrame.Angles(0,.4,math.pi/2+math.sin(f*18)*.35*math.exp(-f*.4))) c.i={State="Sit",LookYaw=-.12,LookPitch=t<3.4 and -.25 or .05,TailWag=.5} c.mood=t<3.3 and "Wide" or "Laugh" if t>3.5 then c.i.Paw=2.1+math.sin(t*9)*.35 end else s.b:PivotTo(hid) end
  S.at("s1",t,.38,function() S.burst(V(5910.5,.4,-2516.5),W,.8,40,14,30,V(1.5,.2,1.5)) S.ring(V(5910.5,.15,-2516.5),4,1.2) end) S.at("s2",t,1.46,function() S.burst(V(5910.5,.4,-2501.5),W,.8,40,14,30,V(1.5,.2,1.5)) S.ring(V(5910.5,.15,-2501.5),4,1.2) end) S.at("s3",t,1.85,function() S.burst(V(5906,.4,-2504),W,.9,55,16,30,V(1.5,.2,1.5)) S.ring(V(5906,.15,-2504),4.5,1.2) end) S.at("s4",t,2.75,function() S.burst(l,W,.6,30,9,25,V(1,.2,1)) end)
  S.at("h",t,3.5,function() S.heart(c,1) end) S.at("h2",t,4.2,function() S.heart(c,-1) end) end,
 aim=function(s,t) return V(5915,s.g+3.3,-2509) end,eye=function(s,t) return V(5897,s.g+2.4,-2511) end}
Z.fcast={body=true,tall=15,push=.05,setup=function() R.PromoMove:FireServer(CFrame.lookAt(V(5917.5,7,-2509),V(5890,7,-2509)),true) task.wait(1.5) if not P.Character:FindFirstChildOfClass("Tool") then S.log=S.log.." rod:"..tostring(P.ClientDebug:Invoke("FishingController","ToggleRod")) end task.wait(1.6) task.delay(.5,function() P.ClientDebug:Invoke("FishingController","Press") end) end,aim=function() return V(5915.5,7.6,-2509) end,eye=function(s,t) return V(5903+t*.2,6.5,-2520) end}
local function catch(id) return {tk=1.05,setup=function() R.PromoMove:FireServer(CFrame.lookAt(V(5917.5,7,-2509),V(5890,7,-2509)),true) task.wait(1) P.ClientDebug:Invoke("FishingController","StopFishing",true) task.wait(.8) if not P.Character:FindFirstChildOfClass("Tool") then P.ClientDebug:Invoke("FishingController","ToggleRod") task.wait(1.2) end task.delay(.4,function() S.log=S.log.." catch:"..tostring(P.ClientDebug:Invoke("FishingController","TestCatch",id)) end) end} end
Z.fc1=catch("PhoenixFish") Z.fc2=catch("DivinePearlfin") Z.fc3=catch("GalaxyGuppy")
Z.ferry={tk=1.0,setup=function() local home=P:GetAttribute("OnIsland") R.PromoMove:FireServer(home and CFrame.new(6006,7,-2389) or CFrame.new(-263,4,-103),true) task.wait(2) task.delay(.3,function() P.ClientDebug:Invoke("FishingController","Sail",home and "Home" or "Island") end) end}
S.log="" S.seq({{"fcat",6},{"fcast",5},{"fc1",11}},5) return table.concat(o,",")

--==== piece 41 (Client)
local S=_G.S local l=S.log.." "..tostring(S.err) S.log="" S.seq({{"fc2",13},{"ferry",9.5}},4) return l

--==== piece 43 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local R=game.ReplicatedStorage local Li=game.Lighting
local function clear() local a=Li:FindFirstChildOfClass("Atmosphere") if a then a.Density=.22 a.Haze=0 a.Glare=0 end end
local su,st=Z.fcat.setup,Z.fcat.step
Z.fcat.setup=function() task.wait(1.5) local r=workspace:Raycast(V(5915,30,-2509),V(0,-60,0)) S.log=S.log.." pier "..tostring(r and r.Position.Y).." "..tostring(r and r.Instance:GetFullName()) local c=S.cat("CatMeadow","CloverKitten",5916,-2509,math.pi/2,.4,nil,r.Position.Y) return {c=c,g=r.Position.Y,a=S.fish("Clownfish",2.6),b=S.fish("GoldenKoi",3)} end
Z.fcat.step=function(s,t) clear() st(s,t) end Z.fcat.eye=function(s,t) return V(5898,s.g+6,-2512) end Z.fcat.aim=function(s,t) return V(5915,s.g+2.6,-2509) end Z.fcat.tall=13
Z.fcast.step=function() clear() end Z.fcast.tall=14 Z.fcast.aim=function() return V(5913,7.2,-2508.4) end Z.fcast.eye=function(s,t) return V(5932-t*.2,10.5,-2502.5) end
Z.feed={tk=1.0,setup=function() local cu=S.plot.Cushion.Position R.PromoMove:FireServer(CFrame.new(cu+V(12,4,12)),true) task.wait(3) task.delay(.4,function() local ok,a,b=pcall(function() return R.Remotes.Fishing:InvokeServer("Feed",{Fish="tfx",Cat="tt1"}) end) S.log=S.log.." feed "..tostring(ok).." "..tostring(a).." "..tostring(b) end) end}
S.log="" S.seq({{"fcat",6},{"fcast",4},{"feed",12}},4) return "ok"

--==== piece 45 (Client)
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Z=S.scenes local R=game.ReplicatedStorage
R.PromoMove:FireServer(CFrame.new(5930,8,-2509),true) task.wait(3)
local xe,ge local o={} for x=5890,5920,.25 do for _,z in {-2509,-2508,-2510} do local r=workspace:Raycast(V(x,30,z),V(0,-60,0)) if r and r.Instance:IsDescendantOf(workspace.Map.FishingIsland.FishingPier) and not xe then xe,ge=x,r.Position.Y table.insert(o,r.Instance.Name) end end end
S.xe=xe local dx=xe+3-5916 local D=V(dx,0,0) S.dx=dx
local su,st,ey,ai=Z.fcat.setup,Z.fcat.step,Z.fcat.eye,Z.fcat.aim
Z.fcat.setup=function() local s=su() s.g=ge s.c.pos=V(5916,ge,-2509) s.c.home[1]=s.c.pos return s end
Z.fcat.step=function(s,t) s.c.pos=V(5916,s.g,-2509) st(s,t) end
-- everything in the scene moves with the pier's end
local sp,sb,sr=S.fish,S.burst,S.ring
Z.fcat.after=function(s,t) s.c.root.CFrame+=D for _,m in {s.a,s.b} do m:PivotTo(m:GetPivot()+D) end end
S.burst=function(at,...) return sb(S.now==Z.fcat and at+D or at,...) end S.ring=function(at,...) return sr(S.now==Z.fcat and at+D or at,...) end
Z.fcat.eye=function(s,t) return V(5897.5,s.g+5,-2511.5)+D end Z.fcat.aim=function(s,t) return V(5915,s.g+2.4,-2509)+D end
Z.fcast.setup=function() R.PromoMove:FireServer(CFrame.lookAt(V(xe+2.5,ge+4,-2509),V(xe-30,ge+4,-2509)),true) task.wait(1.5) if not P.Character:FindFirstChildOfClass("Tool") then P.ClientDebug:Invoke("FishingController","ToggleRod") end task.wait(2.5) task.delay(.4,function() P.ClientDebug:Invoke("FishingController","Press") end) end
Z.fcast.aim=function() return V(xe-1,ge+4.2,-2508.4) end Z.fcast.eye=function(s,t) return V(xe+17-t*.2,ge+8,-2502.5) end
Z.feed.setup=function() P.ClientDebug:Invoke("FishingController","StopFishing",true) R.PromoMove:FireServer(CFrame.new(-78,5,-25),true) task.wait(1) pcall(function() P:RequestStreamAroundAsync(V(-90,2,-37),6) end) task.wait(3) task.delay(.4,function() local ok,a,b=pcall(function() return R.Remotes.Fishing:InvokeServer("Feed",{Fish="tfx",Cat="tt1"}) end) S.log=S.log.." feed "..tostring(ok).." "..tostring(a).." "..tostring(b).." isl "..tostring(P:GetAttribute("OnIsland")) end) end
S.log="" S.seq({{"fcat",6},{"fcast",4},{"feed",12}},4) return tostring(xe).." "..tostring(ge).." "..table.concat(o)

--==== piece 47 (Server)
local D=game.ServerStorage.StudioDebug local p=game.Players:GetPlayers()[1] local function ph() return D:Invoke("DayNightService","GetPhase") end
if ph()=="Day" then D:Invoke("DayNightService","Skip") local t=os.clock() while ph()=="Day" and os.clock()-t<5 do task.wait(.1) end end D:Invoke("DayNightService","Skip")
local f=D:Invoke("DataService","GetData",p).Fish table.insert(f,{Id="tfy",Type="EternalPurrfish",Rarity="Eternal",Weight=8,Value=100}) D:Invoke("SetData","Fish",p,f) D:Invoke("FishingService","ForceMutation",p) task.wait(1) return ph()

--==== piece 48 (Client)
local S=_G.S local P=game.Players.LocalPlayer local V=Vector3.new local R=game.ReplicatedStorage local RS=game:GetService("RunService") S.tall=nil if S.lc then S.lc:Disconnect() end local Z=S.scenes
Z.feed={port=1.05,setup=function() workspace.CurrentCamera.CameraType=Enum.CameraType.Custom R.PromoMove:FireServer(CFrame.new(-80,5,-27),true) task.wait(1) pcall(function() P:RequestStreamAroundAsync(V(-90,2,-37),6) end) task.wait(3) task.delay(.4,function() local ok,a,b=pcall(function() return R.Remotes.Fishing:InvokeServer("Feed",{Fish="tfy",Cat="tt3"}) end) S.log=S.log.." feed "..tostring(a).." "..tostring(b) end) end}
S.log="" S.seq({{"feed",11}},5)
local src=game.ReplicatedFirst:FindFirstChild("LoadingScreen") return src and "has" or "gone"

--==== piece 50 (Server)
local D=game.ServerStorage.StudioDebug local p=game.Players:GetPlayers()[1]
local f=D:Invoke("DataService","GetData",p).Fish table.insert(f,{Id="tfz",Type="EternalPurrfish",Rarity="Eternal",Weight=8,Value=100}) D:Invoke("SetData","Fish",p,f) D:Invoke("FishingService","ForceMutation",p) return D:Invoke("DayNightService","GetPhase")

--==== piece 51 (Client)
local S=_G.S local P=game.Players.LocalPlayer local V=Vector3.new local R=game.ReplicatedStorage local Z=S.scenes
Z.feed={tk=1.1,setup=function() local C=workspace.CurrentCamera C.CameraType=Enum.CameraType.Custom C.FieldOfView=70 R.PromoMove:FireServer(CFrame.new(-80,5,-27),true) task.wait(1) C.FieldOfView=70 task.wait(2.5) task.delay(.4,function() local ok,a,b=pcall(function() return R.Remotes.Fishing:InvokeServer("Feed",{Fish="tfz",Cat="tt1"}) end) S.log=S.log.." feed "..tostring(a).." "..tostring(b) end) end}
local g=Instance.new("ScreenGui") g.Name="Logo" g.IgnoreGuiInset=true g.DisplayOrder=2e6 g.Enabled=false g.ResetOnSpawn=false local f=Instance.new("Frame") f.Size=UDim2.fromScale(1,1) f.BorderSizePixel=0 f.BackgroundColor3=Color3.new() f.Parent=g
local PL=Color3.fromRGB(92,56,130) local m=Instance.new("ImageLabel") m.BackgroundTransparency=1 m.Image="rbxassetid://132200289552849" m.AnchorPoint=Vector2.new(.5,0) m.Position=UDim2.new(.5,0,0,8) m.Size=UDim2.fromOffset(400,400) m.ScaleType=Enum.ScaleType.Fit m.Parent=f
for i,q in {{"Steal a",410,Color3.new(1,1,1)},{"Feline Friend!",585,Color3.fromRGB(255,221,112)}} do local l=Instance.new("TextLabel") l.BackgroundTransparency=1 l.Font=Enum.Font.FredokaOne l.Text=q[1] l.TextColor3=q[3] l.TextSize=100 l.Size=UDim2.fromOffset(600,110) l.AnchorPoint=Vector2.new(.5,0) l.Position=UDim2.new(.5,0,0,q[2]) l.Parent=f local st=Instance.new("UIStroke") st.Color=PL st.Thickness=9 st.LineJoinMode=Enum.LineJoinMode.Round st.Parent=l local sc=Instance.new("UIScale") sc.Scale=1.7 sc.Parent=l end
g.Parent=P.PlayerGui S.logo=g S.logoF=f
S.log="" S.seq({{"feed",11}},4)
task.delay(26,function() g.Enabled=true for i=1,12 do f.BackgroundColor3=i%2==1 and Color3.new() or Color3.new(1,1,1) task.wait(.7) end g.Enabled=false end) return "ok"

--==== piece 52 (Client)
local S=_G.S local P=game.Players.LocalPlayer local V=Vector3.new local Z=S.scenes local rgb=Color3.fromRGB local seg=S.seg
S.tall=nil if S.lc then S.lc:Disconnect() end
Z.fmut={T=30,tall=15.5,push=.08,me=V(20,3,70),setup=function() local a=S.cat("CatMeadow","ButtercupKitten",0,84,math.pi,.42) local b=S.cat("CatMeadow","ButtercupKitten",0,84,math.pi,.42,"Beach") return {a=a,b=b,g=a.pos.Y,f=S.fish("GoldenKoi",3.4)} end,
 step=function(s,t) local M=2.33 local late=t>=M for i,c in {s.a,s.b} do c.pos=V(0,(late==(i==2)) and s.g or -60,84) c.yaw=math.pi local z=V(0,0,0)
   if t<.5 then c.i={State="Crouch",Wiggle=1,TailWag=.5} c.mood="Wide" elseif t<1.75 then c.i={State="Eat",LookYaw=0} c.mood="Happy" elseif t<M then c.i={State="Crouch"} c.mood="Wide" c.shake=seg(t,1.75,M) else local k=(t-M)/.75 if k<1 then c.y=math.sin(k*math.pi)*4 c.yaw=math.pi+S.ease(k)*2*math.pi c.i={State="Leap",Airborne=true} c.mood="Laugh" else c.i={State="Sit",LookYaw=0,LookPitch=.05,TailWag=.45,Head=V(0,0,math.sin((t-3)*2.6)*.13)} c.mood="Laugh" if t>3.9 and t<7 then c.i.Paw=2.35+math.sin(t*8)*.3 c.i.Head=nil end if t>5 then c.mood="Happy" end end end end
  local k=1-seg(t,.7,1.7) s.f:PivotTo(k<=0 and CFrame.new(0,-60,84) or CFrame.new(0,s.g+.55,88.3)*CFrame.Angles(0,.25,math.pi/2+math.sin(t*22)*.12)) if k>0 and t>.8 then s.f:PivotTo(CFrame.new(0,s.g+.4-(1-k)*1.6,87.6)*CFrame.Angles(0,.25,math.pi/2)) end
  for j=0,5 do S.at("m"..j,t,.75+j*.17,function() S.burst(V(0,s.g+1,87.6),rgb(255,210,90),.5,7,7,22,V(1,.3,.6)) end) end
  S.at("pop",t,M-.03,function() for _,q in {{rgb(255,226,130),1.6},{rgb(120,225,255),1.4},{rgb(255,255,255),1.9}} do S.burst(V(0,s.g+4,84.5),q[1],q[2],46,17,8,V(3,3,2),1.2) end S.ring(V(0,s.g+.2,84),9,.8) end)
  S.at("h",t,3.5,function() S.heart(s.b,1) end) S.at("h2",t,4.4,function() S.heart(s.b,-1.2) end) end,
 aim=function(s,t) local y=0 if t>2.33 and t<3.1 then y=math.sin((t-2.33)/.75*math.pi)*1.4 end return V(0,s.g+4.8+y,84) end,eye=function(s,t) return V(-3.5,s.g+3,102) end}
S.log="" S.seq({{"fmut",8}},4) local f,g=S.logoF,S.logo f.BackgroundColor3=Color3.new()
S.logoGo=function() g.Enabled=true for i=1,24 do f.BackgroundColor3=i%2==1 and Color3.new() or Color3.new(1,1,1) task.wait(.6) end g.Enabled=false end task.delay(21,S.logoGo) return "ok"

--==== second version, 2026-12-28: a smaller rig of its own (new playtest) and the house shots hpan, hbowl, hcall2 (Client, in this order)
--==== second 1
local RS=game:GetService("RunService") local P=game.Players.LocalPlayer local Rep=game.ReplicatedStorage local V=Vector3.new
local Sh=Rep.Shared local Motion,Eyes=require(Sh.CatMotion),require(Sh.CatEyes)
local S={cats={},things={},scenes={},t=0,once={},log=""} _G.S=S
local F=Instance.new("Folder") F.Name="Promo" F.Parent=workspace S.F=F
game.UserInputService.MouseIconEnabled=false game:GetService("ProximityPromptService").Enabled=false
local function off(d) if d:IsA("BillboardGui") and not d.Name:find("Heart") then d.Enabled=false d:GetPropertyChangedSignal("Enabled"):Connect(function() if d.Enabled then d.Enabled=false end end) end end
for _,r in {workspace,P.PlayerGui} do for _,d in r:GetDescendants() do off(d) end r.DescendantAdded:Connect(function(d) if d:IsA("BillboardGui") then task.defer(off,d) end end) end
local function gone(a) if a.Name~="TutorialArrow3D" then return end for _,d in a:GetDescendants() do if d:IsA("Highlight") then d.Enabled=false elseif d:IsA("BasePart") then d.Transparency=1 end end end
workspace.ChildAdded:Connect(gone) for _,c in workspace:GetChildren() do gone(c) end
function S.seg(t,a,b) return math.clamp((t-a)/(b-a),0,1) end
function S.lookYaw(a,b) local d=b-a return math.atan2(-d.X,-d.Z) end
function S.clear() for _,c in S.cats do c.m:Destroy() end for _,o in S.things do o:Destroy() end table.clear(S.cats) table.clear(S.things) end
function S.cat(zone,typ,at,look,scale) local m=Rep.Assets.Cats[zone][typ]:Clone() m:ScaleTo(scale) local root=m:FindFirstChild("Root") root.Anchored=true for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.CanCollide=false d.CanQuery=false d.CanTouch=false end end
 local c={m=m,root=root,scale=scale,h=m:GetAttribute("RootHeight")*scale,pos=at,yaw=S.lookYaw(at,look),y=0,i={State="Idle"}} root.CFrame=CFrame.new(at) c.rig=Motion.Attach(m) c.eyes=Eyes.Attach(m) c.home={at,c.yaw} m.Parent=F table.insert(S.cats,c) return c end
function S.heart(c,dx) local g=Instance.new("BillboardGui") g.Name="Heart" g.Adornee=c.root g.Size=UDim2.fromScale(c.scale*3.4,c.scale*3.4) g.StudsOffsetWorldSpace=V(0,c.scale*15,0) g.LightInfluence=0 local l=Instance.new("TextLabel") l.BackgroundTransparency=1 l.Size=UDim2.fromScale(1,1) l.TextScaled=true l.Text="❤️" l.Rotation=90 l.Parent=g g.Parent=P.PlayerGui local ti=TweenInfo.new(1.3) local T=game:GetService("TweenService") T:Create(g,ti,{StudsOffsetWorldSpace=g.StudsOffsetWorldSpace+V(0,c.scale*8,0)}):Play() T:Create(l,ti,{TextTransparency=1}):Play() task.delay(1.35,function() g:Destroy() end) end
function S.at(k,t,when,f) if t>=when and not S.once[k] then S.once[k]=true f() end end
function S.srv(...) return Rep.PromoDo:InvokeServer(...) end
RS:BindToRenderStep("PromoCam",Enum.RenderPriority.Last.Value+5,function(dt)
 for _,g in P.PlayerGui:GetChildren() do if g:IsA("ScreenGui") and g.Enabled and g.Name~="Logo" then g.Enabled=false end end pcall(function() game.StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end)
 local sc=S.now if not sc then return end local C=workspace.CurrentCamera
 for _,pl in game.Players:GetPlayers() do if pl.Character then for _,d in pl.Character:GetDescendants() do if d:IsA("BasePart") or d:IsA("Decal") then d.LocalTransparencyModifier=1 end end end end
 local pen=S.plot:FindFirstChild("PenItems") if pen then for _,m in pen:GetChildren() do if m:GetAttribute("CatId") then for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.LocalTransparencyModifier=sc.real and 0 or 1 elseif not sc.real and (d:IsA("ParticleEmitter") or d:IsA("Light")) then d.Enabled=false end end end end end
 S.t+=dt for _,c in S.cats do c.i={State="Idle"} c.mood=nil c.shut=false c.y=0 c.yaw=c.home[2] end
 if sc.step then local ok,e=pcall(sc.step,S.state,S.t) if not ok then S.err=e end end
 for _,c in S.cats do c.i.Mood=c.eyes.Mood c.root.CFrame=CFrame.new(c.pos+V(0,c.h+c.y,0))*CFrame.Angles(0,c.yaw,0) c.rig:Update(math.max(dt,1e-4),c.i) c.eyes:Update(dt,c.shut,false,c.mood) end
 local eye,aim=sc.eye(S.t),sc.aim local d=(aim-eye).Magnitude local cf=CFrame.lookAt(eye,aim)*CFrame.Angles(0,0,math.pi/2) C.CameraType=Enum.CameraType.Scriptable C.CFrame=cf C.FieldOfView=math.deg(2*math.atan(sc.tall*(1-.06*math.min(1,S.t/8))/2/d*812/1340)) C.Focus=cf*CFrame.new(0,0,-20) end)
local g=Instance.new("ScreenGui") g.Name="Logo" g.IgnoreGuiInset=true g.DisplayOrder=1e6 g.ResetOnSpawn=false g.Enabled=false local f=Instance.new("Frame") f.Size=UDim2.fromScale(1,1) f.BackgroundColor3=Color3.fromRGB(255,0,255) f.BorderSizePixel=0 f.Parent=g g.Parent=P.PlayerGui
function S.go(n) S.now=nil S.clear() S.err=nil local sc=S.scenes[n] S.state=sc.setup and sc.setup() or {} S.t=0 table.clear(S.once) S.now=sc end
function S.seq(list,w) task.spawn(function() g.Enabled=true task.wait(w) for _,x in list do g.Enabled=true local ok,e=pcall(S.go,x[1]) S.log..=x[1].."="..tostring(ok and "ok" or e).."; " S.t=0 task.wait(.1) g.Enabled=false task.wait(x[2]) S.log..=tostring(S.err).."; " g.Enabled=true task.wait(.25) end task.wait(2) g.Enabled=false end) end
-- into the house
local pl=workspace.Map.PlayerPlots.Plot1 S.plot=pl local ds=pl:WaitForChild("House"):FindFirstChild("DoorSpot",true)
Rep.PromoMove:FireServer(CFrame.new(ds.Position+V(0,3,0)),true) task.wait(1) S.srv("HouseService","Go",P,pl,true) task.wait(7)
local H=pl.HouseInside:GetPivot() S.H=H function S.h(x,y,z) return H*V(x,y,z) end local h=S.h
function S.put(x,z,tx,tz) Rep.PromoMove:FireServer(CFrame.lookAt(h(x,3.25,z),h(tx,3.25,tz)),true) task.wait(.5) end
S.put(16,14,20,14)
local o={"in "..tostring(P:GetAttribute("InHouse"))} for _,d in Rep.Assets:GetDescendants() do if d.Name:lower():find("pancake") then table.insert(o,d:GetFullName().." "..d.ClassName.." "..tostring(d:IsA("Model") and d:GetExtentsSize())) end end
for _,m in pl:GetDescendants() do local k=m:IsA("Model") and m:GetAttribute("K") if k==14 or k==11 or k==27 then for _,d in m:GetDescendants() do if d:IsA("BasePart") then local q=H:PointToObjectSpace(d.Position) table.insert(o,string.format("K%d %s %.1f %.1f %.1f size %.1f %.1f %.1f",k,d.Name,q.X,q.Y,q.Z,d.Size.X,d.Size.Y,d.Size.Z)) end end end end
S.scenes.look1={tall=9,eye=function() return h(19,5,12) end,aim=h(26.8,1.6,20.5)} S.now=S.scenes.look1 return table.concat(o,"\n")

--==== second 2
local S=_G.S local V=Vector3.new local h=S.h local Rep=game.ReplicatedStorage local H=S.H
local function item(k) for _,m in S.plot:GetDescendants() do if m:IsA("Model") and m:GetAttribute("K")==k then return m end end end
local function hide(k,on) local m=item(k) if m then for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.LocalTransparencyModifier=on and 1 or 0 end end end end S.hide=hide
local function stand(src,x,y,z,sc,rot) local m=src:Clone() if sc then m:ScaleTo(m:GetScale()*sc) end for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.Anchored=true d.CanCollide=false d.CanQuery=false d.LocalTransparencyModifier=0 end end m:PivotTo(H*CFrame.Angles(0,rot or 0,0)) local cf,sz=m:GetBoundingBox() local low=math.huge for _,d in m:GetDescendants() do if d:IsA("BasePart") then local e=d.Size/2 local c=d.CFrame low=math.min(low,c.Position.Y-math.abs(c.RightVector.Y)*e.X-math.abs(c.UpVector.Y)*e.Y-math.abs(c.LookVector.Y)*e.Z) end end
 local want=h(x,y,z) m:PivotTo(m:GetPivot()+V(want.X-cf.X,want.Y-low,want.Z-cf.Z)) m.Parent=S.F table.insert(S.things,m) return m end
S.scenes.hpan={tall=6.6,aim=h(7,5.3,13.4),eye=function(t) return h(7.4+t*.12,6.9,5.2) end,setup=function() hide(27,true) stand(Rep.Assets.HouseFood.Pancakes,7,4,12.3,1.15)
  return {a=S.cat("CatMeadow","CloverKitten",h(5.35,4,13.7),h(6.6,4,4),.15),b=S.cat("CatMeadow","ButtercupKitten",h(8.65,4,13.7),h(7.6,4,4),.15)} end,
 step=function(s,t) s.a.i={State="Sit",TailWag=.45,LookYaw=t<1.1 and -.45 or 0,LookPitch=t<1.1 and -.25 or .05} s.a.mood=t<1.1 and "Wide" or "Laugh" s.b.i={State="Sit",TailWag=.4,LookYaw=t<1.4 and .45 or 0,LookPitch=t<1.4 and -.25 or .05} s.b.mood=t<1.4 and "Wide" or "Laugh" S.at("h",t,1.2,function() S.heart(s.a) end) S.at("h2",t,1.6,function() S.heart(s.b) end) end}
S.scenes.hbowl={tall=7.4,aim=h(20,2.1,14.6),eye=function(t) return h(20.2+t*.1,4,6) end,setup=function() stand(item(14),20,.02,13.2)
  return {a=S.cat("CatCastle","KingWhiskers",h(18.1,.05,15.3),h(18.75,0,13),.18),b=S.cat("CatMeadow","GingerbreadCat",h(21.9,.05,15.3),h(21.25,0,13),.18)} end,
 step=function(s,t) for i,c in {s.a,s.b} do local up=i==1 and 1.25 or 1.7 if t<up then c.i={State="Eat"} c.mood="Happy" else c.i={State="Sit",TailWag=.4,LookYaw=0,LookPitch=.08} c.mood="Laugh" end S.at("h"..i,t,up+.1,function() S.heart(c) end) end end}
S.go("hpan") return tostring(S.err)

--==== second 3
local S=_G.S local Z=S.scenes local h=S.h local V=Vector3.new Z.hpan.eye=function(t) return h(7.3+t*.1,7,7.3) end Z.hpan.aim=h(7,5.5,13.4)
local old=Z.hbowl.setup Z.hbowl.setup=function() local s=old() local m=S.things[1] local cf=m:GetBoundingBox() local c=V(cf.X,m:GetPivot().Y,cf.Z) m:PivotTo(CFrame.new(c)*CFrame.Angles(0,math.pi/2,0)*CFrame.new(-c)*m:GetPivot()) for i,c in {s.a,s.b} do c.pos=h(i==1 and 18.45 or 21.55,.05,15.4) c.yaw=S.lookYaw(c.pos,h(i==1 and 18.8 or 21.2,0,12)) c.home={c.pos,c.yaw} end return s end
Z.hbowl.tall=8.6 Z.hbowl.aim=h(20,2.5,14.4) Z.hbowl.eye=function(t) return h(20.2+t*.1,4.4,5.5) end S.go("hpan") return tostring(S.err)

--==== second 4
local S=_G.S local Z=S.scenes local h=S.h Z.hbowl.tall=9
Z.hpan.eye=function(t) return h(16,7.6,13.2+t*.1) end Z.hpan.aim=h(7.3,5.5,13.4) Z.hpan.tall=7
local old=Z.hpan.setup Z.hpan.setup=function() local s=old() S.things[1]:PivotTo(S.things[1]:GetPivot()+(h(8.3,0,13.4)-h(7,0,12.3))) for i,c in {s.a,s.b} do c.pos=h(6.7,4,i==1 and 15 or 11.8) c.yaw=S.lookYaw(c.pos,h(16,4,i==1 and 13.9 or 12.9)) c.home={c.pos,c.yaw} end return s end S.go("hpan") return tostring(S.err)

--==== second 5
local S=_G.S local Z=S.scenes local h=S.h local P=game.Players.LocalPlayer Z.hpan.tall=7.8
local old=Z.hpan.setup Z.hpan.setup=function() local s=old() for i,c in {s.a,s.b} do c.pos=h(6.8,4,i==1 and 14.85 or 11.95) c.home={c.pos,c.yaw} end return s end
Z.hpan.step=function(s,t) for i,c in {s.a,s.b} do local up=i==1 and 1 or 1.4 local k=S.seg(t,up,up+.25) c.i={State="Sit",TailWag=.45,LookYaw=(i==1 and .5 or -.5)*(1-k),LookPitch=-.3*(1-k)+.05} c.mood=t<up and "Wide" or "Laugh" S.at("h"..i,t,up+.15,function() S.heart(c) end) end end
Z.hcall={real=true,tall=13.5,aim=h(9,2.4,-8),eye=function() return h(23.5,5.2,-8) end,setup=function() local n=0 for _,d in workspace:GetDescendants() do if d:IsA("Model") and d.Name:lower():find("pancake") then n+=1 end end S.log..="pancakes in world "..n.."; " S.put(11,-8,0,-8) task.wait(1) task.delay(.25,function() P.ClientDebug:Invoke("HouseLifeController","Call") end) end}
S.log="" S.seq({{"hpan",4},{"hbowl",4},{"hcall",5}},5) return "ok"

--==== second 6
local S=_G.S local Z=S.scenes local h=S.h local P=game.Players.LocalPlayer
game:GetService("RunService"):BindToRenderStep("PromoFx",Enum.RenderPriority.Last.Value+6,function() for _,d in P.Character:GetDescendants() do if d:IsA("ParticleEmitter") or d:IsA("Fire") or d:IsA("Light") or d:IsA("Sparkles") or d:IsA("Beam") or d:IsA("Trail") then d.Enabled=false end end end)
local L={{"SnowyPeaks","SnowballCat",12.4,-9.8},{"CatMeadow","HoneybeeCat",12.4,-6.2},{"Tokyo","FortuneCat",8.8,-11},{"CrystalGarden","OpalCat",8.8,-8},{"CatMeadow","PeppermintCat",8.8,-5},{"CatMeadow","DaisyKitten",5.2,-9.7},{"Galaxy","StardustLeopard",5.2,-6.3}}
Z.hcall={tall=13,aim=h(9,2.6,-8),eye=function() return h(23.5,5.4,-8) end,setup=function() S.put(24,10,24,20) local s={} for i,q in L do local a=h(-6,.12,-8+(q[4]+8)*.25) local c=S.cat(q[1],q[2],a,h(23,0,-8),.19) c.a=a c.b=h(q[3],.12,q[4]) c.go=-.45+i*.24 c.d=(c.b-c.a).Magnitude/15 c.face=S.lookYaw(c.b,h(23,0,-8)) c.run=S.lookYaw(c.a,c.b) s[i]=c end return s end,
 step=function(s,t) for i,c in s do local k=S.seg(t,c.go,c.go+c.d) c.pos=c.a:Lerp(c.b,k) if k<1 then c.yaw=c.run c.i={State="Move",Speed=15,LookYaw=0} c.mood="Happy" else local q=S.seg(t,c.go+c.d,c.go+c.d+.2) c.yaw=c.run+(c.face-c.run)*q c.i={State="Sit",TailWag=.45,LookYaw=0,LookPitch=.12} c.mood=t>c.go+c.d+.35 and "Laugh" or "Happy" end end end}
S.log="" S.seq({{"hcall",5}},4) return "ok"

--==== second 7
local S=_G.S local Z=S.scenes local h=S.h for _,k in {4,25,26} do S.hide(k,true) end
local L={{"CatMeadow","HoneybeeCat",13,-8},{"SnowyPeaks","SnowballCat",10.2,-10},{"Tokyo","FortuneCat",10.2,-6},{"CrystalGarden","OpalCat",7,-11.7},{"Galaxy","StardustLeopard",7,-4.3}}
Z.hcall.tall=14.3 Z.hcall.eye=function() return h(23.5,6.2,-8) end
Z.hcall.setup=function() S.put(24,10,24,20) local s={} for i,q in L do local a=h(-5,.12,-8+(q[4]+8)*.3) local c=S.cat(q[1],q[2],a,h(23,0,-8),.19) c.a=a c.b=h(q[3],.12,q[4]) c.go=-.5+i*.3 c.d=(c.b-c.a).Magnitude/15 c.face=S.lookYaw(c.b,h(23,0,-8)) c.run=S.lookYaw(c.a,c.b) s[i]=c end return s end
S.log="" S.seq({{"hcall",5}},4) return "ok"
