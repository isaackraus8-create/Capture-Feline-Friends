local P=game.Players.LocalPlayer local s=P.ZzK3.Source local function rep(a,b) local i,j=s:find(a,1,true) assert(i,a) s=s:sub(1,i-1)..b..s:sub(j+1) end
local i=s:find("local ang=o.ang or 31",1,true) local j=select(2,s:find("local px,py=x+math.sin(a)*deep,y+math.cos(a)*deep",i,true))
s=s:sub(1,i-1)..[==[local ang=o.ang or 31 local a=math.rad(ang) local x=r-r*math.sin(a) local half=pic*.44
		if x<half*.93 then x=math.min(half*.93,w*.3) ang=x<r and math.deg(math.asin((r-x)/r)) or 0 a=math.rad(ang) end local y=x<r and r-r*math.cos(a) or 0
		-- how far the lower outside end of the foot would stick out of the curve decides how deep it goes
		local tilt=math.rad(math.max(14,ang*.8)) local ox,oy=x-half*math.cos(tilt),y+half*math.sin(tilt) local edge=ox>=r and 0 or (ox<=0 and r or r-math.sqrt(math.max(0,r*r-(r-ox)^2)))
		local deep=math.clamp(edge-oy,0,size*.3)+pic*.115+4 ang=math.max(14,ang*.8)
		local px,py=x,y+deep]==]..s:sub(j+1)
rep('Rotation=q*ang*(o.up or .8)','Rotation=q*ang') rep('Size=S(.8,.8),ZIndex=2','Size=S(.84,.84),ZIndex=2') rep('Position=S(.5,.56),Size=S(.5,.5)','Position=S(.5,.545),Size=S(.54,.54)')
P.ZzK3:Destroy() local m=Instance.new("ModuleScript") m.Name="ZzK3" m.Source=s m.Parent=P local Z=require(m) local K,new=Z.K,Z.new local rgb=Color3.fromRGB
local gui=Z.stage() new("Frame",{Size=UDim2.fromScale(1,1),BackgroundColor3=rgb(150,190,170),ZIndex=-50,Parent=gui})
local function sh(x,y,w,h,r,c,size,rimw) local f=Z.panel(gui,{Position=UDim2.fromOffset(x,y),Size=UDim2.fromOffset(w,h),ZIndex=3},c,{corner=r,rim=rimw or 5}) Z.ears(f,w,h,r,c:Lerp(Color3.new(1,1,1),.25),size,{rim=Z.dark(c)}) end
sh(100,140,130,130,65,rgb(255,140,180),60) sh(300,140,150,150,42,rgb(130,206,240),62) sh(520,140,320,100,50,rgb(255,130,150),58) sh(900,140,320,64,32,rgb(255,206,90),46)
sh(100,420,46,46,23,rgb(255,140,180),25,3.5) sh(180,420,46,46,23,rgb(178,150,250),25,3.5) sh(260,420,46,46,23,rgb(120,190,250),25,3.5) sh(360,410,78,78,22,rgb(255,170,196),34,4) sh(460,410,78,78,22,rgb(130,206,240),34,4) sh(580,420,180,54,27,rgb(255,130,150),34,4) sh(800,420,62,62,31,rgb(255,206,90),31,3.5) sh(960,420,130,130,20,rgb(120,214,160),52,5)
task.wait(1.5) return "ok"