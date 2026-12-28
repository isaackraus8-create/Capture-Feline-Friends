local P=game.Players.LocalPlayer local s=P.ZzK3.Source local function rep(a,b) local i,j=s:find(a,1,true) assert(i,a) s=s:sub(1,i-1)..b..s:sub(j+1) end
rep('+pic*.115+4','+pic*.115+4+(y<1 and size*.13 or size*.03)')
P.ZzK3:Destroy() local m=Instance.new("ModuleScript") m.Name="ZzK3" m.Source=s m.Parent=P local Z=require(m) local K,new=Z.K,Z.new local rgb=Color3.fromRGB local W=Color3.new(1,1,1) local U=UDim2.fromOffset
local gui=Z.stage() new("Frame",{Size=UDim2.fromScale(1,1),BackgroundColor3=rgb(206,236,250),ZIndex=-50,Parent=gui})
local function sh(x,y,w,h,r,c,size,rimw,icon,txt) local f=Z.panel(gui,{Position=U(x,y),Size=U(w,h),ZIndex=3},c,{corner=r,rim=rimw or 5,pattern="Paw",pt=.75}) Z.ears(f,w,h,r,c:Lerp(W,.25),size,{rim=Z.dark(c)}) if icon then K.Icon(icon,{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.fromScale(.82,.82),ZIndex=6,Parent=f}) end if txt then Z.text({AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.new(1,-50,0,h*.5),Text=txt,TextColor3=W,ZIndex=6,Parent=f},Z.dark(c),h>80 and 5 or 3) end end
sh(60,110,170,170,85,rgb(255,206,90),86,6,"Bell") sh(300,110,170,170,85,rgb(255,150,186),86,6,"Shoe") sh(550,110,180,180,48,rgb(255,170,196),78,6,"Bat") sh(810,110,180,180,48,rgb(130,206,240),78,6,"Rod") sh(1080,110,170,170,85,rgb(178,150,250),86,6) 
sh(60,410,470,130,65,rgb(255,130,150),84,6,nil,"Hop off 🐾")
local win=K.Window("ZzW","My Cats",rgb(255,140,180),rgb(190,60,110),Vector2.new(560,270),gui) win.Visible=true win.AnchorPoint=Vector2.new(0,0) win.Position=U(670,460) win.CatEars:Destroy() win.ZIndex=3
local p=new("Frame",{BackgroundTransparency=1,Position=U(670,430),Size=U(560,62),ZIndex=3,Parent=gui}) Z.ears(p,560,62,28,rgb(255,176,206),80,{rim=rgb(190,60,110)})
sh(60,650,48,48,24,rgb(255,140,180),26,3.5) sh(140,650,48,48,24,rgb(178,150,250),26,3.5) sh(230,642,78,78,22,rgb(130,206,240),33,4,"Rod") sh(350,652,190,54,27,rgb(255,130,150),36,4,nil,"Hop off")
task.wait(1.6) return "ok"