-- Film stage of the vertical TikTok promo of 2026-12-25 (cut5.py).  Run each piece in order with execute_luau on the Client of a playtest on a TEMP store, with a Tiny House on Plot1.
-- Server first: RemoteEvent ReplicatedStorage.PromoMove (cf): anchor the player's HumanoidRootPart, SetAttribute("InHouse", cf.Y < -100 and 1 or nil), PivotTo(cf).  Without clearing InHouse the house pulls the player back and the far map streams out.
-- Then _G.S.go("<scene>") and film.sh.  Always keep the TutorialArrow3D hidden (piece C): a new player's arrow shows through everything.

-- ===== piece 1 =====
-- stage5 A: engine of the vertical promo.  The camera lies on its side, so the wide Studio view films a tall 9:16 picture; cut5.py turns it upright.
local RS=game:GetService("RunService") local P=game.Players.LocalPlayer local Rep=game.ReplicatedStorage local V=Vector3.new
local Sh=Rep.Shared local Motion,Eyes,Skin=require(Sh.CatMotion),require(Sh.CatEyes),require(Sh.CatSkin)
pcall(function() RS:UnbindFromRenderStep("PromoCam") end)
local S={cats={},things={},scenes={},t=0,once={}} _G.S=S
local F=workspace:FindFirstChild("Promo") or Instance.new("Folder") F.Name="Promo" F.Parent=workspace S.F=F
game.UserInputService.MouseIconEnabled=false game:GetService("ProximityPromptService").Enabled=false
local mc=workspace:FindFirstChild("MotherCatShows") if mc then mc.Parent=Rep end
-- nothing of the game's help in the picture: labels, prompts, the tutorial's 3D arrow, edge arrows
local function off(d) if d:IsA("BillboardGui") and d.Name~="Heart" then d.Enabled=false d:GetPropertyChangedSignal("Enabled"):Connect(function() if d.Enabled then d.Enabled=false end end) end end
for _,r in {workspace,P.PlayerGui} do for _,d in r:GetDescendants() do off(d) end r.DescendantAdded:Connect(function(d) if d:IsA("BillboardGui") then task.defer(off,d) end end) end
function S.noarrow() for _,r in {workspace,workspace.CurrentCamera,P.PlayerGui} do local a=r:FindFirstChild("TutorialArrow3D",true) if a then S.arrows=(S.arrows or 0)+1 a:Destroy() end end end
for _,d in P.Character:GetDescendants() do if d:IsA("ParticleEmitter") or d:IsA("Fire") or d:IsA("Smoke") or d:IsA("Sparkles") or d:IsA("Light") or d:IsA("Beam") or d:IsA("Trail") then d.Enabled=false if d:IsA("ParticleEmitter") then d:Clear() end end end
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
function S.walk(c,a,b,t,t0,t1) if t<t0 or t>=t1 then return false end c.pos=a:Lerp(b,S.seg(t,t0,t1)) S.face(c,b+(b-a)) c.i.State="Move" c.i.Speed=(b-a).Magnitude/(t1-t0) c.y=0 return true end
function S.hop(c,a,b,t,t0,d,high) if t<t0 or t>=t0+d then return false end local k=(t-t0)/d c.pos=a:Lerp(b,k) c.y=math.sin(k*math.pi)*high c.i.State="Leap" c.i.Airborne=true return true end
function S.part(shape,size,color,mat) local p=Instance.new("Part") if shape then p.Shape=shape end p.Size=size p.Color=color p.Material=mat or Enum.Material.SmoothPlastic p.Anchored=true p.CanCollide=false p.CanQuery=false p.CanTouch=false p.TopSurface=0 p.BottomSurface=0 p.Parent=F table.insert(S.things,p) return p end
function S.yarn(w) local b=S.part(Enum.PartType.Ball,Vector3.one*w,Color3.fromRGB(240,120,170)) local r={} for i,turn in {CFrame.Angles(.5,0,.6),CFrame.Angles(-.7,0,1.9)} do local q=S.part(Enum.PartType.Cylinder,V(.17,1.05,1.05)*w,i==1 and Color3.fromRGB(255,176,208) or Color3.fromRGB(226,84,140)) r[i]={q,turn} end return function(cf) b.CFrame=cf for _,q in r do q[1].CFrame=cf*q[2] end end end
function S.fly(color,k) local z=V(.03,.55,.6)*(k or 1) local function w() local p=Instance.new("WedgePart") p.Size=z p.Color=color p.Material=Enum.Material.SmoothPlastic p.Anchored=true p.CanCollide=false p.CanQuery=false p.CastShadow=false p.Parent=F table.insert(S.things,p) return p end local L,R=w(),w()
 local o=z.Y/2+.03 local X,Y,Z=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis local la,ra=CFrame.fromMatrix(-X*o,-Y,-X,-Z),CFrame.fromMatrix(X*o,Y,X,-Z)
 return function(cf,up) L.CFrame=cf*CFrame.Angles(0,0,-up)*la R.CFrame=cf*CFrame.Angles(0,0,up)*ra end end
function S.burst(at,color,size,n,speed,down,spread,life) local p=S.part(nil,spread or Vector3.one,color) p.Transparency=1 p.Position=at local e=Instance.new("ParticleEmitter") e.Texture="rbxasset://textures/particles/sparkles_main.dds" e.Color=ColorSequence.new(color) e.Size=NumberSequence.new(size,size*.3) e.Lifetime=NumberRange.new(.5,life or .9) e.Speed=NumberRange.new(speed*.5,speed) e.SpreadAngle=Vector2.new(180,180) e.Acceleration=V(0,-down,0) e.LightEmission=.3 e.Rate=0 e.Parent=p e:Emit(n) task.delay(2,function() p:Destroy() end) end
function S.heart(c,dx) local g=Instance.new("BillboardGui") g.Name="Heart" g.Adornee=c.root g.Size=UDim2.fromScale(c.scale*3.4,c.scale*3.4) g.StudsOffsetWorldSpace=V(dx or 0,c.scale*15,0) g.LightInfluence=0 local l=Instance.new("TextLabel") l.BackgroundTransparency=1 l.Size=UDim2.fromScale(1,1) l.TextScaled=true l.Text="❤️" l.Rotation=S.turn or 90 l.Parent=g g.Parent=P.PlayerGui local ti=TweenInfo.new(1.3,Enum.EasingStyle.Quad,Enum.EasingDirection.Out) local T=game:GetService("TweenService") T:Create(g,ti,{StudsOffsetWorldSpace=g.StudsOffsetWorldSpace+V(0,c.scale*8,0)}):Play() T:Create(l,ti,{TextTransparency=1}):Play() task.delay(1.35,function() g:Destroy() end) end
function S.fill(at,col,b,r) local p=S.part(nil,V(.2,.2,.2),Color3.new(1,1,1)) p.Transparency=1 p.Position=at local l=Instance.new("PointLight") l.Color=col or Color3.fromRGB(255,240,220) l.Brightness=b or .5 l.Range=r or 24 l.Parent=p end
function S.ring(at,s,life) local W=Color3.new(1,1,1) local p=S.part(nil,V(.05,.05,.05),W) local g=Instance.new("CylinderHandleAdornment") g.Adornee=p g.InnerRadius=s*.4 g.Radius=s*.4+.18 g.Height=.03 g.Color3=W g.Transparency=.35 g.CFrame=CFrame.Angles(math.pi/2,0,0) g.Parent=p p.Transparency=1 p.Position=at game:GetService("TweenService"):Create(g,TweenInfo.new(life),{InnerRadius=s,Radius=s+.12,Transparency=1}):Play() task.delay(life,function() p:Destroy() end) end
function S.steam(at) local p=S.part(nil,V(5,.3,5),Color3.new(1,1,1)) p.Transparency=1 p.Position=at local e=Instance.new("ParticleEmitter") e.Texture="rbxasset://textures/particles/smoke_main.dds" e.Size=NumberSequence.new({NumberSequenceKeypoint.new(0,1),NumberSequenceKeypoint.new(1,3.5)}) e.Transparency=NumberSequence.new({NumberSequenceKeypoint.new(0,1),NumberSequenceKeypoint.new(.3,.8),NumberSequenceKeypoint.new(1,1)}) e.Lifetime=NumberRange.new(2,3) e.Rate=7 e.Speed=NumberRange.new(1.5,2.5) e.SpreadAngle=Vector2.new(12,12) e.LightEmission=.4 e.Parent=p end
function S.at(key,t,when,f) if t>=when and not S.once[key] then S.once[key]=true if t<when+.3 then f() end end end
local B,BB=workspace:FindFirstChild("Boxes"),workspace:FindFirstChild("BoxBeams")
function S.go(name,t) S.now=nil S.clear() S.noarrow() local sc=S.scenes[name] for _,b in {B,BB} do b.Parent=sc.boxes and workspace or Rep end
 Rep.PromoMove:FireServer(CFrame.new(sc.me)) task.wait(.6) pcall(function() P:RequestStreamAroundAsync(sc.me,8) end) task.wait(1.5) S.state=sc.setup() or {} for _,h in sc.hide or {} do for _,m in h[1]:GetDescendants() do if m.Name==h[2] and (not h[3] or (m:GetPivot().Position-h[3]).Magnitude<6) then for _,p in m:GetDescendants() do if p:IsA("BasePart") then p.LocalTransparencyModifier=1 p.CastShadow=false elseif p:IsA("Light") then p.Enabled=false end end end end end S.t=t or 0 S.aim=nil table.clear(S.once) S.now=sc return S.err or "fine" end
-- sc.eye(s,t) camera place; sc.aim(s,t) what it looks at (else the first cat); sc.tall how many studs high the picture is there
local hide=0
RS:BindToRenderStep("PromoCam",Enum.RenderPriority.Last.Value+5,function(dt)
 hide-=dt if hide<=0 then hide=.15 S.noarrow() for _,g in P.PlayerGui:GetChildren() do if g:IsA("ScreenGui") and g.Enabled then g.Enabled=false end end pcall(function() game.StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end) if P.Character then for _,d in P.Character:GetDescendants() do if d:IsA("BasePart") or d:IsA("Decal") then d.LocalTransparencyModifier=1 end end end end
 local sc=S.now if not sc then return end if S.hold then dt=0 end
 S.t+=dt if S.t>=sc.T then S.t=0 S.aim=nil table.clear(S.once) for _,c in S.cats do c.pos,c.yaw,c.y=c.home[1],c.home[2],0 c.last=nil c.rig:Reset() end end
 for _,c in S.cats do c.i={State="Idle"} c.mood=nil c.shut=false c.y=0 c.shake=0 end
 local ok,e=pcall(sc.step,S.state,S.t,dt) if not ok and S.err~=e then S.err=e warn("PROMO "..tostring(e)) end
 for _,c in S.cats do local turn=0 if c.last and dt>0 then turn=((c.yaw-c.last+math.pi)%(2*math.pi)-math.pi)/dt end c.last=c.yaw c.i.Turn=c.i.Turn or turn if c.shake>0 then c.i.Head=V(0,math.sin(S.t*30)*.35,math.sin(S.t*30)*.5)*c.shake end c.i.Mood=c.eyes.Mood
  c.root.CFrame=CFrame.new(c.pos+V(0,c.h+c.y,0))*CFrame.Angles(0,c.yaw+(c.shake>0 and math.sin(S.t*30)*.18*c.shake or 0),0) c.rig:Update(math.max(dt,1e-4),c.i) c.eyes:Update(dt,c.shut,c.calm,c.mood) end
 if sc.after then pcall(sc.after,S.state,S.t,dt) end
 local eye=sc.eye(S.state,S.t) local c=S.cats[1] local aim=sc.aim and sc.aim(S.state,S.t) or c.pos+V(0,c.scale*6+c.y*.6,0)
 S.aim=S.aim and S.aim:Lerp(aim,1-math.exp(-7*dt)) or aim local d=(S.aim-eye).Magnitude local tall=sc.tall*(1-.1*S.t/sc.T)
 local v=tall/2/d local cf=CFrame.lookAt(eye,S.aim) if not S.upright then cf*=CFrame.Angles(0,0,math.pi/2) end
 local C=workspace.CurrentCamera C.CameraType=Enum.CameraType.Scriptable C.CFrame=cf C.FieldOfView=math.deg(2*math.atan(v*(S.upright and 1 or 812/1340))) C.Focus=cf*CFrame.new(0,0,-20)
end)
return "ok "..tostring(S.arrows)..tostring(B)..tostring(BB)

-- ===== piece 2 =====
-- stage5 B: the scenes, framed for a tall picture
local S=_G.S local V=Vector3.new local seg,ease,hop,L=S.seg,S.ease,S.hop,S.lookYaw local W=Color3.new(1,1,1) local rgb=Color3.fromRGB local Z=S.scenes local Dec=workspace.Map.Decorations
Z.fly={T=7,tall=11.5,me=V(26,3,392),setup=function() local c=S.cat("CatMeadow","CloverKitten",27,350,math.pi*.9,.36) return {c=c,b=S.fly(rgb(96,170,255),1.15),g=c.pos.Y} end,
 step=function(s,t) local c=s.c local a=V(27,s.g,350) local b=a+V(-1.2,0,4) local cam=V(23.4,s.g,366)
  local p=a+V(-2.2,4.6+math.sin(t*2.4)*.35,4+math.sin(t*1.7)*.4) local far=b+V(1.8,6.4,1)
  if t<1.7 then c.i.State="Crouch" c.i.Wiggle=t>.4 and 1 or 0 c.i.TailWag=.5 c.i.TailHz=1.6 c.mood="Wide" c.yaw=L(a,cam) c.i.LookPitch=.45 c.i.LookYaw=.3
  elseif hop(c,a,b,t,1.7,.55,2.2) then c.mood="Wide" else c.pos=b c.i.State=t<2.5 and "Crouch" or "Sit" end
  if t>1.9 then p=p:Lerp(far,ease(seg(t,1.9,2.5))) end
  if t>=2.5 then local k=ease(seg(t,2.6,4)) p=far:Lerp(s.nose or b+V(0,4,1.4),k)+V(math.sin(t*6)*.3*(1-k),math.sin(k*math.pi)*1.1,0) c.i.LookYaw,c.i.LookPitch=-.45*(1-k),.35*(1-k) c.mood=t<4.1 and "Wide" or "Happy" if t>4.1 then c.i.LookYaw,c.i.LookPitch=0,0 c.i.TailWag=.3 end end
  s.p=p s.k=seg(t,3.6,4) s.up=t>4 and 1.05+math.sin(t*4)*.3 or .5+math.sin(t*26)*.75 end,
 after=function(s,t) local e=s.c.m:FindFirstChild("EyeClosed",true) if e then local f=CFrame.Angles(0,s.c.yaw,0).LookVector s.nose=e.Position+f*.55+V(0,-.05,0) end if t>4 then s.p=s.nose end S.at("h",t,4.5,function() S.heart(s.c,.8) end) s.b(CFrame.new(s.p)*CFrame.Angles(0,s.c.yaw,0)*CFrame.Angles(.5+s.k*.5,0,0),s.up) end,
 aim=function(s) return s.c.pos+V(0,3+s.c.y*.5,0) end,eye=function(s,t) return V(23.6,s.g+2.8,366) end}
local o3={V(3,0,3.2),V(-3.2,0,2),V(4.4,0,-2.6)}
Z.mama={T=6,tall=17,me=V(0,3,275),setup=function() local s={} s.m=S.cat("CatMeadow","Mother_CatMeadow",0,300,math.pi,.5) s.k={} for i,n in {"DaisyKitten","MossKitten","PebbleKitten"} do s.k[i]=S.cat("CatMeadow",n,0,296-i*4,math.pi,.3) end s.g=s.m.pos.Y return s end,
 step=function(s,t) local v,g=4.6,s.g s.m.pos=V(0,g,284+v*t) s.m.yaw=math.pi local q=t>1.2 and t<3.2 s.m.i={State="Move",Speed=v,LookYaw=q and -.5 or 0,LookPitch=q and -.2 or 0} s.m.mood="Happy"
  for i,c in s.k do local w=t*1.4+i*1.6 c.pos=o3[i]+V(math.sin(w)*.4,g,284+v*t) c.yaw=math.pi+math.cos(w)*.16 c.i={State="Move",Speed=v,TailWag=.2} if i~=2 then local h=(t*1.3+i*.3)%1 c.y=math.sin(h*math.pi)*1.3 if c.y>.15 then c.i={State="Leap",Airborne=true} end c.mood="Laugh" else c.mood="Happy" end end end,
 aim=function(s,t) return V(.4,s.g+4,284+4.6*t) end,eye=function(s,t) return V(.8,s.g+3.4,307+4.6*t) end}
Z.desert={T=8,tall=13,me=V(0,3,520),setup=function() local c=S.cat("SunnyDesert","SunstoneCat",-20,478,math.pi*.75,.42) return {c=c,g=c.pos.Y} end,
 step=function(s,t) local c=s.c c.yaw=L(c.pos,V(-10,0,493))-.45*(1-ease(seg(t,4,4.8))) if t<2 then c.i={State="Sleep",Nap="Curl"} c.shut=true elseif t<4.4 then c.i={State="Stretch"} c.shut=t<3.6 c.mood=t>3.4 and "Happy" or nil elseif t<6.4 then local k=math.sin(seg(t,4.6,6.2)*math.pi) c.i={State="Sit",Head=V(k*.5,0,0)} c.mood=k>.12 and "Yawn" or nil c.shut=k>.25 else c.i={State="Sit",LookYaw=0,LookPitch=.05,TailWag=.25} c.mood="Happy" end end,
 aim=function(s) return s.c.pos+V(0,3,0) end,eye=function(s,t) return V(-10,s.g+3,493) end}
Z.snow={T=7,tall=14,me=V(0,3,770),setup=function() return {c=S.cat("SnowyPeaks","SnowballCat",14,776,0,.42),g=S.ground(8,780)} end,
 step=function(s,t) local c,g=s.c,s.g local pts={V(8,g,766),V(5.5,g,771),V(2.5,g,777),V(-1,g,783)} c.pos=pts[1] S.face(c,pts[2])
  for i=1,3 do local t0=.3+(i-1)*.85 if hop(c,pts[i],pts[i+1],t,t0,.6,2.8) then S.face(c,pts[i+1]) c.mood="Laugh" S.at("a"..i,t,t0,function() S.burst(pts[i],W,.9,30,9,22,V(2,.4,2)) end) elseif t>=t0+.6 then c.pos=pts[i+1] S.face(c,pts[math.min(i+2,4)]) c.i={State="Crouch"} S.at("b"..i,t,t0+.6,function() S.burst(pts[i+1],W,1,36,10,22,V(2.4,.4,2.4)) end) end end
  if t>2.75 then c.pos=pts[4] c.yaw=L(pts[4],V(1,0,800)) c.i={State="Idle"} if t<3.2 then c.i={State="Crouch"} elseif t<4.3 then c.shake=math.sin(seg(t,3.2,4.3)*math.pi)^.4 c.mood="Happy" for j=0,5 do S.at("s"..j,t,3.25+j*.16,function() S.burst(c.pos+V(0,3.4,0),W,.55,16,9,20,V(1.6,1.6,1.6)) end) end else c.i={State="Sit",LookYaw=0,LookPitch=.05,TailWag=.3} c.mood=t<5 and "Laugh" or "Happy" end end end,
 eye=function(s,t) return V(.5,s.g+3.2,800) end}
Z.lucky={T=5,tall=19,me=V(0,3,4830),setup=function() local c=S.cat("Tokyo","FortuneCat",1.2,4840,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c c.yaw=L(c.pos,V(0,0,4826)) c.i={State="Sit",Paw=2.35+math.sin(t*7)*.32,LookYaw=0,LookPitch=.05,TailWag=.3} c.mood=t%3>1.5 and "Laugh" or "Happy" S.at("h",t,2,function() S.heart(c,1.5) end) end,
 aim=function(s) return V(.6,s.g+7,4840) end,eye=function(s,t) return V(-.2,s.g+2.2,4824) end}
Z.peg={T=6,tall=17,me=V(0,3,3790),setup=function() local c=S.cat("Sky","StardustPegasusCat",0,3830,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c local pts={V(-6,s.g,3834),V(-2.5,s.g,3826),V(1.5,s.g,3818)} c.pos=pts[1] S.face(c,pts[2]) c.i={State="Crouch"} for i=1,2 do local t0=.4+(i-1)*1.5 if hop(c,pts[i],pts[i+1],t,t0,1.25,6.5) then S.face(c,pts[i+1]) c.mood="Laugh" for j=0,7 do S.at(i.."q"..j,t,t0+j*.15,function() S.burst(c.pos+V(0,c.y+2,0),rgb(255,225,150),.7,9,3,3,V(2,2,2)) end) end elseif t>=t0+1.25 then c.pos=pts[i+1] c.i={State="Crouch"} S.at("l"..i,t,t0+1.25,function() S.burst(c.pos,W,1.6,26,8,4,V(3,.5,3)) end) end end if t>3.3 then c.yaw=L(c.pos,V(2,0,3801)) c.i={State="Sit",LookYaw=0,LookPitch=.05} c.mood=t>4 and "Happy" or nil S.at("h",t,4.2,function() S.heart(c,1) end) end end,
 eye=function(s,t) return V(2,s.g+2.6,3798) end}
Z.moon={T=6,tall=17,me=V(0,3,4330),hide={{Dec.Galaxy,"GalaxyLamp",V(-4.27,0,4362)}},setup=function() local c=S.cat("Galaxy","StardustLeopard",0,4365,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c local pts={V(9,s.g,4366),V(4,s.g,4362),V(-4,s.g,4358)} c.pos=pts[1] S.face(c,pts[2]) c.i={State="Crouch"} for i=1,2 do local t0=.2+(i-1)*1.95 if hop(c,pts[i],pts[i+1],t,t0,1.8,7) then local k=seg(t,t0,t0+1.8) S.face(c,pts[i+1]) if i==2 then c.yaw+=ease(k)*2*math.pi end c.mood="Laugh" elseif t>=t0+1.8 then c.pos=pts[i+1] c.i={State="Crouch"} S.at("l"..i,t,t0+1.8,function() S.burst(c.pos,rgb(200,170,255),1.2,26,7,3,V(3,.5,3)) end) end end if t>4.1 then c.yaw=L(c.pos,V(-1,0,4339)) c.i={State="Sit",LookYaw=0,LookPitch=.05} c.mood="Happy" end end,
 eye=function(s,t) return V(1,s.g+2.8,4338) end}
Z.tail={T=6,tall=13.5,me=V(0,3,2560),setup=function() local c=S.cat("Jungle","EmeraldOcelot",0,2590,0,.42) S.fill(V(4,8,2577),nil,.9,26) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c local base=L(V(0,0,2590),V(2.5,0,2572)) if t<2.9 then local k=t/2.9 local a=base+(k<.12 and 0 or ease((k-.12)/.88)*math.pi*6) c.yaw=a c.pos=V(math.cos(-a)*1.1,s.g,2590+math.sin(-a)*1.1) c.i={State="Move",Speed=7,LookYaw=1,LookPitch=-.1,TailWag=.5} c.mood="Wide" else c.pos=V(.6,s.g,2590) c.yaw=base local d=math.exp(-(t-2.9)*.7) c.i={State="Sit",Head=V(math.sin(t*5)*.12,math.cos(t*5)*.25,math.sin(t*5)*.3)*d,LookYaw=0,LookPitch=0} c.mood=t<4.2 and "Wide" or "Laugh" end end,
 aim=function(s) return V(.5,s.g+3,2590) end,eye=function(s,t) return V(2.5,s.g+3.6,2572.5) end}
Z.king={T=6,tall=19,me=V(20,3,2180),setup=function() return {c=S.cat("CatCastle","KingWhiskers",0,2210.5,0,.5,nil,8.9)} end,step=function(s,t) local c=s.c c.yaw=0 if t<2.6 then c.i={State="Loaf",LookYaw=math.sin(t*1.2)*.25,LookPitch=.05} c.mood="Happy" else c.i={State="Sit",LookYaw=0,LookPitch=0,TailWag=.3} c.mood=t>3.6 and t<5 and "Laugh" or "Happy" end end,
 aim=function() return V(0,12,2211) end,eye=function(s,t) return V(-3+t*.4,9,2190) end}
Z.spa={T=6,tall=12.5,me=V(-20,3,3470),setup=function() local X,Q,Y=-49.6,3498.2,-.5 local c=S.cat("Volcanic","CinderLion",X,Q,0,.42,nil,Y) S.fill(V(-42,8,3492),rgb(255,205,170),.75,24) S.steam(V(X,2.2,Q)) return {c=c} end,step=function(s,t) local c=s.c c.yaw=L(c.pos,V(-35,0,3485)) c.i={State="Sit",Head=V(math.sin(t*1.5)*.05,0,math.sin(t*1.9)*.12),LookYaw=0,LookPitch=.08} c.shut=t<1.6 c.mood=t>1.6 and (t>3.4 and "Laugh" or "Happy") or nil for j=0,14 do S.at("r"..j,t,j*.4,function() S.ring(V(-49.6,2,3498.2),3.2,1.4) end) end S.at("h",t,2.2,function() S.heart(c,1) end) end,
 aim=function() return V(-49.6,3.6,3498.2) end,eye=function(s,t) return V(-37.5,6.4,3487) end}
Z.swim={T=7,tall=11,me=V(20,3,1280),setup=function() return {c=S.cat("CoralLagoon","JellyfishCat",50,1306,0,.42),w=.15} end,step=function(s,t) local c=s.c local d=c.rig:SwimDepth() local function at(q) return V(56-q*2.1,s.w-d,1310-q*1.5+math.sin(q*1.2)*1.2) end local p,n=at(t),at(t+.1) c.pos=p c.y=math.sin(t*4)*.08 S.face(c,p+(n-p)*30) c.i={State="Swim",Speed=3,LookYaw=0,LookPitch=.1} c.mood=t>2 and "Laugh" or "Wide" for j=0,17 do S.at("r"..j,t,j*.38,function() S.ring(V(c.pos.X,s.w+.06,c.pos.Z),2.6,1.2) S.burst(V(c.pos.X,s.w+.2,c.pos.Z),rgb(225,250,255),.5,8,5,18,V(2,.1,2)) end) end end,
 aim=function(s) return V(s.c.pos.X,2.2,s.c.pos.Z) end,eye=function(s,t) return V(33+t*.14,4.6,1287+t*.28) end}
Z.snail={T=7,tall=19,me=V(-30,3,2815),setup=function() local c=S.cat("Cavern","BioluminescentPanther",-49,2824,0,.4) S.fill(V(-47,8,2838),rgb(255,225,200),1,28) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c local sn=V(-56.08,s.g,2835.39) local f=V(.54,0,-.84) local A,B=sn+f*12,sn+f*6.4 c.pos=A S.face(c,sn) if t<2 then c.pos=A:Lerp(B,t/2) c.i={State="Move",Speed=2.8,LookYaw=0,LookPitch=-.15} c.mood="Wide" else c.pos=B if t<3 then c.i={State="Crouch",Wiggle=0,LookYaw=math.sin(t*3)*.15,LookPitch=.1} c.mood="Wide" elseif t<4.2 then c.i={State="Idle",Paw=.75+math.sin(seg(t,3.2,4)*math.pi*2)*.35,LookYaw=0,LookPitch=0} c.mood="Wide" else c.i={State="Sit",LookYaw=0,LookPitch=0,TailWag=.3} c.mood="Laugh" local b=c.yaw local d=(L(c.pos,V(-42,0,2840))-b+math.pi)%(2*math.pi)-math.pi c.yaw=b+d*ease(seg(t,4.2,4.8))*.8 S.at("h",t,4.5,function() S.heart(c,0) end) end end end,
 aim=function(s) return V(-54.4,s.g+3.6,2832.6) end,eye=function(s,t) return V(-42,s.g+3.4,2840.5) end}
Z.nap={T=6,tall=15,me=V(35,3,3725),hide={{Dec.Sky,"SkyCloudStorm"}},setup=function() for _,m in Dec.Sky:GetDescendants() do if m.Name=="SkyCloudNap" then local p=m:GetPivot() if (p.Position-V(-65,p.Y,3816)).Magnitude<5 then S.base=p elseif (p.Position-V(65.4,p.Y,3747.8)).Magnitude<6 then S.other=p end end end local b,o=S.base,S.other local function to(v) return o*b:PointToObjectSpace(v) end local g=to(V(-65.6,4.6,3815)) return {c=S.cat("Sky","GoldenSuncat",g.X,g.Z,0,.36,nil,g.Y),g=g,e=to(V(-47,6.2,3816)),a=to(V(-65,5,3815.6))} end,
 step=function(s,t) local c=s.c c.yaw=L(s.g,s.e) c.i={State="Sleep",Nap="Paws"} c.shut=true c.y=math.sin(t*1.3)*.05 end,aim=function(s) return s.a end,eye=function(s,t) return s.e+V(t*.2,0,0) end}
Z.wash={T=6,tall=13,me=V(0,3,1470),setup=function() local c=S.cat("CrystalGarden","OpalCat",-5,1499,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c c.yaw=L(c.pos,V(0,0,1482))+.25 if t<2 then c.i={State="Sit",Paw=2.1,Head=V(-.1+math.sin(t*9)*.09,0,0)} c.shut=true elseif t<4 then c.i={State="Sit",Paw=2.5+math.sin(t*7)*.22,Head=V(0,0,.12)} c.mood="Happy" else c.i={State="Sit",LookYaw=0,LookPitch=.05} c.mood="Happy" end end,
 aim=function(s) return s.c.pos+V(0,3.2,0) end,eye=function(s,t) return V(1.5-t*.16,s.g+3.2,1482.5) end}
Z.xmas={T=6,tall=17.5,me=V(0,3,780),setup=function() local c=S.cat("CatMeadow","GingerbreadCat",7,804,0,.42) local e=S.cat("CatMeadow","PeppermintCat",-8,806,0,.36) S.fill(V(0,8,794),nil,.6,26) return {c=c,e=e,g=c.pos.Y} end,step=function(s,t) local c,e,g=s.c,s.e,s.g local cam=V(0,0,784) local a,b=V(7,g,806),V(2.3,g,803) c.pos=a c.yaw=L(b,cam) c.i={State="Crouch"} if hop(c,a,b,t,.4,.6,2.6) then S.face(c,b) c.mood="Laugh" elseif t>=1 then c.pos=b c.i={State="Sit",LookYaw=t<2.2 and .5 or 0,LookPitch=t<2.2 and .3 or .05,TailWag=.3} c.mood=t<2.2 and "Wide" or "Happy" end
  local ea,eb=V(-7,g,805),V(-2.6,g,801.6) e.pos=ea e.yaw=L(eb,cam) e.i={State="Crouch",Wiggle=1} if hop(e,ea,eb,t,1.1,.6,2.4) then S.face(e,eb) e.mood="Laugh" elseif t>=1.7 then e.pos=eb e.i={State="Sit",LookYaw=t<2.8 and -.5 or 0,LookPitch=0,TailWag=.35} e.mood=t<2.8 and "Laugh" or "Happy" end end,
 aim=function(s) return V(0,s.g+5,803) end,eye=function(s,t) return V(-.5+t*.16,s.g+3,784) end}
local H=workspace.Map.PlayerPlots.Plot1.HouseInside:GetPivot() local function h(x,y,z) return H*V(x,y+.15,z) end
Z.yarn={T=6,tall=11.5,me=h(26,3,2),setup=function() local a=h(24,0,-12) return {c=S.cat("CatMeadow","ButtercupKitten",a.X,a.Z,0,.32,nil,a.Y),b=S.yarn(1.5)} end,
 step=function(s,t) local c=s.c local a,b1,b2=h(25,0,-13),h(20,0,-10.5),h(15.6,0,-8.5) local cam=h(17,0,6) local bp local r=.75 local e0=h(14.4,0,-7.4) if t<1.9 then local k=t/1.9 bp=h(23-8.6*(1-(1-k)^2),0,-11.6+4.2*k)+V(0,r+math.abs(math.sin(k*math.pi*3))*1.5*(1-k),0) else bp=e0+V(0,r,0) end
  c.pos=a S.face(c,bp) c.i={State="Crouch",Wiggle=1} c.mood="Wide"
  if t>.35 and t<1.05 then S.walk(c,a,b1,t,.35,1.05) c.mood="Wide" elseif t>=1.05 and t<2 then c.pos=b1 S.face(c,bp) c.i={State="Crouch",Wiggle=1,TailWag=.5,TailHz=1.6} elseif hop(c,b1,b2,t,2,.5,2.6) then S.face(c,b2) c.mood="Laugh" elseif t>=2.5 then c.pos=b2 if t<3.5 then S.face(c,e0) local w=math.sin(t*16)*.25*(1-seg(t,2.6,3.5)) bp+=V(w,0,-w) c.i={State="Crouch",Wiggle=.6} c.mood="Laugh" else c.yaw=L(b2,cam) c.i={State="Loaf",LookYaw=0,LookPitch=.05,TailWag=.3} c.mood="Happy" S.at("h",t,3.9,function() S.heart(c,.5) end) end end
  if s.lp then local d=bp-s.lp s.rot=CFrame.Angles(d.Z/r,0,-d.X/r)*(s.rot or CFrame.new()) end s.lp=bp s.bp=bp s.b(CFrame.new(bp)*(s.rot or CFrame.new())) end,
 aim=function(s) return s.c.pos:Lerp(V(s.bp.X,s.c.pos.Y,s.bp.Z),.35)+V(0,2.4+s.c.y*.4,0) end,eye=function(s,t) return h(17.5,3.4,5) end}
Z.bath={T=6,tall=12.5,me=h(-10,3,10),setup=function() local a=h(-23.8,1.45,20.3) local c=S.cat("Tokyo","MochiCat",a.X,a.Z,0,.34,nil,a.Y) local f={} for i=1,14 do local p=S.part(Enum.PartType.Ball,Vector3.one*(.75+(i%3)*.28)*(i<=5 and .72 or 1),i%4==0 and rgb(255,226,240) or W) p.CastShadow=false f[i]=p end return {c=c,f=f} end,
 step=function(s,t) local c=s.c c.yaw=L(c.pos,h(-20.5,0,9)) c.i={State="Sit",Head=V(0,0,math.sin(t*2.4)*.14),LookYaw=0,LookPitch=.05} c.mood=(t%3.2)>1.7 and "Laugh" or "Happy" if t>3.5 and t<4.4 then c.shake=math.sin(seg(t,3.5,4.4)*math.pi)^.5 c.mood="Happy" for j=0,4 do S.at("s"..j,t,3.55+j*.15,function() S.burst(c.pos+V(0,4.2,0),rgb(190,232,255),.5,18,9,22,V(2,1,2)) end) end end end,
 after=function(s,t) local c=s.c local e=c.m:FindFirstChild("EyeClosed",true) local f=CFrame.Angles(0,c.yaw,0) local k=c.scale local top=e and e.Position-f.LookVector*2.6*k+V(0,3.3*k,0) or c.pos+V(0,5,0) for i,p in s.f do local a=i*2.4 if i<=5 then p.Position=top+f*V(math.cos(a)*1.5,.15+(i%2)*.5,math.sin(a)*1.3)*k else p.Position=h(-23.6,3.85,20.3)+H:VectorToWorldSpace(V(math.cos(a)*(2.5+(i%3)*.5),math.sin(t*1.5+i)*.06,math.sin(a)*1.5)) end end
  for j=0,11 do S.at("b"..j,t,j*.5,function() S.burst(h(-23.6+math.cos(j*2.4)*2.6,4.4,19.6),rgb(235,248,255),.45,4,3,-2,V(1,.3,1),1.6) end) end end,
 aim=function(s) return s.c.pos+V(0,3.1,0) end,eye=function(s,t) return h(-20,6.4,9.5) end}
Z.wheel={T=5,tall=18,me=V(-70,3,25),setup=function() end,step=function() end,aim=function() return V(-99.4,8.4,41) end,eye=function(s,t) return V(-81.5+t*.2,5.6,33.5+t*.3) end}
Z.bed={T=7,tall=15.5,me=V(-85,3,75),setup=function() local g=S.ground(-130,55,20,true) local s={g=g} s.a=S.cat("CatMeadow","Mother_CatMeadow",-130,55,0,.5,nil,g) s.k=S.cat("CatMeadow","PebbleKitten",-126,57.2,0,.3,nil,g) s.k2=S.cat("CatMeadow","DaisyKitten",-126,52.6,0,.3,nil,g) S.fill(V(-119,g+6,55),rgb(255,205,150),.45,24) return s end,
 step=function(s,t) local cam=V(-112,0,55) local function nap(c) c.i={State="Sleep",Nap="Paws"} c.shut=true end s.a.yaw=L(s.a.pos,cam) nap(s.a) local k=s.k k.yaw=L(k.pos,cam)+.2 if t<2.2 or t>=5 then nap(k) else local q=math.sin(seg(t,2.5,4)*math.pi) k.i={State="Loaf",Head=V(q*.4,0,0),LookYaw=0,LookPitch=.05} k.shut=q>.3 or t<2.7 or t>4.6 k.mood=q>.15 and "Yawn" or (t>=4 and "Happy" or nil) end s.k2.yaw=L(s.k2.pos,cam)-.3 nap(s.k2) end,
 aim=function(s) return V(-127.5,s.g+3,55) end,eye=function(s,t) return V(-111.5,s.g+5,55) end}
Z.night={T=9,tall=1,me=V(0,3,60),setup=function() S.cat("CatMeadow","DaisyKitten",0,-40,0,.01) end,step=function() end}
return tostring(S.arrows).." "..S.go("mama",1)

-- ===== piece 3 =====
-- stage5 C: tutorial arrow (a Highlight that shows through everything) made invisible, bed signs off, mama's lamp, night shot
local S=_G.S local V=Vector3.new local Z=S.scenes
local function gone(a) if a.Name~="TutorialArrow3D" then return end S.arrows=(S.arrows or 0)+1 for _,d in a:GetDescendants() do if d:IsA("Highlight") then d.Enabled=false elseif d:IsA("BasePart") then d.Transparency=1 end end end
workspace.ChildAdded:Connect(gone) for _,c in workspace:GetChildren() do gone(c) end S.noarrow=function() for _,c in workspace:GetChildren() do if c.Name=="TutorialArrow3D" then local h=c:FindFirstChildWhichIsA("Highlight") if h and h.Enabled then gone(c) end end end end
for _,s in workspace.Map.PlayerPlots:GetDescendants() do if s:IsA("SurfaceGui") and s:FindFirstChildWhichIsA("TextLabel",true) then s.Enabled=false s:GetPropertyChangedSignal("Enabled"):Connect(function() if s.Enabled then s.Enabled=false end end) end end
Z.mama.hide={{workspace.Map.Decorations.CatMeadow,"Lantern",V(6.76,0,330)}}
local st=Z.mama.step Z.mama.step=function(s,t) st(s,t) for _,c in S.cats do c.pos+=V(0,0,17) end end
Z.mama.aim=function(s,t) return V(.4,s.g+4,301+4.6*t) end Z.mama.eye=function(s,t) return V(.8,s.g+3.4,324+4.6*t) end
local function sm(t) local k=math.clamp(t/8,0,1) return k*k*(3-2*k)*.6+k*.4 end
Z.night.eye=function(s,t) local k=sm(t) return V(0,20+16*k,150+58*k) end Z.night.aim=function(s,t) local k=sm(t) return V(0,10+10*k,40+35*k) end Z.night.tall=1
local go=S.go S.go=function(n,t) if n=="night" then Z.night.tall=165 end return go(n,t) end
return S.go("mama")

-- ===== piece 4 =====
-- stage5 D: kittens closer to mama
local S=_G.S local V=Vector3.new local M=S.scenes.mama local st=M.step local d={V(-.3,0,.6),V(.3,0,1.8),V(-4.3,0,9.2)} M.step=function(s,t) st(s,t) for i,c in s.k do c.pos+=d[i] end end M.tall=19.5
return S.go("mama")

-- ===== piece 5 =====
-- stage5 E: framing fixes
local S=_G.S local V=Vector3.new local Z=S.scenes local M=Z.mama local st=M.step local d={V(.2,0,0),V(.7,0,0),V(-.1,0,2)} M.step=function(s,t) st(s,t) for i,c in s.k do c.pos+=d[i] end end
M.eye=function(s,t) return V(.8,s.g+9.5,324+4.6*t) end M.aim=function(s,t) return V(.4,s.g+3.4,302+4.6*t) end M.tall=20
Z.tail.tall=15.5 Z.tail.me=V(-14,3,2588) Z.desert.tall=15.5 Z.desert.aim=function(s,t) return s.c.pos+V(-1.2*(1-S.ease(S.seg(t,4,4.8))),3,0) end Z.wheel.tall=20
Z.yarn.tall=13 Z.yarn.aim=function(s) return s.c.pos:Lerp(V(s.bp.X,s.c.pos.Y,s.bp.Z),.5)+V(0,2.4+s.c.y*.4,0) end
return S.go("mama")

-- ===== piece 6 =====
local S=_G.S local V=Vector3.new local Z=S.scenes local P=game.Players.LocalPlayer local o={}
-- cat's place depends on the ground: fetch a scene twice, the second time everything is there
local go=S.go S.go=function(n,t) local e=game.ReplicatedStorage.PromoMove e:FireServer(CFrame.new(Z[n].me)) task.wait(3) return go(n,t) end
Z.snail.eye=function(s,t) return V(-41.5,s.g+3.4,841-840+2840) end Z.snail.tall=22 Z.xmas.tall=19 Z.xmas.aim=function(s) return V(-.1,s.g+5.4,803) end Z.tail.me=V(0,3,2565)
S.go("king") for i=1,6 do task.wait(1) local r=P.Character.HumanoidRootPart table.insert(o,tostring(r.Position).." "..#workspace.Map.Decorations.CatCastle:GetDescendants()) end return table.concat(o,"\n")

-- ===== piece 7 =====
local Z=_G.S.scenes Z.peg.tall=19 Z.peg.aim=function(s) return s.c.pos+Vector3.new(0,3.6+s.c.y*.95,0) end return _G.S.go("peg")

-- ===== piece 8 =====
local S=_G.S local B=S.scenes.bed local st=B.step B.tall=18.5 B.step=function(s,t) s.k.pos=Vector3.new(-125.6,s.g,58.7) s.k2.pos=Vector3.new(-125.6,s.g,51.2) st(s,t) s.k.home[1]=s.k.pos s.k2.home[1]=s.k2.pos end B.aim=function(s) return Vector3.new(-127.5,s.g+3.4,55) end return S.go("bed")

-- ===== piece 9 =====
local S=_G.S local B=S.scenes.bed local st=B.step B.tall=19 B.step=function(s,t) st(s,t) s.k.pos=Vector3.new(-125.6,s.g,58.1) s.k2.pos=Vector3.new(-125.6,s.g,51.6) end return S.go("bed")
