local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1) local rgb=Color3.fromRGB
local gui=Z.stage() local SEA,SEAD=rgb(92,196,230),rgb(26,104,150)
-- ROD SHOP
local rw,rc=Z.window(gui,"🎣 Rod Shop",SEA,SEAD,Vector2.new(620,640),UDim2.new(.27,0,.5,46),true)
Z.peek(rw,"DaisyKitten",.18,120,rgb(255,244,226),{edge=-29})
local rods=Z.Config.Fishing.Rods
local function rodVp(par,i,props,o) o=o or {} local t=Z.obj("Rods",tostring(i)) if not t then return end local mo=t:Clone() if not mo:IsA("Model") then local m=Instance.new("Model") mo.Parent=m mo=m end
	props.BackgroundTransparency=1 props.Ambient=rgb(210,210,210) props.LightColor=W props.LightDirection=Vector3.new(-1,-1,-1) props.Parent=par local vp=new("ViewportFrame",props) mo.Parent=vp
	local cf,size=mo:GetBoundingBox() local c=cf.Position local cam=new("Camera",{FieldOfView=20,Parent=vp}) vp.CurrentCamera=cam
	-- look along the thinnest side, long side turned to the diagonal
	local ax={{size.X,cf.RightVector},{size.Y,cf.UpVector},{size.Z,cf.LookVector}} table.sort(ax,function(a,b) return a[1]>b[1] end) local long,mid,thin=ax[1][2],ax[2][2],ax[3][2]
	local up=(long+thin:Cross(long)*(o.lean or .75)).Unit local dist=ax[1][1]/2/math.tan(math.rad(10))*(o.far or .8) cam.CFrame=CFrame.lookAt(c+thin*dist,c,up) return vp end
-- the next rod, big
local hero=Z.panel(rc,{Position=UDim2.fromOffset(12,36),Size=UDim2.new(1,-24,0,176),ZIndex=3},rgb(120,214,236),{pattern="Fish",pt=.72,corner=26,top=rgb(190,240,250),bottom=rgb(84,178,226)}) Fx.Rays({Position=UDim2.new(0,130,.5,0),Size=UDim2.fromOffset(290,290),ImageColor3=W,ImageTransparency=.35,Parent=hero},16)
rodVp(hero,4,{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(0,130,.5,-4),Size=UDim2.fromOffset(250,214),ZIndex=5},{far=.72})
Z.ribbon(hero,"New rod!",rgb(255,110,150),UDim2.new(0,78,0,4),UDim2.fromOffset(118,28),{rot=-6,z=7})
Z.text({Position=UDim2.fromOffset(268,20),Size=UDim2.fromOffset(300,38),Text=rods[4].Name,TextColor3=W,ZIndex=5,Parent=hero},SEAD,3.2)
for i,t in {{"🍀 Better luck",.55},{"💪 Stronger pull",.42}} do Z.text({Position=UDim2.fromOffset(282,64+(i-1)*24),Size=UDim2.fromOffset(130,18),Text=t[1],TextXAlignment=Enum.TextXAlignment.Left,TextColor3=W,ZIndex=5,Parent=hero},SEAD,2) for k=1,5 do Fx.Image("Paw",{Position=UDim2.fromOffset(424+(k-1)*26,61+(i-1)*24),Size=UDim2.fromOffset(23,23),ImageColor3=k<=(i==1 and 3 or 2) and rgb(255,222,96) or SEAD,ImageTransparency=k<=(i==1 and 3 or 2) and 0 or .55,ZIndex=5,Parent=hero}) end end
Z.btn(hero,"🔔 1,000",rgb(96,200,120),UDim2.fromOffset(418,142),UDim2.fromOffset(230,46),{shine=true,z=6})
for n,i in {1,2,3,5,6,7,8,9} do local x,y=(n-1)%4,(n-1)//4 local own=i<=3 local lock=i>=8 local c=({rgb(214,176,130),rgb(160,214,120),rgb(255,170,200),rgb(190,160,250),rgb(255,206,90),rgb(130,150,240),rgb(170,180,196),rgb(170,180,196)})[n]
	local f=Z.panel(rc,{Position=UDim2.fromOffset(14+x*146,232+y*168),Size=UDim2.fromOffset(134,152),ZIndex=3},c,{corner=20,pattern="Fish",pt=.72,rim=3.5}) 
	-- hung on two hooks
	for _,s in {.2,.8} do new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(s,0,0,-5),Size=UDim2.fromOffset(9,20),BackgroundColor3=rgb(246,226,180),ZIndex=6,Parent=f},{K.corner(UDim.new(.5,0)),new("UIStroke",{Color=rgb(150,110,60),Thickness=2,ApplyStrokeMode=Enum.ApplyStrokeMode.Border})}) end
	local v=rodVp(f,i,{Position=UDim2.fromOffset(2,-2),Size=UDim2.new(1,-4,0,112),ZIndex=4},{far=.8}) if v and lock then v.Ambient=Color3.new() v.LightColor=Color3.new() v.ImageColor3=rgb(60,60,90) v.ImageTransparency=.4 end
	Z.text({Position=UDim2.fromOffset(6,92),Size=UDim2.new(1,-12,0,18),Text=rods[i].Name,TextColor3=W,ZIndex=5,Parent=f},Z.dark(c),2.2)
	Z.btn(f,own and (i==3 and "In use ✓" or "Use") or "🔔 "..require(game.ReplicatedStorage.Shared.Util).FormatNumber(rods[i].Cost),own and (i==3 and rgb(255,140,176) or C.Lavender) or lock and rgb(150,146,170) or rgb(96,200,120),UDim2.new(.5,0,1,-19),UDim2.new(1,-16,0,28),{z=5}) end
-- FISH MARKET: a stall with an awning
local mw,mc=Z.window(gui,"🐟 Fish Market",rgb(255,140,120),rgb(190,70,64),Vector2.new(620,400),UDim2.new(.75,0,.29,18),true)
local aw=K.Awning(rgb(255,140,120),600,46,6) aw.AnchorPoint=Vector2.new(.5,0) aw.Position=UDim2.new(.5,0,0,-6) aw.Parent=mc
local ice=Z.panel(mc,{Position=UDim2.fromOffset(14,48),Size=UDim2.new(1,-28,0,192),ZIndex=3},rgb(190,232,250),{pattern="Snow",pt=.35,top=rgb(232,248,255),corner=22,dark=rgb(120,180,214)})
local fs={"PhoenixFish","RainbowTrout","MangoPuffer","Moonfish","VoidKoi"} local FB=Z.Config.FishById or {}
for i,id in fs do local r=(FB[id] and FB[id].Rarity) or "Rare" local c=Z.rar(r) local f=new("Frame",{BackgroundTransparency=1,Position=UDim2.fromOffset(10+(i-1)*114,14),Size=UDim2.fromOffset(106,164),Rotation=({-3,2,-1,3,-2})[i],ZIndex=4,Parent=ice})
	new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,58),Size=UDim2.fromOffset(100,84),BackgroundColor3=c,ZIndex=4,Parent=f},{K.corner(UDim.new(.5,0)),K.stroke(Z.dark(c),3),K.gradient(W,c:Lerp(W,.25))})
	local t=Z.obj("Fish",id) if t then Z.cat(t,{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,56),Size=UDim2.fromOffset(120,100),ZIndex=6,Parent=f},{turn=70,zoom=1.15}) end
	Z.text({Position=UDim2.fromOffset(0,104),Size=UDim2.new(1,0,0,18),Text=(FB[id] and FB[id].Name) or id,TextColor3=Z.dark(c),ZIndex=5,Parent=f},W,2)
	local p=new("Frame",{AnchorPoint=Vector2.new(.5,0),Position=UDim2.new(.5,0,0,126),Size=UDim2.fromOffset(88,28),BackgroundColor3=rgb(255,248,214),ZIndex=5,Parent=f},{K.corner(UDim.new(0,9)),K.stroke(C.GoldDark,2)}) Z.text({Position=UDim2.fromOffset(4,4),Size=UDim2.new(1,-8,1,-8),Text="🔔 "..({"98K","31K","2.4K","860","1.2M"})[i],TextColor3=C.GoldText,ZIndex=6,Parent=p}) end
Z.cat("GoldenTabby",{Name="Seller"},{})
Z.btn(mc,"Sell all  🔔 1.33M",rgb(96,200,120),UDim2.new(.5,40,0,280),UDim2.fromOffset(300,52),{shine=true})
Z.face(mc,"PebbleKitten",rgb(255,190,170),UDim2.new(0,82,0,280),92,{z=6}) 
-- ISLAND UNLOCK: a plane ticket
local tk=Z.panel(gui,{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.75,0,.77,30),Size=UDim2.fromOffset(600,250),ZIndex=3},rgb(255,214,120),{pattern="Leaf",pt=.65,corner=26,top=rgb(255,240,190)})
local isl=Z.panel(tk,{Position=UDim2.fromOffset(14,14),Size=UDim2.fromOffset(380,222),ZIndex=3},rgb(94,206,180),{corner=18,top=rgb(130,214,255),rim=3}) Fx.Rays({Position=UDim2.fromScale(.5,.62),Size=UDim2.fromOffset(330,330),ImageColor3=W,ImageTransparency=.45,Parent=isl},18)
Z.cat(Z.obj("FerryPlaces","Tropics"),{Position=UDim2.fromOffset(10,18),Size=UDim2.new(1,-20,1,-10),ZIndex=4,Parent=isl},{zoom=1.25,turn=20,high=.35})
Z.ribbon(tk,"Toucan Tropics",rgb(255,110,150),UDim2.new(0,204,0,14),UDim2.fromOffset(280,40),{rot=-2,z=7})
for k=0,9 do new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromOffset(408,20+k*24),Size=UDim2.fromOffset(5,13),BackgroundColor3=rgb(176,120,40),ZIndex=5,Parent=tk},{K.corner(UDim.new(.5,0))}) end
Z.text({Position=UDim2.fromOffset(426,26),Size=UDim2.fromOffset(160,26),Text="Boat ticket",TextColor3=rgb(150,96,24),ZIndex=5,Parent=tk}) K.Icon("Rod",{Position=UDim2.fromOffset(462,56),Size=UDim2.fromOffset(88,88),Rotation=-8,ZIndex=5,Parent=tk})
Z.btn(tk,"🔔 1.2M",rgb(96,200,120),UDim2.fromOffset(506,196),UDim2.fromOffset(152,52),{shine=true})
for i,t in {{UDim2.new(0,408,0,-2)},{UDim2.new(0,408,1,2)}} do new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=t[1],Size=UDim2.fromOffset(30,30),BackgroundColor3=rgb(176,120,40),ZIndex=8,Parent=tk},{K.corner(UDim.new(.5,0))}) end
task.wait(1.2) return tostring(FB.PhoenixFish~=nil).." "..tostring(Z.Config.Fishing.UnlockCost)