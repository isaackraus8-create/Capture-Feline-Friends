local P=game.Players.LocalPlayer local s=P.ZzK3.Source
local i=s:find("function Z.ears",1,true) local j=s:find("local ORDER=",i,true)
s=s:sub(1,i-1)..[==[function Z.ears(f,w,h,r,color,size,o) o=o or {} local inner=o.inner or rgb(255,196,214) r=math.min(r,w/2,h/2) local pic=size*1.18
	for _,q in {-1,1} do local ang=o.ang or 31 local a=math.rad(ang)
		-- the point of the rounded corner that looks "ang" degrees outward, and how deep the foot must go so its two ends are under the outline as well
		local x,y=r-r*math.sin(a),r-r*math.cos(a) local half=pic*.45 local deep=r-math.sqrt(math.max(0,r*r-half*half)) if half>=r then deep=r*.8 end deep=math.min(deep,size*.42)+pic*.115+size*.13
		local px,py=x+math.sin(a)*deep,y+math.cos(a)*deep
		local foot=new("Frame",{Name="Ear",BackgroundTransparency=1,AnchorPoint=A5,Position=UDim2.new(q<0 and 0 or 1,-q*px,0,py),Size=U(pic*2,pic*2),Rotation=q*ang*(o.up or .8),ZIndex=-1,Parent=f})
		local e=new("ImageLabel",{BackgroundTransparency=1,Image=K.Images.Ear,ImageColor3=color,AnchorPoint=V(.5,1),Position=S(.5,.5),Size=U(pic,pic),ZIndex=-1,Parent=foot}) new("ImageLabel",{BackgroundTransparency=1,Image=K.Images.Ear,ImageColor3=inner,AnchorPoint=A5,Position=S(.5,.53),Size=S(.56,.56),ZIndex=-1,Parent=e})
		local every=3.6+q*.8 local r0=foot.Rotation Fx.Loop(foot,function(_,t) local p=t%every foot.Rotation=r0+(p<.5 and math.sin(p*8*math.pi)*(1-p*2)*6 or 0) end) end end
]==]..s:sub(j)
P.ZzK3:Destroy() local m=Instance.new("ModuleScript") m.Name="ZzK3" m.Source=s m.Parent=P local Z=require(m) local K,new=Z.K,Z.new local rgb=Color3.fromRGB
local gui=Z.stage() new("Frame",{Size=UDim2.fromScale(1,1),BackgroundColor3=rgb(150,190,170),ZIndex=-50,Parent=gui})
local function sh(x,y,w,h,r,c,size,rimw) local rim=Z.dark(c) local f=Z.panel(gui,{Position=UDim2.fromOffset(x,y),Size=UDim2.fromOffset(w,h),ZIndex=3},c,{corner=r,rim=rimw or 5,dark=rim}) Z.ears(f,w,h,r,c:Lerp(Color3.new(1,1,1),.12),size) end
sh(100,140,130,130,65,rgb(255,140,180),56) sh(300,140,150,150,42,rgb(130,206,240),66) sh(520,140,320,100,50,rgb(255,130,150),60) sh(900,140,320,64,32,rgb(255,206,90),44)
sh(100,420,46,46,23,rgb(255,140,180),22,3.5) sh(180,420,46,46,23,rgb(178,150,250),22,3.5) sh(260,420,46,46,23,rgb(120,190,250),22,3.5) sh(360,410,78,78,22,rgb(255,170,196),32,4) sh(460,410,78,78,22,rgb(130,206,240),32,4) sh(580,420,180,54,27,rgb(255,130,150),30,4) sh(800,420,62,62,31,rgb(255,206,90),28,3.5) sh(960,420,130,130,20,rgb(120,214,160),50,5)
task.wait(1.5) return "ok"