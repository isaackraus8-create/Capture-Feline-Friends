local P=game.Players.LocalPlayer local s=P.ZzK3.Source local function rep(a,b) local i,j=s:find(a,1,true) assert(i,a) s=s:sub(1,i-1)..b..s:sub(j+1) end
rep('if x<half*.93 then x=math.min(half*.93,w*.3)','if x<half*1.2 then x=math.min(half*1.2,w*.33)')
P.ZzK3:Destroy() local m=Instance.new("ModuleScript") m.Name="ZzK3" m.Source=s m.Parent=P local Z=require(m) local K,new=Z.K,Z.new local rgb=Color3.fromRGB
local gui=Z.stage() new("Frame",{Size=UDim2.fromScale(1,1),BackgroundColor3=rgb(150,190,170),ZIndex=-50,Parent=gui})
local function sh(x,y,w,h,r,c,size,rimw) local f=Z.panel(gui,{Position=UDim2.fromOffset(x,y),Size=UDim2.fromOffset(w,h),ZIndex=3},c,{corner=r,rim=rimw or 5}) Z.ears(f,w,h,r,c:Lerp(Color3.new(1,1,1),.25),size,{rim=Z.dark(c)}) end
sh(100,140,130,130,65,rgb(255,140,180),54) sh(300,140,150,150,42,rgb(130,206,240),60) sh(520,140,320,100,50,rgb(255,130,150),56) sh(900,140,320,64,32,rgb(255,206,90),44)
sh(100,420,46,46,23,rgb(255,140,180),21,3.5) sh(180,420,46,46,23,rgb(178,150,250),21,3.5) sh(260,420,46,46,23,rgb(120,190,250),21,3.5) sh(360,410,78,78,22,rgb(255,170,196),32,4) sh(460,410,78,78,22,rgb(130,206,240),32,4) sh(580,420,180,54,27,rgb(255,130,150),32,4) sh(800,420,62,62,31,rgb(255,206,90),27,3.5) sh(960,420,130,130,20,rgb(120,214,160),50,5)
task.wait(1.5) return "ok"