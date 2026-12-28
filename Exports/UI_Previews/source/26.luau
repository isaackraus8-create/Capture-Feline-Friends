local P=game.Players.LocalPlayer local s=P.ZzK3.Source local function rep(a,b) local i,j=s:find(a,1,true) assert(i,a) s=s:sub(1,i-1)..b..s:sub(j+1) end
rep('{"JungleTotem",.18,1.0,80,130,200,4}','{"JungleTotem",.51,1.0,80,125,200,4}') rep('{"ParrotRed",.51,.99,70,75,200,4}','{"JungleFlowers",.19,1.01,90,60,30,4}') rep('{"VolcanoBig",.84,.95,330,240,0,2}','{"VolcanoBig",.84,1.0,330,240,0,2}')
rep('new("Frame",{AnchorPoint=A5,Position=S(.985,.07)','if not t.roof then new("Frame",{AnchorPoint=A5,Position=S(.985,.07)') rep('Transparency=.55,ApplyStrokeMode=Enum.ApplyStrokeMode.Border})})','Transparency=.55,ApplyStrokeMode=Enum.ApplyStrokeMode.Border})}) end')
rep('local t=T[zone] Z.scene(ct','local t=T[zone] new("Frame",{Name="Top",Position=U(-19,-14),Size=UDim2.new(1,38,0,60),BackgroundColor3=t.roof or t[1],BorderSizePixel=0,ZIndex=0,Parent=ct}) Z.scene(ct')
rep('local ORDER=',[==[
-- Cat ears that grow out of a shape. w,h: its size, r: its corner radius, rim: its outline. Each ear's foot is worked out from the curve of the edge
-- where it stands, sunk well under the outline, and leans outward with the curve. When it flicks it turns about its foot.
function Z.ears(f,w,h,r,rim,size,o) o=o or {} local inner=o.inner or rgb(255,190,212) r=math.min(r,w/2,h/2)
	for _,q in {-1,1} do local fromEdge=o.at or math.min(w*.24,r*.62+size*.18) local dy,ang=0,0
		if fromEdge<r then local dx=r-fromEdge dy=r-math.sqrt(r*r-dx*dx) ang=math.deg(math.asin(dx/r))*.62 end
		local foot=new("Frame",{Name="Ear",BackgroundTransparency=1,AnchorPoint=A5,Position=UDim2.new(q<0 and 0 or 1,-q*fromEdge,0,dy+size*.26),Size=U(size*2,size*2),Rotation=q*ang,ZIndex=-1,Parent=f}) -- (its centre is the foot, so it turns about it)
		local e=new("ImageLabel",{BackgroundTransparency=1,Image=K.Images.Ear,ImageColor3=rim,AnchorPoint=V(.5,1),Position=S(.5,.5),Size=U(size*1.18,size*1.18),ZIndex=-1,Parent=foot}) new("ImageLabel",{BackgroundTransparency=1,Image=K.Images.Ear,ImageColor3=inner,AnchorPoint=A5,Position=S(.5,.5),Size=S(.6,.6),ZIndex=-1,Parent=e})
		local every=3.6+q*.8 Fx.Loop(foot,function(_,t) local p=t%every foot.Rotation=q*ang+(p<.5 and math.sin(p*8*math.pi)*(1-p*2)*7 or 0) end) end end
local ORDER=]==])
P.ZzK3:Destroy() local m=Instance.new("ModuleScript") m.Name="ZzK3" m.Source=s m.Parent=P local Z=require(m) local K,new=Z.K,Z.new local W=Color3.new(1,1,1)
local gui=Z.stage() new("Frame",{Size=UDim2.fromScale(1,1),BackgroundColor3=Color3.fromRGB(150,190,170),ZIndex=-50,Parent=gui})
new("ImageLabel",{BackgroundTransparency=.5,BackgroundColor3=Color3.new(),Image=K.Images.Ear,Position=UDim2.fromOffset(20,80),Size=UDim2.fromOffset(200,200),Parent=gui})
local function sh(x,y,w,h,r,c,size,old) local rim=Z.dark(c):Lerp(c,.2) local f=Z.panel(gui,{Position=UDim2.fromOffset(x,y),Size=UDim2.fromOffset(w,h),ZIndex=3},c,{corner=r,rim=5,dark=rim}) if old then local e=K.CatEars(rim,Color3.fromRGB(255,196,214),size) for _,q in e:GetDescendants() do if q:IsA("GuiObject") then q.ZIndex=q.Name=="Inner" and -1 or -2 end end e.ZIndex=-1 e.Parent=f else Z.ears(f,w,h,r,rim,size) end end
for i=0,1 do local y=140+i*280 sh(280,y,130,130,65,Color3.fromRGB(255,140,180),46,i==0) sh(480,y,150,150,42,Color3.fromRGB(130,206,240),56,i==0) sh(700,y,320,100,50,Color3.fromRGB(255,130,150),52,i==0) end
local win=K.Window("ZzOld","Window",Color3.fromRGB(255,140,180),Color3.fromRGB(190,60,110),Vector2.new(260,200),gui) win.Visible=true win.Position=UDim2.new(0,1190,0,300)
task.wait(1.5) return "ok"