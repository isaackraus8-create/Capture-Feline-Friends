local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1) local rgb=Color3.fromRGB
local gui=Z.stage() local O,OD=rgb(255,166,96),rgb(176,88,30)
-- FURNITURE SHOP: a doll house, rooms as side tabs, pieces standing on shelves
local fw,fc=Z.window(gui,"🏠 Furniture Shop",O,OD,Vector2.new(690,560),UDim2.new(.29,0,.5,0),true)
Z.peek(fw,"SunstoneCat",.16,118,rgb(255,196,120),{edge=-29})
local tabs={{"Living","🛋",rgb(130,196,250),"Bed"},{"Bedroom","",rgb(196,160,250)},{"Kitchen","",rgb(255,206,100)},{"Bath","",rgb(120,218,226)},{"Cats","",rgb(255,150,186)},{"Small","",rgb(160,214,130)}}
local ic={"SofaBasic","BedBasic","FridgeBasic","BathtubBasic","CatTree","Teddy"} local FU=game.ReplicatedStorage.Assets.Furniture
local function furn(par,name,props,o) local t=FU:FindFirstChild(name) if not t then for _,x in FU:GetChildren() do if x.Name:find(name:sub(1,4)) then t=x break end end end if t then local m=t if not t:IsA("Model") then m=Instance.new("Model") t:Clone().Parent=m end props.Parent=par return Z.cat(m,props,o) end end
for i,t in tabs do local on=i==1 local b=Z.panel(fc,{Position=UDim2.fromOffset(on and -2 or 8,8+(i-1)*76),Size=UDim2.fromOffset(on and 122 or 108,66),ZIndex=on and 5 or 3},t[3],{corner=18,rim=on and 4 or 2.5})
	furn(b,ic[i],{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,1,-18),Size=UDim2.fromOffset(74,58),ZIndex=6},{turn=25,zoom=1.15,high=.3})
	Z.text({AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,1,-3),Size=UDim2.new(1,-12,0,18),Text=t[1],TextColor3=W,ZIndex=7,Parent=b},Z.dark(t[3]),2.4) end
local wall=Z.panel(fc,{Position=UDim2.fromOffset(126,10),Size=UDim2.new(1,-134,1,-22),ZIndex=3},rgb(255,226,236),{pattern="Heart",pt=.45,corner=20,dark=rgb(230,150,176),rim=3,top=rgb(255,240,246)})
local it={{"SofaBasic","Basic Sofa","4M"},{"ArmchairBasic","Basic Armchair","2.4M"},{"CoffeeTableBasic","Coffee Table","2M"},{"TVBasic","Basic TV","5M"},{"BookshelfBasic","Bookshelf","3M"},{"LampBasic","Basic Lamp","1.6M"}}
for i,v in it do local x,y=(i-1)%3,(i-1)//3 local px,py=UDim2.fromOffset(12+x*174,14+y*216),0
	local f=new("Frame",{BackgroundTransparency=1,Position=px,Size=UDim2.fromOffset(166,204),ZIndex=4,Parent=wall})
	new("ImageLabel",{BackgroundTransparency=1}) Fx.Image("Glow",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,70),Size=UDim2.fromOffset(180,170),ImageColor3=W,ImageTransparency=.1,ZIndex=4,Parent=f})
	furn(f,v[1],{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,0,134),Size=UDim2.fromOffset(166,136),ZIndex=6},{turn=25,zoom=1.02,high=.3})
	if y==0 and x==0 or true then if x==0 then new("Frame",{Name="Shelf",Position=UDim2.fromOffset(-6,122),Size=UDim2.fromOffset(530,16),BackgroundColor3=rgb(222,160,104),ZIndex=5,Parent=f},{K.corner(UDim.new(0,8)),new("UIStroke",{Color=rgb(150,92,48),Thickness=2.5,ApplyStrokeMode=Enum.ApplyStrokeMode.Border}),K.gradient(rgb(255,206,150),rgb(214,150,94))}) end end
	Z.text({Position=UDim2.fromOffset(6,143),Size=UDim2.new(1,-12,0,18),Text=v[2],TextColor3=C.Brown,ZIndex=6,Parent=f},W,2)
	Z.btn(f,"🔔 "..v[3],rgb(96,200,120),UDim2.new(.5,0,0,180),UDim2.fromOffset(136,32),{z=6}) end
-- CATS AT HOME: little beds in rooms
local hw,hc=Z.window(gui,"🐱 Cats at Home",rgb(128,212,160),rgb(44,130,88),Vector2.new(560,370),UDim2.new(.785,0,.27,10),true)
Z.peek(hw,"SnowKitten",.84,0.1,W,{edge=-29}) 
local cats={{"KingWhiskers","King Whiskers","Living room",rgb(130,196,250),"SofaBasic"},{"PeppermintCat","Peppermint","Bedroom",rgb(196,160,250),"BedBasic"},{"EvergreenCat","Christmas Tree","Whole house",rgb(255,206,100),nil}}
for i,v in cats do local d=Z.panel(hc,{Position=UDim2.fromOffset(14+(i-1)*178,52),Size=UDim2.fromOffset(166,216),ZIndex=3},v[4],{corner=24,pattern="Paw",pt=.72}) 
	-- the door arch with the cat in it
	new("Frame",{AnchorPoint=Vector2.new(.5,0),Position=UDim2.new(.5,0,0,14),Size=UDim2.fromOffset(124,136),BackgroundColor3=rgb(255,248,232),ZIndex=4,Parent=d},{new("UICorner",{CornerRadius=UDim.new(0,62)}),K.stroke(Z.dark(v[4]),3)})
	Z.cat(v[1],{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,0,150),Size=UDim2.fromOffset(150,138),ZIndex=5,Parent=d},{zoom=1.12})
	Z.ribbon(d,v[2],v[4],UDim2.new(.5,0,0,154),UDim2.fromOffset(140,24),{z=6})
	for _,s in {-1,1} do local a=Z.btn(d,s<0 and "<" or ">",Z.dark(v[4]):Lerp(v[4],.4),UDim2.new(.5,s*62,1,-24),UDim2.fromOffset(32,32),{z=6}) end
	Z.text({AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,1,-24),Size=UDim2.fromOffset(86,20),Text=v[3],TextColor3=W,ZIndex=6,Parent=d},Z.dark(v[4]),2.2) end
Z.btn(hc,"🏠 All roam free",rgb(96,200,120),UDim2.new(.5,0,0,26),UDim2.fromOffset(210,36))
-- MAILBOX: a letter
local mw,mc=Z.window(gui,"💌 Mailbox",C.Pink,C.PinkDark,Vector2.new(560,340),UDim2.new(.785,0,.76,8),true)
local who={{"Everyone","PebbleKitten",rgb(120,214,150),true},{"Friends","DaisyKitten",rgb(130,196,250)},{"Locked","MossKitten",rgb(190,170,240)}}
for i,v in who do local s=new("Frame",{Name="Stamp",Position=UDim2.fromOffset(24+(i-1)*176,v[4] and 14 or 24),Size=UDim2.fromOffset(150,138),Rotation=({-4,2,5})[i],BackgroundColor3=W,ZIndex=4,Parent=mc},{K.corner(UDim.new(0,4)),new("UIShadow",{Color=rgb(90,50,100),Transparency=.7,BlurRadius=UDim.new(0,7),Offset=UDim2.fromOffset(0,4)})})
	-- stamp edge: little half circles
	for k=0,8 do for _,e in {{UDim2.new((k+.5)/9,0,0,0)},{UDim2.new((k+.5)/9,0,1,0)},{UDim2.new(0,0,(k+.5)/9,0)},{UDim2.new(1,0,(k+.5)/9,0)}} do new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=e[1],Size=UDim2.fromOffset(9,9),BackgroundColor3=C.Cream,ZIndex=4,Parent=s},{K.corner(UDim.new(.5,0))}) end end
	local p=Z.panel(s,{Position=UDim2.fromOffset(11,11),Size=UDim2.new(1,-22,1,-22),ZIndex=5},v[3],{corner=6,rim=2.5,pattern="Heart",pt=.6}) Z.cat(v[2],{Position=UDim2.fromOffset(0,2),Size=UDim2.new(1,0,1,-24),ZIndex=6,Parent=p},{zoom=1.25})
	Z.text({AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,1,-4),Size=UDim2.new(1,-8,0,22),Text=v[1],TextColor3=W,ZIndex=7,Parent=p},Z.dark(v[3]),2.6)
	if v[4] then local b=Fx.Burst("✓",rgb(96,210,120),rgb(30,120,60),46,{Position=UDim2.new(1,-8,0,6),ZIndex=9,Parent=s}) K.Iconify(b.Text) end end
local pr=Z.panel(mc,{Position=UDim2.fromOffset(18,176),Size=UDim2.new(1,-36,0,66),ZIndex=3},rgb(255,232,240),{corner=18,dark=C.Pink,rim=3,top=W}) Z.face(pr,"ButtercupKitten",rgb(255,214,120),UDim2.fromOffset(38,33),54,{})
Z.text({Position=UDim2.fromOffset(76,20),Size=UDim2.fromOffset(130,26),Text="Player",TextXAlignment=Enum.TextXAlignment.Left,TextColor3=C.Brown,ZIndex=5,Parent=pr}) Z.btn(pr,"Decorate",rgb(130,196,250),UDim2.new(1,-176,.5,0),UDim2.fromOffset(124,38)) Z.btn(pr,"Block",rgb(255,130,140),UDim2.new(1,-58,.5,0),UDim2.fromOffset(94,38))
task.wait(2.5) return "ok"