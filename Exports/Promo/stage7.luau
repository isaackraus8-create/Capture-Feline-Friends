-- stage7.luau: the stage of TikTok_OutNow (2026-12-28), a record of what was run in the playtest, in order. Not one script: paste block by block
-- with execute_luau (Server or Client as marked), with Config.Data.StoreName on a TEMP_ name. Film each S.seq with film6.py; cut with outnow.py.

---------- Server
local p=game.Players:GetPlayers()[1] or game.Players.PlayerAdded:Wait() local D=game.ServerStorage.StudioDebug local C=require(game.ReplicatedStorage.Shared.Config) local out={}
for _=1,40 do local ok,d=pcall(function() return D:Invoke("DataService","GetData",p) end) if ok and d then break end task.wait(.5) end
local d0=D:Invoke("DataService","GetData",p) assert(C.Data.StoreName=="TEMP_promo1228" and d0.Bells<1e6,"wrong store") table.insert(out,"start cats "..#d0.Cats.." bells "..d0.Bells)
local list={{"CloverKitten",12},{"ButtercupKitten",10},{"SnowballCat",12},{"MochiCat",12},{"OpalCat",13},{"FortuneCat",13},{"JellyfishCat",12},{"StardustLeopard",14},{"PebbleKitten",9},{"DaisyKitten",9},{"HoneybeeCat",12},{"KingWhiskers",14},{"StardustPegasusCat",14}}
local zoneOf={} for _,z in game.ReplicatedStorage.Assets.Cats:GetChildren() do for _,c in z:GetChildren() do zoneOf[c.Name]=z.Name end end
local cats={} for n,v in list do local def=C.CatById[v[1]] table.insert(cats,{Id="tt"..n,Type=v[1],Weight=v[2],Rarity=def.Rarity,Zone=def.Zone or zoneOf[v[1]],Equipped=true,HatchedAt=os.time(),Offset={x=math.cos(n*2.4)*(2+n*.55),z=math.sin(n*2.4)*(2+n*.55)}}) end
local function set(k,v) D:Invoke("SetData",k,p,v) end
set("Cats",cats) set("Slots",15) set("Bells",5e9) set("Gold",5e6) for _,k in {"IntroDone","TutorialDone","IslandTutorialDone","BedFullDone","IslandUnlocked","TropicsUnlocked","GroupCrateClaimed","HouseTutorialDone"} do set(k,true) end set("PendingStartBonus",0) set("WheelTier",5) set("SpeedPoints",400)
set("RodTier",7) set("RodsOwned",{["1"]=true,["4"]=true,["5"]=true,["7"]=true}) set("WeekGift",{Count=1,Last=math.floor(os.time()/86400),GotCat=false})
set("Settings",{MusicOff=true})
local R=game.ReplicatedStorage local e=Instance.new("RemoteEvent") e.Name="PromoMove" e.Parent=R
e.OnServerEvent:Connect(function(pl,cf,loose) local ch=pl.Character local r=ch and ch:FindFirstChild("HumanoidRootPart") if not r then return end r.Anchored=not loose ch:PivotTo(cf) end)
local f=Instance.new("RemoteFunction") f.Name="PromoDo" f.Parent=R f.OnServerInvoke=function(pl,s,fn,...) return D:Invoke(s,fn,...) end
_G.keepDay=true task.spawn(function() while true do task.wait(1.5) if _G.keepDay and D:Invoke("DayNightService","GetPhase")=="Night" then D:Invoke("DayNightService","Skip") end end end)
table.insert(out,"plot "..tostring(p:GetAttribute("PlotId")).." phase "..D:Invoke("DayNightService","GetPhase").." attrs "..game.HttpService:JSONEncode(p:GetAttributes()))
local L=game.ServerScriptService.Services.PenService.Source:split("\n") for i=300,350 do table.insert(out,L[i]) end
for _,z in workspace.Map.Zones:GetChildren() do table.insert(out,z.Name.." "..tostring(z:GetAttribute("StartZ")).." "..tostring(z:GetAttribute("EndZ"))) end
return table.concat(out,"\n")

---------- Client
local RS=game:GetService("RunService") local P=game.Players.LocalPlayer local Rep=game.ReplicatedStorage local V=Vector3.new
local Sh=Rep.Shared local Motion,Eyes,Skin=require(Sh.CatMotion),require(Sh.CatEyes),require(Sh.CatSkin)
local S={cats={},things={},scenes={},t=0,once={},log=""} _G.S=S
local F=Instance.new("Folder") F.Name="Promo" F.Parent=workspace S.F=F
game.UserInputService.MouseIconEnabled=false game:GetService("ProximityPromptService").Enabled=false
S.mc=workspace:FindFirstChild("MotherCatShows")
local function off(d) if d:IsA("BillboardGui") and not d.Name:find("Heart") then d.Enabled=false d:GetPropertyChangedSignal("Enabled"):Connect(function() if d.Enabled then d.Enabled=false end end) end end
for _,r in {workspace,P.PlayerGui} do for _,d in r:GetDescendants() do off(d) end r.DescendantAdded:Connect(function(d) if d:IsA("BillboardGui") then task.defer(off,d) end end) end
local function gone(a) if a.Name~="TutorialArrow3D" then return end for _,d in a:GetDescendants() do if d:IsA("Highlight") then d.Enabled=false elseif d:IsA("BasePart") then d.Transparency=1 end end end
workspace.ChildAdded:Connect(gone) for _,c in workspace:GetChildren() do gone(c) end
local rp=RaycastParams.new() rp.FilterType=Enum.RaycastFilterType.Exclude
function S.ground(x,z,from) rp.RespectCanCollide=true rp.FilterDescendantsInstances={F,P.Character} local r=workspace:Raycast(V(x,from or 12,z),V(0,-60,0),rp) return r and r.Position.Y or 0 end
function S.seg(t,a,b) return math.clamp((t-a)/(b-a),0,1) end
function S.ease(k) return k*k*(3-2*k) end
function S.lookYaw(a,b) local d=b-a return math.atan2(-d.X,-d.Z) end
function S.clear() for _,c in S.cats do c.m:Destroy() end for _,o in S.things do o:Destroy() end table.clear(S.cats) table.clear(S.things) end
function S.cat(zone,typ,x,z,yaw,scale,mut,y) local m=Rep.Assets.Cats[zone][typ]:Clone() m:ScaleTo(scale) if mut then Skin.Apply(m,typ,mut) end
 local root=m:FindFirstChild("Root") root.Anchored=true for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.CanCollide=false d.CanQuery=false d.CanTouch=false end end
 local c={m=m,root=root,scale=scale,h=m:GetAttribute("RootHeight")*scale,pos=V(x,y or S.ground(x,z),z),yaw=yaw or 0,y=0,i={State="Idle"}}
 root.CFrame=CFrame.new(c.pos) c.rig=Motion.Attach(m) c.eyes=Eyes.Attach(m) c.home={c.pos,c.yaw} m.Parent=F table.insert(S.cats,c) return c end
function S.heart(c,dx) local g=Instance.new("BillboardGui") g.Name="Heart" g.Adornee=c.root g.Size=UDim2.fromScale(c.scale*3.4,c.scale*3.4) g.StudsOffsetWorldSpace=V(dx or 0,c.scale*15,0) g.LightInfluence=0 local l=Instance.new("TextLabel") l.BackgroundTransparency=1 l.Size=UDim2.fromScale(1,1) l.TextScaled=true l.Text="❤️" l.Rotation=90 l.Parent=g g.Parent=P.PlayerGui local ti=TweenInfo.new(1.3) local T=game:GetService("TweenService") T:Create(g,ti,{StudsOffsetWorldSpace=g.StudsOffsetWorldSpace+V(0,c.scale*8,0)}):Play() T:Create(l,ti,{TextTransparency=1}):Play() task.delay(1.35,function() g:Destroy() end) end
function S.fill(at,b,r) local p=Instance.new("Part") p.Size=V(.2,.2,.2) p.Transparency=1 p.Anchored=true p.CanCollide=false p.CanQuery=false p.Position=at p.Parent=F local l=Instance.new("PointLight") l.Color=Color3.fromRGB(255,240,220) l.Brightness=b l.Range=r or 30 l.Parent=p table.insert(S.things,p) return p end
function S.at(k,t,w,f) if t>=w and not S.once[k] then S.once[k]=true f() end end
function S.srv(...) return Rep.PromoDo:InvokeServer(...) end
function S.boxes(on) for _,n in {"Boxes","BoxBeams"} do local b=workspace:FindFirstChild(n) or Rep:FindFirstChild(n) if b then b.Parent=on and workspace or Rep end end if S.mc then S.mc.Parent=on and workspace or Rep end end
-- camera turned 90 degrees; lift = how far under the middle the subject stands (share of the height)
local function cam(eye,aim,tall,lift) local C=workspace.CurrentCamera local d=(aim-eye).Magnitude local fov=2*math.atan(tall/2/d) local up=math.atan((lift or 0)*tall/d) local cf=CFrame.lookAt(eye,aim)*CFrame.Angles(up,0,0)*CFrame.Angles(0,0,math.pi/2) C.CameraType=Enum.CameraType.Scriptable C.CFrame=cf C.FieldOfView=math.deg(2*math.atan(math.tan(fov/2)*812/1340)) C.Focus=cf*CFrame.new(0,0,-20) end
-- tk: the game's own camera, only turned
local set,real,rf
local function turn() local k=S.tall if not k then return end local C=workspace.CurrentCamera if set and C.CFrame==set then return end real,rf=C.CFrame,C.FieldOfView local h=math.tan(math.rad(rf/2))*k C.CFrame=real*CFrame.Angles(math.atan(2*h*(S.tl or 0)),0,0)*CFrame.Angles(0,0,math.pi/2) C.FieldOfView=math.deg(2*math.atan(h*812/1340)) set=C.CFrame end
RS:BindToRenderStep("PromoBack",-5,function() if set and real then local C=workspace.CurrentCamera C.CFrame=real C.FieldOfView=rf end set=nil end)
RS:BindToRenderStep("PromoTall",Enum.RenderPriority.Last.Value+9,turn)
function S.late() if S.lc then S.lc:Disconnect() end S.lc=RS.RenderStepped:Connect(turn) end
RS:BindToRenderStep("PromoCam",Enum.RenderPriority.Last.Value+5,function(dt)
 for _,g in P.PlayerGui:GetChildren() do if g:IsA("ScreenGui") and g.Enabled and g.Name~="Logo" then g.Enabled=false end end pcall(function() game.StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end)
 local sc=S.now if not sc then return end
 if P.Character and not sc.tk then for _,d in P.Character:GetDescendants() do if d:IsA("BasePart") or d:IsA("Decal") then d.LocalTransparencyModifier=sc.body and 0 or 1 elseif d:IsA("ParticleEmitter") or d:IsA("Light") or d:IsA("Trail") or d:IsA("Beam") then d.Enabled=false end end end
 S.t+=dt for _,c in S.cats do c.i={State="Idle"} c.mood=nil c.shut=false c.y=0 c.yaw=c.home[2] end
 if sc.step then local ok,e=pcall(sc.step,S.state,S.t,dt) if not ok then S.err=e end end
 for _,c in S.cats do c.i.Mood=c.eyes.Mood c.root.CFrame=CFrame.new(c.pos+V(0,c.h+c.y,0))*CFrame.Angles(0,c.yaw,0) c.rig:Update(math.max(dt,1e-4),c.i) c.eyes:Update(dt,c.shut,false,c.mood) end
 if sc.eye then local ok,e=pcall(function() cam(sc.eye(S.state,S.t),sc.aim(S.state,S.t),type(sc.tall)=="function" and sc.tall(S.t) or sc.tall,sc.lift or .16) end) if not ok then S.err=e end end end)
local g=Instance.new("ScreenGui") g.Name="Logo" g.IgnoreGuiInset=true g.DisplayOrder=1e6 g.ResetOnSpawn=false g.Enabled=false local f=Instance.new("Frame") f.Size=UDim2.fromScale(1,1) f.BackgroundColor3=Color3.fromRGB(255,0,255) f.BorderSizePixel=0 f.Parent=g g.Parent=P.PlayerGui
function S.go(n) S.now=nil S.tall=nil S.clear() S.err=nil local sc=S.scenes[n] S.boxes(sc.boxes)
 if sc.me then for _=1,2 do Rep.PromoMove:FireServer(CFrame.new(sc.me)) task.wait(.5) pcall(function() P:RequestStreamAroundAsync(sc.me,8) end) end task.wait(1.2) end
 if sc.tk then workspace.CurrentCamera.CameraType=Enum.CameraType.Custom workspace.CurrentCamera.FieldOfView=70 end
 S.state=sc.setup and sc.setup() or {} S.t=0 table.clear(S.once) S.now=sc S.tl=sc.lift or 0 S.tall=sc.tk if sc.tk then S.late() task.delay(.6,S.late) task.delay(1.5,S.late) end end
function S.seq(list,w) S.log="" task.spawn(function() g.Enabled=true task.wait(w or 3) for _,x in list do g.Enabled=true local ok,e=pcall(S.go,x[1]) S.log..=x[1].."="..tostring(ok and "ok" or e).."; " if S.now and not S.now.tk then S.t=0 table.clear(S.once) for _,c in S.cats do c.rig:Reset() end end task.wait(.1) g.Enabled=false task.wait(x[2]) S.log..=S.err and tostring(S.err).."; " or "" g.Enabled=true task.wait(.25) end task.wait(2) g.Enabled=false end) end
-- the rush: the camera flies down the zone towards a cat that jumps for joy
S.rush={{"desert","SunnyDesert","SphinxCat",0,498},{"snow","SnowyPeaks","SnowballCat",0,955},{"lagoon","CoralLagoon","JellyfishCat",0,1305},{"crystal","CrystalGarden","OpalCat",0,1488},{"castle","CatCastle","KingWhiskers",0,2130},{"jungle","Jungle","EmeraldOcelot",0,2590},{"cavern","Cavern","BioluminescentPanther",0,2870},{"volcano","Volcanic","CinderLion",0,3400},{"sky","Sky","StardustPegasusCat",0,3900},{"galaxy","Galaxy","StardustLeopard",0,4380},{"tokyo","Tokyo","MochiCat",0,4860}}
local lit={jungle=1.1,cavern=1.6,volcano=1.4,castle=.3,tokyo=.25}
function S.mk(key,zone,typ,x,z) S.scenes["r_"..key]={T=3,lift=.17,tall=function(t) return 25-8*math.min(1,t/1.6) end,me=V(x+30,4,z-40),setup=function() local c=S.cat(zone,typ,x,z,0,.5) if lit[key] then S.fill(V(x+3,9,z-12),lit[key],34) end return {c=c,x=x,z=z,g=c.pos.Y} end,
 step=function(s,t) local c=s.c c.i={State="Sit",LookYaw=0,LookPitch=.08,TailWag=.5} c.mood="Happy" local k=(t-.45)/.62 if k>0 and k<1 then c.y=math.sin(k*math.pi)*4 c.i={State="Leap",Airborne=true} c.mood="Laugh" elseif k>=1 then c.mood="Laugh" end end,
 aim=function(s,t) return V(s.x,s.g+4.6+s.c.y*.3,s.z) end,eye=function(s,t) return V(s.x+2.5,s.g+5.5,s.z-46+15*t) end} end
for _,r in S.rush do S.mk(table.unpack(r)) end
S.scenes.open={lift=.17,tall=function(t) return 27-9*S.ease(math.min(1,t/3)) end,me=V(30,4,215),setup=function() local c=S.cat("CatMeadow","CloverKitten",0,268,0,.55) return {c=c,g=c.pos.Y} end,
 step=function(s,t) local c=s.c c.i={State="Sit",LookYaw=0,LookPitch=.08,TailWag=.5} c.mood="Happy" if t>.5 and t<2.3 then c.i.Paw=2.35+math.sin(t*9)*.3 c.mood="Laugh" end S.at("h",t,1.1,function() S.heart(c,1.5) end) S.at("h2",t,1.8,function() S.heart(c,-1.5) end) end,
 aim=function(s) return V(0,s.g+5,268) end,eye=function(s,t) return V(2.5-t*.4,s.g+5,268-44+t*4) end}
S.go("open") task.wait(1) return tostring(S.err).." plot "..tostring(workspace.Map.PlayerPlots.Plot1:GetPivot().Position)

---------- Client
local S=_G.S local V=Vector3.new local Z=S.scenes.open
Z.setup=function() local c=S.cat("CatMeadow","CloverKitten",0,250,0,.55) return {c=c,g=c.pos.Y} end Z.aim=function(s) return V(0,s.g+5,250) end Z.eye=function(s,t) return V(2.5-t*.4,s.g+5,206+t*4) end
S.seq({{"open",3.4},{"r_desert",2},{"r_snow",2},{"r_lagoon",2},{"r_crystal",2},{"r_castle",2}},7) return 1

---------- Client
local S=_G.S local V=Vector3.new
S.mk("snow","SnowyPeaks","SnowballCat",24,790)
for n,sc in S.scenes do if n:sub(1,2)=="r_" then sc.lift=.25 sc.tall=function(t) return 33-11*math.min(1,t/1.6) end sc.eye=function(s,t) return V(s.x+2.5,s.g+5.5,s.z-52+18*t) end
 sc.step=function(s,t) local c=s.c c.i={State="Sit",LookYaw=0,LookPitch=.08,TailWag=.5} c.mood=t<.42 and "Wide" or "Laugh" local k=(t-.45)/.62 if k>0 and k<1 then c.y=math.sin(k*math.pi)*4 c.i={State="Leap",Airborne=true} end end end end
local Z=S.scenes.open Z.lift=.25 Z.tall=function(t) return 34-13*S.ease(math.min(1,t/3)) end
Z.step=function(s,t) local c=s.c c.i={State="Sit",LookYaw=0,LookPitch=.08,TailWag=.5} c.mood=t<.95 and "Wide" or "Laugh" if t>.8 and t<2.7 then c.i.Paw=2.35+math.sin((t-.8)*9)*.3 end S.at("h",t,1.2,function() S.heart(c,1.5) end) S.at("h2",t,1.9,function() S.heart(c,-1.5) end) end
S.seq({{"open",3.6},{"r_desert",2},{"r_snow",2},{"r_lagoon",2},{"r_crystal",2},{"r_castle",2}},7) return 1

---------- Client
local S=_G.S local r=S.scenes.r_desert local function snow(x,z) S.mk("snow","SnowyPeaks","SnowballCat",x,z) local sc=S.scenes.r_snow sc.lift=r.lift sc.tall=r.tall sc.eye=r.eye sc.step=r.step end S.snow=snow
snow(0,745) S.go("r_snow") task.wait(1.2) S.hold=true return tostring(S.err).." clock "..game.Lighting.ClockTime.." b "..game.Lighting.Brightness.." exp "..game.Lighting.ExposureCompensation

---------- Client
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Rep=game.ReplicatedStorage local Z=S.scenes
S.snow(0,745) for n,sc in Z do if n:sub(1,2)=="r_" and not sc.w then sc.w=true local old=sc.setup sc.setup=function() local s=old() task.wait(4) return s end end end
local function box(id) return {tk=1.0,boxes=true,setup=function() S.now=nil Rep.PromoMove:FireServer(CFrame.lookAt(V(-68,5,-37),V(-90,5,-37)),true) task.wait(3) task.delay(.3,function() S.log..="open "..tostring(S.srv("HatchService","Open",P,id)).."; " end) end} end
Z.b1=box("0ba1317a-f688-42cc-b3e0-2682a0878825") Z.b2=box("67fa2689-f9ca-45f0-9e66-b9838cd53e7a") Z.b3=box("9e9c49ad-48b3-4c54-94c8-0dc6001b48a9")
S.seq({{"b1",9},{"b2",12},{"b3",20}},7) return 1

---------- Server
local p=game.Players:GetPlayers()[1] local D=game.ServerStorage.StudioDebug local out={}
D:Invoke("SetData","SpeedPoints",p,3) D:Invoke("SetData","AutoWheel",p,nil) p:SetAttribute("AutoWheelPass",false)
local function ph() return D:Invoke("DayNightService","GetPhase") end _G.keepDay=false if ph()=="Day" then D:Invoke("DayNightService","Skip") local t=os.clock() while ph()=="Day" and os.clock()-t<5 do task.wait(.1) end end D:Invoke("DayNightService","Skip") task.wait(1.5) _G.keepDay=true
local box=D:Invoke("BoxService","SpawnInZone","CatMeadow","Epic") table.insert(out,tostring(box).." "..tostring(box and box:GetPivot().Position))
local f=Instance.new("RemoteFunction") f.Name="PromoChase" f.Parent=game.ReplicatedStorage
f.OnServerInvoke=function(pl,step) if step==1 then if not box or not box.Parent or box:GetAttribute("Carried") then box=D:Invoke("BoxService","SpawnInZone","CatMeadow","Epic") end local r=pl.Character.HumanoidRootPart r.Anchored=false box:PivotTo(CFrame.new(0,box:GetPivot().Y,384)*box:GetPivot().Rotation) pl.Character:PivotTo(CFrame.new(0,4,381)) return tostring(box:GetPivot().Position) else D:Invoke("StealService","DebugSteal",pl,box) return tostring(box:GetAttribute("Carried")).." ws "..pl.Character.Humanoid.WalkSpeed end end
local w=workspace.Map.PlayerPlots.Plot1.CatWheel for _,c in w:GetDescendants() do if c.Name=="RunPoint" then table.insert(out,"run "..tostring(c.Position or c.WorldPosition)) end end
table.insert(out,ph().." speed "..tostring(p:GetAttribute("Speed"))) return table.concat(out,"\n")

---------- Client
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local Rep=game.ReplicatedStorage local RS=game:GetService("RunService")
pcall(function() require(P.PlayerScripts.PlayerModule):GetControls():Disable() end)
S.scenes.chase={body=true,boxes=true,lift=.17,tall=22,setup=function() Rep.PromoMove:FireServer(CFrame.new(0,4,370),true) task.wait(2.5) S.log..=tostring(Rep.PromoChase:InvokeServer(1)).." " task.wait(.7) S.log..=tostring(Rep.PromoChase:InvokeServer(2)).." " S.run=true task.wait(.9) end,
 step=function() end,aim=function() local q=P.Character.HumanoidRootPart.Position return V(q.X*.5,2.9,q.Z+3) end,eye=function(s,t) local q=P.Character.HumanoidRootPart.Position return V(4,6.5,q.Z-26) end}
RS:BindToRenderStep("PromoRun",Enum.RenderPriority.Character.Value+5,function() if S.run and P.Character then P.Character.Humanoid:Move(V(0,0,-1),false) if P.Character.HumanoidRootPart.Position.Z<150 then S.run=false end end end)
S.seq({{"chase",5}},4) return 1

---------- Server
local D=game.ServerStorage.StudioDebug local f=game.ReplicatedStorage.PromoChase local box
f.OnServerInvoke=function(pl,step) if step==1 then local m=workspace.MotherCats.CatMeadowMother local t=os.clock() while m:GetPivot().Position.Z<352 and os.clock()-t<45 do task.wait(.1) end if not box or not box.Parent or box:GetAttribute("Carried") then box=D:Invoke("BoxService","SpawnInZone","CatMeadow","Epic") end local z=m:GetPivot().Position.Z-24 pl.Character.HumanoidRootPart.Anchored=false box:PivotTo(CFrame.new(0,box:GetPivot().Y,z+3)*box:GetPivot().Rotation) pl.Character:PivotTo(CFrame.new(0,4,z)) return z else D:Invoke("StealService","DebugSteal",pl,box) return tostring(box:GetAttribute("Carried")).." ws "..pl.Character.Humanoid.WalkSpeed end end
return tostring(workspace.MotherCats.CatMeadowMother:GetPivot().Position)

---------- Client
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer
local c=S.scenes.chase c.eye=function() local q=P.Character.HumanoidRootPart.Position return V(15,9,q.Z-19) end c.aim=function() local q=P.Character.HumanoidRootPart.Position return V(-1,4,q.Z+6) end c.lift=.15 c.tall=25
c.step=function() for _,e in S.lane do e.LocalTransparencyModifier=1 end for _,n in {"TutorialTarget","TutorialArrow3D"} do local m=workspace:FindFirstChild(n) if m then for _,d in m:GetDescendants() do if d:IsA("BasePart") or d:IsA("Decal") then d.LocalTransparencyModifier=1 elseif d:IsA("Beam") or d:IsA("Trail") or d:IsA("Highlight") or d:IsA("SurfaceGui") or d:IsA("ParticleEmitter") then d.Enabled=false end end if m:IsA("BasePart") then m.LocalTransparencyModifier=1 end end end for _,d in workspace:GetChildren() do if d:IsA("BasePart") then d.LocalTransparencyModifier=1 end end end
S.seq({{"chase",3.2}},4) return 1

---------- Server
local D=game.ServerStorage.StudioDebug local f=game.ReplicatedStorage.PromoChase local box
f.OnServerInvoke=function(pl,step) if step==1 then if not box or not box.Parent or box:GetAttribute("Carried") then box=D:Invoke("BoxService","SpawnInZone","CatMeadow","Epic") end local z=350 pl.Character.HumanoidRootPart.Anchored=false box:PivotTo(CFrame.new(0,box:GetPivot().Y,z+3)*box:GetPivot().Rotation) pl.Character:PivotTo(CFrame.new(0,4,z)) return z else D:Invoke("StealService","DebugSteal",pl,box) return tostring(box:GetAttribute("Carried")).." ws "..pl.Character.Humanoid.WalkSpeed end end return 1

---------- Client
local S=_G.S local V=Vector3.new local P=game.Players.LocalPlayer local o={}
for _,m in S.mc:GetChildren() do if m:IsA("Model") then table.insert(o,m.Name.." s"..m:GetScale().." "..tostring(m:GetExtentsSize())) end end
local c=S.scenes.chase local su=c.setup local st=c.step c.setup=function() S.lane={} su() S.mc.Parent=game.ReplicatedStorage local m=S.mc:FindFirstChildWhichIsA("Model") local k=S.mk0 or 1 local q=S.cat("CatMeadow","Mother_CatMeadow",-3,366,0,S.mscale or .9,nil,.1) return {c=q} end
c.step=function(s,t) st() local q=P.Character.HumanoidRootPart.Position local m=s.c m.pos=V(-4+math.sin(t*2)*1.2,.1,q.Z+15-t*1.2) m.yaw=0 m.i={State="Move",Speed=33,LookYaw=0,LookPitch=.12} m.mood=nil end
S.seq({{"chase",2.6}},4) return table.concat(o,"\n")

---------- Client
local S=_G.S local V=Vector3.new local Z=S.scenes Z.chase.lift=.22 Z.chase.tall=29
Z.fin={lift=.24,tall=function(t) return 24-3*S.ease(S.seg(t,1.4,4)) end,me=V(26,3,70),setup=function() S.run=false local c=S.cat("CatMeadow","CloverKitten",0,62,math.pi,.5) return {c=c,g=c.pos.Y} end,
 step=function(s,t) local c=s.c local v=15 local z=62+v*math.min(t,1.6) c.pos=V(0,S.ground(0,z,9),z) c.i={State="Move",Speed=v,LookYaw=0,LookPitch=.05} c.mood="Wide" local k=(t-1.05)/.6 if k>0 and k<1 then c.y=math.sin(k*math.pi)*3.6 c.i={State="Leap",Airborne=true} c.mood="Laugh" elseif k>=1 then c.i={State="Sit",LookYaw=0,LookPitch=.08,TailWag=.5} c.mood="Laugh" if t>2 then c.i.Paw=2.35+math.sin((t-2)*9)*.3 end S.at("h",t,2.1,function() S.heart(c,1.5) end) S.at("h2",t,2.9,function() S.heart(c,-1.5) end) end end,
 aim=function(s,t) return V(0,s.g+4.6,62+15*math.min(t,1.6)) end,eye=function(s,t) return V(-2.5,s.g+4.5,62+15*1.6+30-4*math.min(t,1.6)) end}
S.seq({{"chase",2.6},{"fin",4.4},{"r_snow",2},{"r_jungle",2}},4) return 1
