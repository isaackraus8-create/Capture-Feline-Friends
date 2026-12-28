-- The film stage of the cute cats promo (2026-12-25): the pieces run one after another with execute_luau in a playtest on a TEMP_ store
-- (later pieces change scenes of earlier ones).  _G.S.go("<scene>") starts a scene, film.sh films it.  Server helpers: RemoteEvent PromoMove, a loop of DayNightService.Skip.

-- [Client] piece 1
local RS=game:GetService("RunService") local P=game.Players.LocalPlayer
local Sh=game.ReplicatedStorage.Shared
local Motion,Eyes,Skin=require(Sh.CatMotion),require(Sh.CatEyes),require(Sh.CatSkin)
pcall(function() RS:UnbindFromRenderStep("PromoCam") end)
local S={cats={},things={},scenes={},t=0} _G.S=S
local F=workspace:FindFirstChild("Promo") or Instance.new("Folder") F.Name="Promo" F.Parent=workspace S.F=F
local rp=RaycastParams.new() rp.FilterType=Enum.RaycastFilterType.Exclude rp.RespectCanCollide=true
function S.ground(x,z,from,any) rp.RespectCanCollide=not any rp.FilterDescendantsInstances={F,P.Character} local r=workspace:Raycast(Vector3.new(x,from or 12,z),Vector3.new(0,-60,0),rp) return r and r.Position.Y or 0,r and r.Instance end
function S.seg(t,a,b) return math.clamp((t-a)/(b-a),0,1) end
function S.ease(k) return k*k*(3-2*k) end
function S.clear() for _,c in S.cats do c.m:Destroy() end for _,o in S.things do o:Destroy() end table.clear(S.cats) table.clear(S.things) end
function S.cat(zone,typ,x,z,yaw,scale,mut,y)
 local m=game.ReplicatedStorage.Assets.Cats[zone][typ]:Clone() m:ScaleTo(scale) if mut then Skin.Apply(m,typ,mut) end
 local root=m:FindFirstChild("Root") root.Anchored=true for _,d in m:GetDescendants() do if d:IsA("BasePart") then d.CanCollide=false d.CanQuery=false d.CanTouch=false end end
 local c={m=m,root=root,scale=scale,h=m:GetAttribute("RootHeight")*scale,pos=Vector3.new(x,y or S.ground(x,z),z),yaw=yaw or 0,y=0,i={State="Idle"},calm=false}
 root.CFrame=CFrame.new(c.pos) c.rig=Motion.Attach(m) c.eyes=Eyes.Attach(m) c.home={c.pos,c.yaw} m.Parent=F table.insert(S.cats,c) return c end
function S.face(c,p,rate,dt) local d=p-c.pos local w=math.atan2(-d.X,-d.Z) local e=(w-c.yaw+math.pi)%(2*math.pi)-math.pi c.yaw+=if rate then math.clamp(e,-rate*dt,rate*dt) else e end
function S.walk(c,a,b,t,t0,t1) local k=S.seg(t,t0,t1) if t<t0 or t>=t1 then return false end c.pos=a:Lerp(b,k) S.face(c,b+(b-a)) c.i.State="Move" c.i.Speed=(b-a).Magnitude/(t1-t0) c.y=0 return true end
function S.hop(c,a,b,t,t0,d,high) if t<t0 or t>=t0+d then return false end local k=(t-t0)/d c.pos=a:Lerp(b,k) c.y=math.sin(k*math.pi)*high c.i.State="Leap" c.i.Airborne=true return true end
function S.part(shape,size,color,mat) local p=Instance.new("Part") if shape then p.Shape=shape end p.Size=size p.Color=color p.Material=mat or Enum.Material.SmoothPlastic p.Anchored=true p.CanCollide=false p.CanQuery=false p.CanTouch=false p.TopSurface=0 p.BottomSurface=0 p.Parent=F table.insert(S.things,p) return p end
function S.yarn(w) local b=S.part(Enum.PartType.Ball,Vector3.one*w,Color3.fromRGB(240,120,170)) local r={} for i,turn in {CFrame.Angles(.5,0,.6),CFrame.Angles(-.7,0,1.9)} do local q=S.part(Enum.PartType.Cylinder,Vector3.new(.17,1.05,1.05)*w,i==1 and Color3.fromRGB(255,176,208) or Color3.fromRGB(226,84,140)) r[i]={q,turn} end return function(cf) b.CFrame=cf for _,q in r do q[1].CFrame=cf*q[2] end end end
function S.fly(color,k) local z=Vector3.new(.03,.55,.6)*(k or 1) local L,Rr=nil,nil local function w() local p=Instance.new("WedgePart") p.Size=z p.Color=color p.Material=Enum.Material.SmoothPlastic p.Anchored=true p.CanCollide=false p.CanQuery=false p.CastShadow=false p.Parent=F table.insert(S.things,p) return p end L,Rr=w(),w()
 local o=z.Y/2+.03 local X,Y,Z=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis local la,ra=CFrame.fromMatrix(-X*o,-Y,-X,-Z),CFrame.fromMatrix(X*o,Y,X,-Z)
 return function(cf,up) L.CFrame=cf*CFrame.Angles(0,0,-up)*la Rr.CFrame=cf*CFrame.Angles(0,0,up)*ra end end
function S.burst(at,color,size,n,speed,down,spread,life) local p=S.part(nil,spread or Vector3.one,color) p.Transparency=1 p.Position=at local e=Instance.new("ParticleEmitter") e.Texture="rbxasset://textures/particles/sparkles_main.dds" e.Color=ColorSequence.new(color) e.Size=NumberSequence.new(size,size*.3) e.Lifetime=NumberRange.new(.5,life or .9) e.Speed=NumberRange.new(speed*.5,speed) e.SpreadAngle=Vector2.new(180,180) e.Acceleration=Vector3.new(0,-down,0) e.LightEmission=.3 e.Rate=0 e.Parent=p e:Emit(n) task.delay(2,function() p:Destroy() end) end
function S.heart(c,dx) local g=Instance.new("BillboardGui") g.Name="Heart" g.Adornee=c.root g.Size=UDim2.fromScale(c.scale*3.4,c.scale*3.4) g.StudsOffsetWorldSpace=Vector3.new(dx or 0,c.scale*15,0) g.LightInfluence=0 local l=Instance.new("TextLabel") l.BackgroundTransparency=1 l.Size=UDim2.fromScale(1,1) l.TextScaled=true l.Text="❤️" l.Parent=g g.Parent=P.PlayerGui local ti=TweenInfo.new(1.3,Enum.EasingStyle.Quad,Enum.EasingDirection.Out) local T=game:GetService("TweenService") T:Create(g,ti,{StudsOffsetWorldSpace=g.StudsOffsetWorldSpace+Vector3.new(0,c.scale*8,0)}):Play() T:Create(l,ti,{TextTransparency=1}):Play() task.delay(1.35,function() g:Destroy() end) end
S.once={} function S.at(key,t,when,f) if t>=when and not S.once[key] then S.once[key]=true if t<when+.3 then f() end end end
function S.go(name) S.now=nil S.clear() local sc=S.scenes[name] game.ReplicatedStorage.PromoMove:FireServer(CFrame.new(sc.me)) task.wait(.6) pcall(function() P:RequestStreamAroundAsync(sc.me,8) end) task.wait(1.5) S.state=sc.setup() or {} S.t=0 table.clear(S.once) S.now=sc S.name=name end
local hide=0
RS:BindToRenderStep("PromoCam",Enum.RenderPriority.Last.Value+5,function(dt)
 hide-=dt if hide<=0 then hide=.15 for _,g in P.PlayerGui:GetChildren() do if g:IsA("ScreenGui") and g.Enabled then g.Enabled=false elseif g:IsA("BillboardGui") and g.Name~="Heart" then g.Enabled=false end end pcall(function() game.StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.All,false) end) if P.Character then for _,d in P.Character:GetDescendants() do if d:IsA("BasePart") or d:IsA("Decal") then d.LocalTransparencyModifier=1 end end end end
 local sc=S.now if not sc then return end
 if S.hold then dt=0 end
 S.t+=dt if S.t>=sc.T then S.t=0 table.clear(S.once) for _,c in S.cats do c.pos,c.yaw,c.y=c.home[1],c.home[2],0 c.last=nil c.rig:Reset() end end
 for _,c in S.cats do c.i={State="Idle"} c.mood=nil c.shut=false c.y=0 c.shake=0 end
 local ok,e=pcall(sc.step,S.state,S.t,dt) if not ok and S.err~=e then S.err=e warn("PROMO "..tostring(e)) end
 for _,c in S.cats do local turn=0 if c.last and dt>0 then turn=((c.yaw-c.last+math.pi)%(2*math.pi)-math.pi)/dt end c.last=c.yaw c.i.Turn=c.i.Turn or turn if c.shake>0 then c.i.Head=Vector3.new(0,math.sin(S.t*30)*.35,math.sin(S.t*30)*.5)*c.shake end c.i.Mood=c.eyes.Mood
  c.root.CFrame=CFrame.new(c.pos+Vector3.new(0,c.h+c.y,0))*CFrame.Angles(0,c.yaw+(c.shake>0 and math.sin(S.t*30)*.18*c.shake or 0),0) c.rig:Update(math.max(dt,1e-4),c.i) c.eyes:Update(dt,c.shut,c.calm,c.mood) end
 if sc.after then pcall(sc.after,S.state,S.t,dt) end
 local C=workspace.CurrentCamera C.CameraType=Enum.CameraType.Scriptable local cf,fov=sc.cam(S.state,S.t) C.CFrame=cf C.FieldOfView=fov or 40 C.Focus=cf*CFrame.new(0,0,-20)
end)
return "ok"

-- [Client] piece 2
local S=_G.S local V=Vector3.new local seg,ease=S.seg,S.ease
-- 1 kitten + butterfly
S.scenes.fly={T=7,me=V(26,3,392),setup=function() local c=S.cat("CatMeadow","CloverKitten",27,350,math.pi*.9,.36) return {c=c,b=S.fly(Color3.fromRGB(255,170,60),1.2),g=c.pos.Y} end,
 step=function(s,t) local c=s.c local a=V(27,s.g,350) local b=a+V(-1.2,0,5)
  local p=a+V(-1.2,3.4+math.sin(t*2.4)*.35,5.4+math.sin(t*1.7)*.4)
  if t<1.7 then c.i.State="Crouch" c.i.Wiggle=t>.4 and 1 or 0 c.i.TailWag=.5 c.i.TailHz=1.6 c.mood="Wide" S.face(c,b) c.i.LookPitch=.35
  elseif S.hop(c,a,b,t,1.7,.55,2.4) then c.mood="Wide"
  else c.pos=b if t<2.6 then c.i.State="Crouch" else c.i.State="Sit" end end
  if t>1.9 then local k=ease(seg(t,1.9,2.5)) p=p:Lerp(b+V(2.2,5,1),k) end
  if t>=2.6 then local k=ease(seg(t,2.6,4)) local nose=s.nose or (b+V(0,4.6,1.4)) p=(b+V(2.2,5,1)):Lerp(nose,k)+V(math.sin(t*6)*.3*(1-k),math.sin(k*math.pi)*1.2,0) c.i.LookYaw,c.i.LookPitch=.45*(1-k),.35 c.mood=t<4 and "Wide" or "Happy" if t>4.3 then c.i.LookYaw,c.i.LookPitch=0,.1 c.i.TailWag=.3 end end
  s.p=p s.up=t>4 and .9+math.sin(t*5)*.35 or .5+math.sin(t*26)*.75
 end,
 after=function(s,t) local h=s.c.m:FindFirstChild("Root"):FindFirstChild("Head",true) if h and t>2.7 then local e=s.c.m:FindFirstChild("EyeClosed",true) s.nose=(e and e.Position or h.WorldPosition)+V(0,1.05,.1) end S.at("h",t,4.5,function() S.heart(s.c,.6) end) s.b(CFrame.new(s.p)*CFrame.Angles(.5,math.pi*.8,0),s.up) end,
 cam=function(s,t) local k=ease(seg(t,1.4,4.2)) return CFrame.lookAt(V(23.6-k*.4,s.g+2.6,365.5-k*2),V(26.4,s.g+2.7,352+k*2)),36 end}
-- 2 mama and her kittens
S.scenes.mama={T=6,me=V(0,3,395),setup=function() local s={} s.m=S.cat("CatMeadow","Mother_CatMeadow",-10,340,0,.8) s.k={} for i,n in {"DaisyKitten","MossKitten","ButtercupKitten"} do s.k[i]=S.cat("CatMeadow",n,-16-i*5,340,0,.3) end s.g=s.m.pos.Y return s end,
 step=function(s,t) local v=5.2 local g=s.g s.m.pos=V(-11+v*t,g,340) s.m.yaw=-math.pi/2 s.m.i={State="Move",Speed=v} s.m.mood="Happy"
  for i,c in s.k do local x=-14.5-i*4.6+v*t local z=340+math.sin(t*1.3+i)*.7 c.pos=V(x,g,z) c.yaw=-math.pi/2-math.cos(t*1.3+i)*.17 c.i={State="Move",Speed=v,TailWag=.2} c.mood=i==2 and "Laugh" or nil
   if i==3 then local h=(t*1.25)%1 c.y=math.sin(h*math.pi)*1.3 if c.y>.15 then c.i={State="Leap",Airborne=true} end c.mood="Laugh" end end end,
 cam=function(s,t) local x=-15+5.2*t return CFrame.lookAt(V(x+5,s.g+4,361),V(x-.4,s.g+3.4,340)),40 end}
-- 3 desert: wakes from a nap, stretches, yawns
S.scenes.desert={T=8,me=V(0,3,520),setup=function() local c=S.cat("SunnyDesert","SunstoneCat",-20,478,math.pi*.75,.42) return {c=c,g=c.pos.Y} end,
 step=function(s,t) local c=s.c if t<2 then c.i={State="Sleep",Nap="Side"} c.shut=true elseif t<4.4 then c.i={State="Stretch"} c.shut=t<3.6 c.mood=t>3.4 and "Happy" or nil elseif t<6.4 then local k=math.sin(seg(t,4.6,6.2)*math.pi) c.i={State="Sit",Head=V(k*.5,0,0)} c.mood=k>.12 and "Yawn" or nil c.shut=k>.25 else c.i={State="Sit",LookYaw=0,LookPitch=.05,TailWag=.25} c.mood="Happy" end end,
 cam=function(s,t) local k=ease(seg(t,0,8)) return CFrame.lookAt(V(-9+k*1.5,s.g+3.2,493),V(-20,s.g+3.4,478)),34 end}
-- 4 snow: bounds through the snow, shakes it off
S.scenes.snow={T=7,me=V(0,3,860),setup=function() local c=S.cat("SnowyPeaks","SnowballCat",14,806,0,.42) return {c=c,g=c.pos.Y} end,
 step=function(s,t) local c=s.c local g=s.g local W=Color3.new(1,1,1) local pts={V(16,g,800),V(11,g,804),V(6,g,808.5),V(1,g,812)} c.pos=pts[1] S.face(c,pts[2])
  for i=1,3 do local t0=.3+(i-1)*.85 if S.hop(c,pts[i],pts[i+1],t,t0,.6,2.8) then S.face(c,pts[i+1]) c.mood="Laugh" S.at("a"..i,t,t0,function() S.burst(pts[i],W,.9,30,9,22,V(2,.4,2)) end) elseif t>=t0+.6 then c.pos=pts[i+1] S.face(c,pts[math.min(i+2,4)]) c.i={State="Crouch"} S.at("b"..i,t,t0+.6,function() S.burst(pts[i+1],W,1,36,10,22,V(2.4,.4,2.4)) end) end end
  if t>2.75 then c.pos=pts[4] S.face(c,V(4,0,830)) c.i={State="Idle"} if t<3.2 then c.i={State="Crouch"} elseif t<4.3 then c.shake=math.sin(seg(t,3.2,4.3)*math.pi)^.4 c.mood="Happy" for j=0,5 do S.at("s"..j,t,3.25+j*.16,function() S.burst(c.pos+V(0,3.4,0),W,.55,16,9,20,V(1.6,1.6,1.6)) end) end else c.i={State="Sit",LookYaw=0,LookPitch=.1,TailWag=.3} c.mood=t<5 and "Laugh" or "Happy" end end end,
 cam=function(s,t) local k=ease(seg(t,.6,3)) return CFrame.lookAt(V(6-k*2.5,s.g+3.4,830-k*3),V(9-k*8,s.g+3.6,807+k*5)),38 end}
S.go("fly") S.hold=false task.wait(1.4) return S.err or "fine"

-- [Client] piece 3
local S=_G.S local V=Vector3.new local seg,ease=S.seg,S.ease local P=game.Players.LocalPlayer
game.UserInputService.MouseIconEnabled=false
local mc=workspace:FindFirstChild("MotherCatShows") if mc then mc.Parent=game.ReplicatedStorage end
local W=Color3.new(1,1,1)
function S.top(x,z,from) local ex={S.F,P.Character} local rp=RaycastParams.new() rp.FilterType=Enum.RaycastFilterType.Exclude for _=1,30 do rp.FilterDescendantsInstances=ex local r=workspace:Raycast(V(x,from or 30,z),V(0,-90,0),rp) if not r then return 0 end if r.Instance.Transparency<.95 then return r.Position.Y,r.Instance end table.insert(ex,r.Instance) end return 0 end
function S.lookYaw(from,to) local d=to-from return math.atan2(-d.X,-d.Z) end
function S.set(c,p,yaw) c.pos=p if yaw then c.yaw=yaw end end
S.scenes.fly.step=function(s,t) local c=s.c local a=V(27,s.g,350) local b=a+V(-1.2,0,4) local cam=V(23.4,s.g,366)
  local p=a+V(-3.4,4.6+math.sin(t*2.4)*.35,4+math.sin(t*1.7)*.4) local far=b+V(2.6,6.2,1)
  if t<1.7 then c.i.State="Crouch" c.i.Wiggle=t>.4 and 1 or 0 c.i.TailWag=.5 c.i.TailHz=1.6 c.mood="Wide" c.yaw=S.lookYaw(a,cam) c.i.LookPitch=.45 c.i.LookYaw=.3
  elseif S.hop(c,a,b,t,1.7,.55,2.2) then c.mood="Wide" else c.pos=b if t<2.5 then c.i.State="Crouch" else c.i.State="Sit" end end
  if t>1.9 then p=p:Lerp(far,ease(seg(t,1.9,2.5))) end
  if t>=2.5 then local k=ease(seg(t,2.6,4)) p=far:Lerp(s.nose or b+V(0,4,1.4),k)+V(math.sin(t*6)*.3*(1-k),math.sin(k*math.pi)*1.1,0) c.i.LookYaw,c.i.LookPitch=-.45*(1-k),.35*(1-k) c.mood=t<4.1 and "Wide" or "Happy" if t>4.1 then c.i.LookYaw,c.i.LookPitch=0,0 c.i.TailWag=.3 end end
  s.p=p s.k=seg(t,3.6,4) s.up=t>4 and 1.05+math.sin(t*4)*.3 or .5+math.sin(t*26)*.75 end
S.scenes.fly.after=function(s,t) local e=s.c.m:FindFirstChild("EyeClosed",true) if e then local f=CFrame.Angles(0,s.c.yaw,0).LookVector s.nose=e.Position+f*.55+V(0,-.05,0) end if t>4 then s.p=s.nose end S.at("h",t,4.5,function() S.heart(s.c,1) end) s.b(CFrame.new(s.p)*CFrame.Angles(0,s.c.yaw,0)*CFrame.Angles(.5+s.k*.5,0,0),s.up) end
S.scenes.fly.cam=function(s,t) local k=ease(seg(t,1.4,4.2)) return CFrame.lookAt(V(23.6-k*.4,s.g+2.8,367-k*1.5),V(26.2,s.g+3,352+k*2)),36 end
-- mama walks down the path
local M=S.scenes.mama M.me=V(12,3,300)
M.setup=function() local s={} s.m=S.cat("CatMeadow","Mother_CatMeadow",0,300,math.pi,.62) s.k={} for i,n in {"DaisyKitten","MossKitten","ButtercupKitten"} do s.k[i]=S.cat("CatMeadow",n,0,296-i*4,math.pi,.3) end s.g=s.m.pos.Y return s end
M.step=function(s,t) local v=5 local g=s.g s.m.pos=V(0,g,300+v*t) s.m.yaw=math.pi s.m.i={State="Move",Speed=v,LookYaw=t>2.4 and t<4 and .5 or 0,LookPitch=0} s.m.mood="Happy"
 for i,c in s.k do local w=t*1.4+i*1.6 c.pos=V((i==2 and -1 or 1)*1.3+math.sin(w)*.6,g,294.8-i*3.2+v*t) c.yaw=math.pi+math.cos(w)*.17 c.i={State="Move",Speed=v,TailWag=.2} if i==3 then local h=(t*1.3)%1 c.y=math.sin(h*math.pi)*1.5 if c.y>.15 then c.i={State="Leap",Airborne=true} end c.mood="Laugh" end end end
M.cam=function(s,t) local z=300+5*t return CFrame.lookAt(V(15,s.g+4.2,z+10),V(.5,s.g+3.6,z-2.5)),40 end
-- desert
local D=S.scenes.desert D.cam=function(s,t) local k=ease(seg(t,0,8)) return CFrame.lookAt(V(-10+k*1.5,s.g+3,493),V(-19.5,s.g+3.2,478)),32 end
local old=D.step D.step=function(s,t) s.c.yaw=S.lookYaw(s.c.pos,V(-10,0,493))-.45*(1-ease(seg(t,4,4.8))) old(s,t) if t<2 then s.c.i.Nap="Curl" end end
-- snow
local N=S.scenes.snow N.me=V(0,3,770) local o2=N.setup N.setup=function() return {c=S.cat("SnowyPeaks","SnowballCat",14,776,0,.42),g=S.ground(8,780)} end
N.step=function(s,t) local c=s.c local g=s.g local pts={V(12,g,772),V(8,g,775),V(3.5,g,779),V(-1,g,783)} c.pos=pts[1] S.face(c,pts[2])
  for i=1,3 do local t0=.3+(i-1)*.85 if S.hop(c,pts[i],pts[i+1],t,t0,.6,2.8) then S.face(c,pts[i+1]) c.mood="Laugh" S.at("a"..i,t,t0,function() S.burst(pts[i],W,.9,30,9,22,V(2,.4,2)) end) elseif t>=t0+.6 then c.pos=pts[i+1] S.face(c,pts[math.min(i+2,4)]) c.i={State="Crouch"} S.at("b"..i,t,t0+.6,function() S.burst(pts[i+1],W,1,36,10,22,V(2.4,.4,2.4)) end) end end
  if t>2.75 then c.pos=pts[4] c.yaw=S.lookYaw(pts[4],V(1,0,800)) c.i={State="Idle"} if t<3.2 then c.i={State="Crouch"} elseif t<4.3 then c.shake=math.sin(seg(t,3.2,4.3)*math.pi)^.4 c.mood="Happy" for j=0,5 do S.at("s"..j,t,3.25+j*.16,function() S.burst(c.pos+V(0,3.4,0),W,.55,16,9,20,V(1.6,1.6,1.6)) end) end else c.i={State="Sit",LookYaw=0,LookPitch=.05,TailWag=.3} c.mood=t<5 and "Laugh" or "Happy" end end end
N.cam=function(s,t) local k=ease(seg(t,.6,3)) return CFrame.lookAt(V(4-k*3,s.g+3.2,801-k*3),V(6-k*6.6,s.g+3.4,777+k*5)),36 end
-- tokyo: lucky cat
S.scenes.lucky={T=5,me=V(0,3,4830),setup=function() local c=S.cat("Tokyo","FortuneCat",-6,4852,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c c.yaw=S.lookYaw(c.pos,V(0,0,4834)) c.i={State="Sit",Paw=2.35+math.sin(t*7)*.32,LookYaw=0,LookPitch=.05,TailWag=.3} c.mood=t%3>1.5 and "Laugh" or "Happy" S.at("h",t,2,function() S.heart(c,1.5) end) end,
 cam=function(s,t) local k=t/5 return CFrame.lookAt(V(2-k*2,s.g+3.2,4834+k),V(-3,s.g+5.2,4852)),44 end}
-- sky: hopping pegasus
S.scenes.peg={T=6,me=V(0,3,3790),setup=function() local c=S.cat("Sky","StardustPegasusCat",0,3830,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c local pts={V(-15,s.g,3826),V(-6,s.g,3822),V(1.5,s.g,3818)} c.pos=pts[1] S.face(c,pts[2]) c.i={State="Crouch"} for i=1,2 do local t0=.4+(i-1)*1.5 if S.hop(c,pts[i],pts[i+1],t,t0,1.25,6.5) then S.face(c,pts[i+1]) c.mood="Laugh" for j=0,7 do S.at(i.."q"..j,t,t0+j*.15,function() S.burst(c.pos+V(0,c.y+2,0),Color3.fromRGB(255,225,150),.7,9,3,3,V(2,2,2)) end) end elseif t>=t0+1.25 then c.pos=pts[i+1] c.i={State="Crouch"} S.at("l"..i,t,t0+1.25,function() S.burst(c.pos,W,1.6,26,8,4,V(3,.5,3)) end) end end if t>3.3 then c.yaw=S.lookYaw(c.pos,V(2,0,3801)) c.i={State="Sit",LookYaw=0,LookPitch=.05} c.mood=t>4 and "Happy" or nil S.at("h",t,4.2,function() S.heart(c,1) end) end end,
 cam=function(s,t) local k=ease(seg(t,.5,3.4)) return CFrame.lookAt(V(-2+k*4,s.g+3.6,3799+k),V(-9+k*10,s.g+5.4-k*1.4,3822-k*4)),44 end}
-- galaxy: moon bounce
S.scenes.moon={T=6,me=V(0,3,4330),setup=function() local c=S.cat("Galaxy","StardustLeopard",0,4365,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c local pts={V(13,s.g,4364),V(5,s.g,4361),V(-2,s.g,4358)} c.pos=pts[1] S.face(c,pts[2]) c.i={State="Crouch"} for i=1,2 do local t0=.2+(i-1)*1.95 if S.hop(c,pts[i],pts[i+1],t,t0,1.8,7) then local k=seg(t,t0,t0+1.8) S.face(c,pts[i+1]) if i==2 then c.yaw+=ease(k)*2*math.pi end c.mood="Laugh" elseif t>=t0+1.8 then c.pos=pts[i+1] c.i={State="Crouch"} S.at("l"..i,t,t0+1.8,function() S.burst(c.pos,Color3.fromRGB(200,170,255),1.2,26,7,3,V(3,.5,3)) end) end end if t>4.1 then c.yaw=S.lookYaw(c.pos,V(0,0,4340)) c.i={State="Sit",LookYaw=0,LookPitch=.05} c.mood="Happy" end end,
 cam=function(s,t) local k=ease(seg(t,.3,4)) return CFrame.lookAt(V(2-k*2,s.g+3.4,4337+k*2),V(7-k*8,s.g+6-k*1.8,4360)),44 end}
-- jungle: chases its tail
S.scenes.tail={T=6,me=V(0,3,2560),setup=function() local c=S.cat("Jungle","EmeraldOcelot",0,2590,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c local base=S.lookYaw(V(0,0,2590),V(3,0,2572)) if t<2.9 then local k=t/2.9 local a=base+(k<.12 and 0 or ease((k-.12)/.88)*math.pi*2*3) c.yaw=a local r=1.1 c.pos=V(math.cos(-a)*r,s.g,2590+math.sin(-a)*r) c.i={State="Move",Speed=7,LookYaw=1,LookPitch=-.1,TailWag=.5} c.mood="Wide" else c.pos=V(1,s.g,2590) c.yaw=base local d=math.exp(-(t-2.9)*.7) c.i={State="Sit",Head=V(math.sin(t*5)*.12,math.cos(t*5)*.25,math.sin(t*5)*.3)*d,LookYaw=0,LookPitch=0} c.mood=t<4.4 and "Sleepy" or "Laugh" end end,
 cam=function(s,t) local k=t/6 return CFrame.lookAt(V(3-k,s.g+3.6,2572+k),V(.6,s.g+3.2,2590)),36 end}
S.go("fly") return S.err or "fine"

-- [Client] piece 4
local S=_G.S local V=Vector3.new S.look={V(0,12,2180),V(0,8,2213)}
S.scenes.look={T=1e9,me=V(0,3,2180),setup=function() end,step=function() end,cam=function() return CFrame.lookAt(S.look[1],S.look[2]),50 end}
S.scenes.look.me=V(0,3,2170) S.go("look") local o={} for _,p in {{0,2213},{0,2208},{0,2204},{0,2218}} do local y,i=S.top(p[1],p[2]) table.insert(o,y.." "..tostring(i)) end return table.concat(o,"\n")

-- [Client] piece 5
local S=_G.S local V=Vector3.new local seg,ease=S.seg,S.ease local W=Color3.new(1,1,1)
if not S.go0 then S.go0=S.cat S.cat=function(...) local c=S.go0(...) pcall(function() game:GetService("ContentProvider"):PreloadAsync({c.m}) end) return c end end
function S.fill(at,col,b,r) local p=S.part(nil,V(.2,.2,.2),W) p.Transparency=1 p.Position=at local l=Instance.new("PointLight") l.Color=col or Color3.fromRGB(255,240,220) l.Brightness=b or .5 l.Range=r or 24 l.Parent=p end
function S.ring(at,s,life) local p=S.part(nil,V(1,1,1),W) p.Size=V(.05,.05,.05) local g=Instance.new("CylinderHandleAdornment") g.Adornee=p g.InnerRadius=s*.4 g.Radius=s*.4+.18 g.Height=.03 g.Color3=W g.Transparency=.35 g.CFrame=CFrame.Angles(math.pi/2,0,0) g.Parent=p p.Transparency=1 p.Position=at local ti=TweenInfo.new(life) game:GetService("TweenService"):Create(g,ti,{InnerRadius=s,Radius=s+.12,Transparency=1}):Play() task.delay(life,function() p:Destroy() end) end
-- fixes
S.scenes.fly.setup=function() local c=S.cat("CatMeadow","CloverKitten",27,350,math.pi*.9,.36) return {c=c,b=S.fly(Color3.fromRGB(96,170,255),1.15),g=c.pos.Y} end
S.scenes.mama.cam=function(s,t) local z=300+5*t return CFrame.lookAt(V(9.5,s.g+3.2,z+15.5),V(.3,s.g+4.2,z-3)),44 end
S.scenes.mama.me=V(-8,3,300)
S.scenes.lucky.setup=function() local c=S.cat("Tokyo","FortuneCat",3.6,4840,0,.42) return {c=c,g=c.pos.Y} end
S.scenes.lucky.cam=function(s,t) local k=t/5 return CFrame.lookAt(V(.5-k,s.g+2,4825.5+k),V(.6-k*.5,s.g+7.4,4842)),52 end
local st=S.scenes.lucky.step S.scenes.lucky.step=function(s,t) st(s,t) s.c.yaw=S.lookYaw(s.c.pos,V(0,0,4826)) end
S.scenes.peg.cam=function(s,t) local k=ease(seg(t,.5,3.4)) local y=s.c.y return CFrame.lookAt(V(-2+k*4,s.g+2.2,3798+k),V(-9+k*10,s.g+4.4-k*.6+y*.45,3822-k*4)),44 end
S.scenes.moon.cam=function(s,t) local k=ease(seg(t,.3,4)) return CFrame.lookAt(V(2-k*2,s.g+3,4337+k*2),V(7-k*8.6,s.g+4.2-k*.4+s.c.y*.5,4360)),44 end
local ts=S.scenes.tail.step S.scenes.tail.setup=function() local c=S.cat("Jungle","EmeraldOcelot",0,2590,0,.42) S.fill(V(4,8,2577),nil,.9,26) return {c=c,g=c.pos.Y} end
S.scenes.tail.step=function(s,t) ts(s,t) if t>2.9 and t<4.2 then s.c.mood="Wide" end end
-- new
S.scenes.king={T=6,me=V(20,3,2180),setup=function() local c=S.cat("CatCastle","KingWhiskers",0,2210.5,0,.5,nil,8.9) return {c=c} end,step=function(s,t) local c=s.c c.yaw=0 if t<2.6 then c.i={State="Loaf",LookYaw=math.sin(t*1.2)*.25,LookPitch=.05} c.mood=t<1.6 and "Sleepy" or "Happy" else c.i={State="Sit",LookYaw=0,LookPitch=0,TailWag=.3} c.mood=t>3.6 and t<5 and "Laugh" or "Happy" end end,
 cam=function(s,t) local k=ease(t/6) return CFrame.lookAt(V(-4+k*3,8.6,2190+k*3),V(0,11.8,2211)),44 end}
S.scenes.spa={T=6,me=V(-20,3,3470),setup=function() local c=S.cat("Volcanic","CinderLion",-46.5,3494.5,0,.42,nil,.7) S.fill(V(-39,7,3488),Color3.fromRGB(255,205,170),1.2,22) return {c=c} end,step=function(s,t) local c=s.c c.yaw=S.lookYaw(c.pos,V(-34,0,3484)) c.i={State="Sit",Head=V(math.sin(t*1.5)*.05,0,math.sin(t*1.9)*.12),LookYaw=0,LookPitch=.08} c.shut=t<1.6 c.mood=t>1.6 and (t>3.4 and "Laugh" or "Happy") or nil for j=0,14 do S.at("r"..j,t,j*.4,function() local a=j*2.4 S.ring(V(-46.5+math.cos(a)*.6,2.05,3494.5+math.sin(a)*.6),3.4,1.4) S.burst(V(-46.5+math.cos(a)*3,2.4,3494.5+math.sin(a)*3),W,1.5,3,2,-3,V(2,.2,2),1.6) end) end S.at("h",t,2.2,function() S.heart(c,1) end) end,
 cam=function(s,t) local k=t/6 return CFrame.lookAt(V(-34.5-k,5.6,3483+k),V(-46.2,4,3494.6)),38 end}
S.scenes.swim={T=7,me=V(20,3,1280),setup=function() local c=S.cat("CoralLagoon","JellyfishCat",50,1306,0,.42) return {c=c,w=.15} end,step=function(s,t) local c=s.c local d=c.rig:SwimDepth() local a=-.6+t*.42 local p=V(56-t*2.1,s.w-d,1310-t*1.5) local nx=V(56-(t+.1)*2.1,s.w-d,1310-(t+.1)*1.5) p+=V(0,0,math.sin(t*1.2)*1.2) nx+=V(0,0,math.sin((t+.1)*1.2)*1.2) c.pos=p c.y=math.sin(t*4)*.08 S.face(c,p+(nx-p)*30) c.i={State="Swim",Speed=3,LookYaw=0,LookPitch=.1} c.mood=t>2 and "Laugh" or "Wide" for j=0,17 do S.at("r"..j,t,j*.38,function() S.ring(V(c.pos.X,s.w+.06,c.pos.Z),2.6,1.2) S.burst(V(c.pos.X,s.w+.2,c.pos.Z),Color3.fromRGB(225,250,255),.5,8,5,18,V(2,.1,2)) end) end end,
 cam=function(s,t) local k=t/7 return CFrame.lookAt(V(33+k*1,4.6,1287+k*2),V(51-k*9,1.8,1306-k*7)),36 end}
S.scenes.snail={T=7,me=V(-30,3,2815),setup=function() local c=S.cat("Cavern","BioluminescentPanther",-49,2824,0,.4) S.fill(V(-47,8,2838),Color3.fromRGB(255,225,200),1,28) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c local sn=V(-56.08,s.g,2835.39) local f=V(.54,0,-.84) local A,B=sn+f*13,sn+f*7.6 c.pos=A S.face(c,sn) if t<2 then local k=t/2 c.pos=A:Lerp(B,k) c.i={State="Move",Speed=2.6,LookYaw=0,LookPitch=-.15} c.mood="Wide" else c.pos=B if t<3 then c.i={State="Crouch",Wiggle=0,LookYaw=math.sin(t*3)*.15,LookPitch=.1} c.mood="Wide" elseif t<4.2 then c.i={State="Idle",Paw=.75+math.sin(seg(t,3.2,4)*math.pi*2)*.35,LookYaw=0,LookPitch=0} c.mood="Wide" else c.i={State="Sit",LookYaw=-.35,LookPitch=0,TailWag=.3} c.mood="Laugh" S.at("h",t,4.5,function() S.heart(c,0) end) end end end,
 cam=function(s,t) local k=ease(t/7) local m=V(-54,0,2832) return CFrame.lookAt(m+V(12.5-k,3.2,8.5),m+V(1-k*.7,3,-.8+k*.6)),40 end}
S.scenes.nap={T=6,me=V(-30,3,3800),setup=function() local c=S.cat("Sky","CelestialAngora",-66,3815,0,.36,nil,5.2) return {c=c} end,step=function(s,t) local c=s.c c.yaw=2.2 c.i={State="Sleep",Nap="Curl"} c.shut=true c.y=math.sin(t*1.3)*.05 end,cam=function(s,t) local k=t/6 return CFrame.lookAt(V(-50-k*1.5,7.4,3801+k),V(-65,4.6,3815)),36 end}
S.scenes.wash={T=6,me=V(0,3,1470),setup=function() local c=S.cat("CrystalGarden","OpalCat",-5,1499,0,.42) return {c=c,g=c.pos.Y} end,step=function(s,t) local c=s.c c.yaw=S.lookYaw(c.pos,V(0,0,1482))+.25 if t<2 then c.i={State="Sit",Paw=2.1,Head=V(-.1+math.sin(t*9)*.09,0,0)} c.mood=nil c.shut=true elseif t<4 then c.i={State="Sit",Paw=2.5+math.sin(t*7)*.22,Head=V(0,0,.12)} c.mood="Happy" else c.i={State="Sit",LookYaw=0,LookPitch=.05} c.mood="Happy" end end,cam=function(s,t) local k=t/6 return CFrame.lookAt(V(1.5-k,s.g+3.2,1482.5+k),V(-3.6,s.g+3.7,1499)),36 end}
S.scenes.xmas={T=6,me=V(0,3,780),setup=function() local c=S.cat("CatMeadow","GingerbreadCat",7,804,0,.42) local e=S.cat("CatMeadow","PeppermintCat",-8,806,0,.36) S.fill(V(0,8,794),nil,.6,26) return {c=c,e=e,g=c.pos.Y} end,step=function(s,t) local c,e=s.c,s.e local cam=V(0,0,785) local g=s.g c.yaw=S.lookYaw(V(4,g,803),cam) local a,b=V(9,g,804),V(3.2,g,802) c.pos=a c.i={State="Crouch"} if S.hop(c,a,b,t,.4,.6,2.6) then S.face(c,b) c.mood="Laugh" elseif t>=1 then c.pos=b c.i={State="Sit",LookYaw=t<2.2 and .5 or 0,LookPitch=t<2.2 and .3 or .05,TailWag=.3} c.mood=t<2.2 and "Wide" or "Happy" end
  local ea,eb=V(-8.5,g,805),V(-3.4,g,801.4) e.pos=ea e.yaw=S.lookYaw(eb,cam) e.i={State="Crouch",Wiggle=1} if S.hop(e,ea,eb,t,1.1,.6,2.4) then S.face(e,eb) e.mood="Laugh" elseif t>=1.7 then e.pos=eb e.i={State="Sit",LookYaw=t<2.8 and -.5 or 0,LookPitch=0,TailWag=.35} e.mood=t<2.8 and "Laugh" or "Happy" end end,cam=function(s,t) local k=t/6 return CFrame.lookAt(V(-1+k,s.g+3,784+k*1.5),V(0,s.g+5,804)),42 end}
local function shot(n,ts) end
S.go("king") S.t=3.4 return S.err or "fine"

-- [Client] piece 6
local S=_G.S local V=Vector3.new
function S.steam(at) local p=S.part(nil,V(5,.3,5),Color3.new(1,1,1)) p.Transparency=1 p.Position=at local e=Instance.new("ParticleEmitter") e.Texture="rbxasset://textures/particles/smoke_main.dds" e.Size=NumberSequence.new({NumberSequenceKeypoint.new(0,1),NumberSequenceKeypoint.new(1,3.5)}) e.Transparency=NumberSequence.new({NumberSequenceKeypoint.new(0,1),NumberSequenceKeypoint.new(.3,.8),NumberSequenceKeypoint.new(1,1)}) e.Lifetime=NumberRange.new(2,3) e.Rate=7 e.Speed=NumberRange.new(1.5,2.5) e.SpreadAngle=Vector2.new(12,12) e.LightEmission=.4 e.Parent=p end
local X,Z,Y=-49.6,3498.2,-.5
local sp=S.scenes.spa sp.setup=function() local c=S.cat("Volcanic","CinderLion",X,Z,0,.42,nil,Y) S.fill(V(-41,7,3491),Color3.fromRGB(255,205,170),1.6,24) S.steam(V(X,2.2,Z)) return {c=c} end
sp.step=function(s,t) local c=s.c c.yaw=S.lookYaw(c.pos,V(-35,0,3485)) c.i={State="Sit",Head=V(math.sin(t*1.5)*.05,0,math.sin(t*1.9)*.12),LookYaw=0,LookPitch=.08} c.shut=t<1.6 c.mood=t>1.6 and (t>3.4 and "Laugh" or "Happy") or nil for j=0,14 do S.at("r"..j,t,j*.4,function() S.ring(V(X,2.0,Z),3.2,1.4) end) end S.at("h",t,2.2,function() S.heart(c,1) end) end
sp.cam=function(s,t) local k=t/6 return CFrame.lookAt(V(-37-k,6.2,3486.5+k),V(X,3,Z)),38 end
local n=S.scenes.nap n.setup=function() return {c=S.cat("Sky","GoldenSuncat",-65.6,3815,0,.36,nil,4.9)} end n.me=V(-30,3,3830)
n.step=function(s,t) local c=s.c c.yaw=S.yaw or -.9 c.i={State="Sleep",Nap="Curl"} c.shut=true c.y=math.sin(t*1.3)*.05 end
n.cam=function(s,t) local k=t/6 return CFrame.lookAt(V(-47-k*1.5,6.8,3819-k),V(-64,4.4,3815.6)),38 end
S.go("spa") S.t=1.8 return S.err or "fine"

-- [Client] piece 7
local S=_G.S local V=Vector3.new
S.scenes.nap.cam=function(s,t) local k=t/6 return CFrame.lookAt(V(-47-k*1.5,6.8,3813-k),V(-65,4.6,3816)),36 end S.yaw=-1.67+1.7
S.scenes.spa.setup=function() local X,Z,Y=-49.6,3498.2,-.5 local c=S.cat("Volcanic","CinderLion",X,Z,0,.42,nil,Y) S.fill(V(-42,8,3492),Color3.fromRGB(255,205,170),.75,24) S.steam(V(X,2.2,Z)) return {c=c} end
S.go("nap") task.wait(1.2) S.hold=false
local o={} for _,c in workspace:GetChildren() do table.insert(o,c.Name) end local b=game:GetService("CollectionService"):GetAllTags() return table.concat(o,",").." TAGS "..table.concat(b,",")

-- [Client] piece 8
local S=_G.S local V=Vector3.new local o={}
local L={} for _,m in workspace.Map.Decorations.Sky:GetDescendants() do if m.Name=="SkyCloudNap" then table.insert(L,m:GetPivot()) table.insert(o,tostring(m:GetPivot())) end end
local base for _,p in L do if (p.Position-V(-65,p.Y,3816)).Magnitude<5 then base=p end end
S.napcat=base:PointToObjectSpace(V(-65.6,4.6,3815)) S.napcam=base:PointToObjectSpace(V(-47,6.8,3816)) S.naplook=base:PointToObjectSpace(V(-65,4.4,3815.6)) S.naps=L
for i,p in L do table.insert(o,i.." cat "..tostring(p*S.napcat).." cam "..tostring(p*S.napcam)) end return table.concat(o,"\n")

-- [Client] piece 9
local S=_G.S local V=Vector3.new local n=S.scenes.nap local p=S.naps[2] local g=p*S.napcat local cam=p*S.napcam
n.me=V(35,3,3725) n.setup=function() return {c=S.cat("Sky","GoldenSuncat",g.X,g.Z,0,.36,nil,g.Y)} end
n.step=function(s,t) local c=s.c c.yaw=S.lookYaw(g,cam) c.i={State="Sleep",Nap="Paws"} c.shut=true c.y=math.sin(t*1.3)*.05 end
n.cam=function(s,t) return CFrame.lookAt(cam+V(t*.2,-.6,0),p*S.naplook+V(0,.4,0)),36 end S.go("nap") task.wait(1.5) return S.err or "fine"

-- [Client] piece 10
local S=_G.S local V=Vector3.new local C=require(game.ReplicatedStorage.Shared.Config) local o={"BathY "..tostring(C.House.Cats.BathY)} local H=S.H for _,m in workspace.Map.PlayerPlots.Plot1.HouseInside.Furniture:GetChildren() do if m:IsA("Model") then local p=H:ToObjectSpace(m:GetPivot()) table.insert(o,string.format("%s %.1f %.1f %.1f yaw %.1f hx %s sc %.2f",m.Name,p.X,p.Y,p.Z,math.deg(select(2,p:ToEulerAnglesYXZ())),tostring(m:GetAttribute("HX")),m:GetScale())) end end
local pl=workspace.Map.PlayerPlots.Plot2 for _,c in pl:GetChildren() do local p=c:IsA("Model") and c:GetPivot() or c:IsA("BasePart") and c.CFrame if p then table.insert(o,"P2 "..c.Name.." "..tostring(p.Position)) end end
table.insert(o,"wheel attrs "..game.HttpService:JSONEncode(pl.CatWheel:GetAttributes())) for _,c in pl.CatWheel:GetChildren() do table.insert(o,c.Name.." "..c.ClassName) end
return table.concat(o,"\n")

-- [Client] piece 11
local S=_G.S local V=Vector3.new local seg,ease=S.seg,S.ease local H=S.H local W=Color3.new(1,1,1)
local fy=.15 local function h(x,y,z) return H*V(x,y+fy,z) end
S.scenes.yarn={T=6,me=h(26,3,2),setup=function() local a=h(24,0,-12) local c=S.cat("CatMeadow","ButtercupKitten",a.X,a.Z,0,.32,nil,a.Y) return {c=c,b=S.yarn(1.5)} end,
 step=function(s,t) local c=s.c local a,b1,b2=h(25,0,-13),h(20,0,-10.5),h(15.6,0,-8.5) local cam=h(17,0,6)
  local bp local r=.75 if t<1.9 then local k=t/1.9 bp=h(23-8.6*(1-(1-k)^2),0,-11.6+4*k) bp+=V(0,r+math.abs(math.sin(k*math.pi*3))*1.5*(1-k),0) else bp=h(14.4,0,-7.6)+V(0,r,0) end
  c.pos=a S.face(c,bp) c.i={State="Crouch",Wiggle=1} c.mood="Wide"
  if t>.35 and t<1.05 then S.walk(c,a,b1,t,.35,1.05) c.mood="Wide" elseif t>=1.05 and t<2 then c.pos=b1 S.face(c,bp) c.i={State="Crouch",Wiggle=1,TailWag=.5,TailHz=1.6} elseif S.hop(c,b1,b2,t,2,.5,2.6) then S.face(c,b2) c.mood="Laugh" elseif t>=2.5 then c.pos=b2 
   if t<3.5 then S.face(c,h(14.4,0,-7.6)) local w=math.sin(t*16)*.25*(1-seg(t,2.6,3.5)) bp+=V(w,0,-w) c.i={State="Crouch",Wiggle=.6} c.mood="Laugh" else c.yaw=S.lookYaw(b2,cam) c.i={State="Loaf",LookYaw=0,LookPitch=.05,TailWag=.3} c.mood="Happy" S.at("h",t,3.9,function() S.heart(c,.5) end) end end
  if s.lp then local d=bp-s.lp s.rot=CFrame.Angles(d.Z/r,0,-d.X/r)*(s.rot or CFrame.new()) end s.lp=bp s.b(CFrame.new(bp)*(s.rot or CFrame.new())) end,
 cam=function(s,t) local k=ease(seg(t,.4,3)) return CFrame.lookAt(h(19-k*2.5,3.4,4.5-k*2),h(20-k*5,2,-10.5+k*1.8)),40 end}
S.scenes.bath={T=6,me=h(-10,3,10),setup=function() local a=h(-23.8,1.0,20.3) local c=S.cat("Tokyo","MochiCat",a.X,a.Z,0,.34,nil,a.Y) local f={} for i=1,14 do local p=S.part(Enum.PartType.Ball,V(1,1,1)*(.75+(i%3)*.28),i%4==0 and Color3.fromRGB(255,226,240) or W) p.CastShadow=false f[i]=p end return {c=c,f=f,y=a.Y} end,
 step=function(s,t) local c=s.c c.yaw=S.lookYaw(c.pos,h(-20.5,0,9)) c.i={State="Sit",Head=V(0,0,math.sin(t*2.4)*.14),LookYaw=0,LookPitch=.05} c.mood=(t%3.2)>1.7 and "Laugh" or "Happy" if t>3.5 and t<4.4 then c.shake=math.sin(seg(t,3.5,4.4)*math.pi)^.5 c.mood="Happy" for j=0,4 do S.at("s"..j,t,3.55+j*.15,function() S.burst(c.pos+V(0,4.2,0),Color3.fromRGB(190,232,255),.5,18,9,22,V(2,1,2)) end) end end end,
 after=function(s,t) local c=s.c local e=c.m:FindFirstChild("EyeClosed",true) local f=CFrame.Angles(0,c.yaw,0) local k=c.scale local top=e and e.Position-f.LookVector*2.6*k+V(0,3.3*k,0) or c.pos+V(0,5,0)
  for i,p in s.f do local a=i*2.4 if i<=5 then p.Position=top+f*V(math.cos(a)*1.5,.15+(i%2)*.5,math.sin(a)*1.3)*k*1.0 else local w=h(-23.6,3.85,20.3) p.Position=w+H:VectorToWorldSpace(V(math.cos(a)*(2.5+(i%3)*.5),math.sin(t*1.5+i)*.06,math.sin(a)*1.5)) end end
  for j=0,11 do S.at("b"..j,t,j*.5,function() S.burst(h(-23.6+math.cos(j*2.4)*2.6,4.4,19.6),Color3.fromRGB(235,248,255),.45,4,3,-2,V(1,.3,1),1.6) end) end end,
 cam=function(s,t) local k=t/6 return CFrame.lookAt(h(-19.5-k,6.4,9.5+k*.8),h(-23,4.3,20.3)),40 end}
S.scenes.wheel={T=5,me=V(-85,3,20),setup=function() end,step=function() end,cam=function(s,t) local k=t/5 return CFrame.lookAt(V(-88.5+k,5,28-k),V(-100,6.6,41)),44 end}
S.go("yarn") S.t=2.6 return S.err or "fine"

-- [Client] piece 12
local S=_G.S local V=Vector3.new local seg,ease=S.seg,S.ease
S.scenes.wheel.me=V(-70,3,25) S.scenes.wheel.cam=function(s,t) local k=t/5 return CFrame.lookAt(V(-81.5+k,5.6,33.5+k*1.5),V(-99,6.6,40.6)),40 end
local nb=S.scenes.bath.setup S.scenes.bath.setup=function() local s=nb() s.c.pos+=V(0,.45,0) s.c.home[1]=s.c.pos for i,p in s.f do if i<=5 then p.Size*=.72 end end return s end
S.scenes.bed={T=7,me=V(-85,3,75),setup=function() local g=S.ground(-130,55,20,true) local s={g=g} s.a=S.cat("CatMeadow","Mother_CatMeadow",-130,55,0,.5,nil,g) s.k=S.cat("CatMeadow","PebbleKitten",-126,57.5,0,.3,nil,g) s.k2=S.cat("CatMeadow","DaisyKitten",-126,52,0,.3,nil,g) S.fill(V(-119,g+6,55),Color3.fromRGB(255,205,150),.45,24) return s end,
 step=function(s,t) local cam=V(-112,0,56) s.a.yaw=S.lookYaw(s.a.pos,cam) s.a.i={State="Sleep",Nap="Paws"} s.a.shut=true
  local k=s.k k.yaw=S.lookYaw(k.pos,cam)+.2 if t<2.6 then k.i={State="Sleep",Nap="Paws"} k.shut=true elseif t<5.2 then local q=math.sin(seg(t,3,4.6)*math.pi) k.i={State="Loaf",Head=V(q*.4,0,0),LookYaw=0,LookPitch=.05} k.mood=q>.15 and "Yawn" or "Sleepy" k.shut=q>.3 else k.i={State="Sleep",Nap="Paws"} k.shut=true end
  local d=s.k2 d.yaw=S.lookYaw(d.pos,cam)-.3 d.i={State="Sleep",Nap="Paws"} d.shut=true end,
 cam=function(s,t) local k=t/7 return CFrame.lookAt(V(-111.5-k*2,s.g+4.2,56),V(-127,s.g+1.9,55)),36 end}
S.go("wheel") return S.err or "fine"

-- [Client] piece 13
local S=_G.S local go=S.go local B=workspace.Boxes local BB=workspace:FindFirstChild("BoxBeams")
S.go=function(n) local hide=n=="snail" or n=="moon" or n=="mama" B.Parent=hide and game.ReplicatedStorage or workspace if BB then BB.Parent=B.Parent end go(n) if n=="nap" then for _,m in workspace.Map.Decorations.Sky:GetDescendants() do if m.Name=="SkyCloudStorm" then for _,p in m:GetDescendants() do if p:IsA("BasePart") then p.LocalTransparencyModifier=1 p.CastShadow=false elseif p:IsA("Light") then p.Enabled=false end end end end end return S.err or "fine" end
return S.go("mama")

-- [Client] piece 14
local S=_G.S local V=Vector3.new local seg,ease=S.seg,S.ease local P=game.Players.LocalPlayer
game:GetService("ProximityPromptService").Enabled=false
local function off(d) if d:IsA("BillboardGui") and d.Name~="Heart" then d.Enabled=false d:GetPropertyChangedSignal("Enabled"):Connect(function() if d.Enabled then d.Enabled=false end end) end end
local n=0 for _,r in {workspace,P.PlayerGui} do for _,d in r:GetDescendants() do if d:IsA("BillboardGui") then n+=1 off(d) end end r.DescendantAdded:Connect(function(d) if d:IsA("BillboardGui") then task.defer(off,d) end end) end
local M=S.scenes.mama M.me=V(0,3,275)
M.setup=function() local s={} s.m=S.cat("CatMeadow","Mother_CatMeadow",0,300,math.pi,.5) s.k={} for i,n in {"DaisyKitten","MossKitten","PebbleKitten"} do s.k[i]=S.cat("CatMeadow",n,0,296-i*4,math.pi,.3) end s.g=s.m.pos.Y return s end
local off3={V(4.2,0,.6),V(-4,0,-.8),V(6.6,0,-4.5)}
M.step=function(s,t) local v=4.6 local g=s.g s.m.pos=V(0,g,296+v*t) s.m.yaw=math.pi s.m.i={State="Move",Speed=v,LookYaw=(t>1.6 and t<3.4) and -.6 or 0,LookPitch=(t>1.6 and t<3.4) and -.15 or 0} s.m.mood="Happy"
 for i,c in s.k do local w=t*1.4+i*1.6 c.pos=off3[i]+V(math.sin(w)*.5,g,296+v*t) c.yaw=math.pi+math.cos(w)*.16 c.i={State="Move",Speed=v,TailWag=.2} if i~=2 then local h=(t*1.3+i*.3)%1 c.y=math.sin(h*math.pi)*1.3 if c.y>.15 then c.i={State="Leap",Airborne=true} end c.mood="Laugh" else c.mood="Happy" end end end
M.cam=function(s,t) local z=296+4.6*t return CFrame.lookAt(V(5,s.g+3,z+21),V(1.2,s.g+4.2,z-2)),40 end
local sn=S.scenes.snail.step S.scenes.snail.step=function(s,t) sn(s,t) if t>=4.2 then local c=s.c local a=S.lookYaw(c.pos,V(-42,0,2840)) local k=ease(seg(t,4.2,4.8)) local b=S.lookYaw(c.pos,V(-56.08,0,2835.39)) local d=(a-b+math.pi)%(2*math.pi)-math.pi c.yaw=b+d*k*.8 c.i.LookYaw=0 end end
S.scenes.lucky.cam=function(s,t) local k=t/5 return CFrame.lookAt(V(.5-k,s.g+2.2,4824+k),V(.9-k*.5,s.g+6.6,4842)),52 end
local kg=S.scenes.king.step S.scenes.king.step=function(s,t) kg(s,t) if t<1.6 then s.c.mood="Happy" end end
local ms=S.scenes.moon.step S.scenes.moon.step=function(s,t) ms(s,t) if t>=2.15 then local k=ease(seg(t,2.15,3.95)) s.c.pos+=V(-4.5*k,0,0) if t>4.1 then s.c.yaw=S.lookYaw(s.c.pos,V(-3,0,4340)) end end end
S.scenes.moon.cam=function(s,t) local k=ease(seg(t,.3,4)) return CFrame.lookAt(V(2-k*5,s.g+3,4337+k*2),V(7-k*13,s.g+4.2-k*.4+s.c.y*.5,4360)),44 end
S.scenes.bed.step=function(s,t) local cam=V(-112,0,56) s.a.yaw=S.lookYaw(s.a.pos,cam) s.a.i={State="Sleep",Nap="Paws"} s.a.shut=true local k=s.k k.yaw=S.lookYaw(k.pos,cam)+.2 if t<2.2 then k.i={State="Sleep",Nap="Paws"} k.shut=true elseif t<5 then local q=math.sin(seg(t,2.5,4)*math.pi) k.i={State="Loaf",Head=V(q*.4,0,0),LookYaw=0,LookPitch=.05} k.shut=q>.3 or t<2.7 or t>4.6 k.mood=q>.15 and "Yawn" or (t>=4 and "Happy" or nil) else k.i={State="Sleep",Nap="Paws"} k.shut=true end local d=s.k2 d.yaw=S.lookYaw(d.pos,cam)-.3 d.i={State="Sleep",Nap="Paws"} d.shut=true end
return n.." "..S.go("mama")

-- [Client] piece 15
local S=_G.S local V=Vector3.new local o={} S.go("lucky") task.wait(1.2)
local cam=workspace.CurrentCamera
for _,d in workspace:GetDescendants() do if d:IsA("ParticleEmitter") or d:IsA("Beam") or (d:IsA("BasePart") and d.Material==Enum.Material.Neon) then local p=d:IsA("BasePart") and d.Position or d.Parent and (d.Parent:IsA("BasePart") and d.Parent.Position or d.Parent:IsA("Attachment") and d.Parent.WorldPosition) if p and (p-cam.CFrame.Position).Magnitude<70 then local v,on=cam:WorldToViewportPoint(p) if on and v.X>480 and v.X<950 and v.Y<430 then table.insert(o,string.format("%s %s %d,%d d%d",d.ClassName,d:GetFullName(),v.X,v.Y,v.Z)) end end end end
local M=S.scenes.mama M.cam=function(s,t) local z=296+4.6*t return CFrame.lookAt(V(1.2,s.g+3,z+22),V(.9,s.g+4.2,z-2)),40 end
local l={} for _,d in workspace.Map.Decorations.Galaxy:GetDescendants() do if d:IsA("Model") and d.Name:lower():find("lamp") then local p=d:GetPivot().Position if (p-V(3,p.Y,4358)).Magnitude<22 then table.insert(l,d:GetFullName().." "..tostring(p)) end end end
return table.concat(o,"\n",1,math.min(#o,40)).."\n--"..table.concat(l,"\n")

-- [Client] piece 16
local S=_G.S for _,d in game.Players.LocalPlayer.Character:GetDescendants() do if d:IsA("ParticleEmitter") or d:IsA("Fire") or d:IsA("Smoke") or d:IsA("Sparkles") or d:IsA("Light") or d:IsA("Beam") or d:IsA("Trail") then d.Enabled=false if d:IsA("ParticleEmitter") then d:Clear() end end end
for _,d in workspace.Map.Decorations.Galaxy:GetDescendants() do if d.Name=="GalaxyLamp" and (d:GetPivot().Position-Vector3.new(-4.27,0,4362)).Magnitude<4 then for _,p in d:GetDescendants() do if p:IsA("BasePart") then p.LocalTransparencyModifier=1 p.CastShadow=false elseif p:IsA("Light") then p.Enabled=false end end end end
return S.go("mama")

-- [Client] last piece: these four a bit wider, so crown, orange and jumps stay in the picture
local S=_G.S for n,a in {king={3,7},bath={3.5,6},snow={3.5,6},yarn={3.5,7}} do local sc=S.scenes[n] local c=sc.cam sc.cam=function(s,t) local cf,f=c(s,t) return cf*CFrame.Angles(math.rad(a[1]),0,0),(f or sc.fov or 40)+a[2] end end
