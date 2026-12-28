local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1)
local gui=Z.stage() local win,ct=Z.window(gui,"🐾 Inventory",C.Pink,C.PinkDark,Vector2.new(540,660),UDim2.new(.36,0,.5,46),true)
Z.peek(win,"KingWhiskers",.2,126,Color3.fromRGB(255,206,140),{edge=-29,zoom=1.2,up=.08})
for i,t in {{"🐱 Cats",Color3.fromRGB(255,120,166),true},{"🎣 Fishing",Color3.fromRGB(150,206,250),false}} do
 local f=Z.panel(win,{AnchorPoint=Vector2.new(0,1),Position=UDim2.new(.5,-50+(i-1)*146,0,t[3] and -14 or -20),Size=UDim2.fromOffset(138,t[3] and 62 or 52),ZIndex=-2},t[2],{corner=16})
 Z.text({Position=UDim2.fromOffset(8,8),Size=UDim2.new(1,-16,0,25),Text=t[1],TextColor3=W,ZIndex=-1,Parent=f},Z.dark(t[2]),2.5) end
local function card(par,v,x,y,rot,big)
	local info=Z.Config.CatById[v[1]] local col=Z.rar(info.Rarity)
	local f=Z.panel(par,{Name=v[1].."Card",Position=UDim2.fromOffset(x,y),Size=UDim2.fromOffset(154,222),Rotation=rot,ZIndex=2},col,{corner=20,pattern="Star",pt=.66})
	Fx.Halftone(W,.6,70,20).Parent=f Fx.Rays({Position=UDim2.new(.5,0,0,62),Size=UDim2.fromOffset(150,150),ImageColor3=W,ImageTransparency=.25,Parent=f},12)
	Z.cat(v[1],{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,-6,0,60),Size=UDim2.fromOffset(156,128),ZIndex=3,Parent=f},{zoom=1.12}) Z.clip(f,col)
	local note=new("Frame",{Name="Note",AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,1,-6),Size=UDim2.new(1,-12,0,92),BackgroundColor3=Color3.fromRGB(255,252,245),ZIndex=3,Parent=f},{K.corner(UDim.new(0,15))})
	Z.ribbon(f,info.Rarity,col,UDim2.new(.5,0,1,-102),UDim2.fromOffset(94,21),{z=5,rot=-2})
	Z.text({Position=UDim2.fromOffset(6,17),Size=UDim2.new(1,-12,0,18),Text=info.Name,TextColor3=Z.dark(col),ZIndex=4,Parent=note})
	Z.text({Position=UDim2.fromOffset(6,36),Size=UDim2.new(1,-12,0,15),Text="🔔 "..v[2].." · "..v[3].." kg",TextColor3=C.GoldText,ZIndex=4,Parent=note})
	Z.btn(note,v[4],v[4]=="Equip" and Color3.fromRGB(96,200,146) or C.Lavender,UDim2.new(.5,0,1,-19),UDim2.new(1,-16,0,28),{z=4})
	local pet=new("Frame",{Name="Pet",AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(1,-12,0,18),Size=UDim2.fromOffset(36,36),BackgroundColor3=v[5] and Color3.fromRGB(255,110,160) or W,ZIndex=7,Parent=f},{K.corner(UDim.new(.5,0)),K.stroke(C.PinkDark,3)})
	K.Icon("Paw",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.fromScale(.74,.74),ZIndex=8,Parent=pet}) return f
end
local list={{"KingWhiskers","14.0M/s","6.0","Unequip",true},{"DivineNorthStar","250B/s","9.1","Unequip"},{"EvergreenCat","75M/s","6.2","Unequip"},{"GingerbreadCat","1M/s","5.0","Unequip"},{"PeppermintCat","8M/s","15.5","Unequip"},{"CloverKitten","4/s","2.4","Unequip"}}
Z.ribbon(ct,"🛏 In your bed 6/9",C.Pink,UDim2.new(.3,0,0,26),UDim2.fromOffset(234,34),{z=5}) Z.btn(ct,"⭐ Equip Best",C.Gold,UDim2.new(.82,0,0,26),UDim2.fromOffset(160,40),{shine=true})
for i,v in list do card(ct,v,12+(i-1)%3*166,64+(i-1)//3*240,({-1.6,1.2,-1})[(i-1)%3+1]) end
-- right: Choose a look + Name your pet
local lw,lc=Z.window(gui,"✨ Choose a look",Color3.fromRGB(176,140,246),Color3.fromRGB(104,66,186),Vector2.new(460,330),UDim2.new(.79,0,.28,10),true)
local looks={{"Normal",Color3.fromRGB(160,206,250),nil},{"Gold",Color3.fromRGB(250,200,70),"Gold"},{"Beach",Color3.fromRGB(90,210,214),"Beach"}}
for i,l in looks do local on=i==2 local f=Z.panel(lc,{Position=UDim2.fromOffset(14+(i-1)*144,on and 14 or 30),Size=UDim2.fromOffset(134,on and 178 or 152),ZIndex=3},l[2],{corner=67,pattern="Star",pt=.6})
	Fx.Rays({Position=UDim2.fromScale(.5,.4),Size=UDim2.fromOffset(120,120),ImageColor3=W,ImageTransparency=.3,Parent=f},12)
	local vp,mo=Z.cat("KingWhiskers",{Position=UDim2.fromOffset(0,6),Size=UDim2.new(1,0,1,-40),ZIndex=4,Parent=f},{zoom=on and 1.1 or .95}) if l[3] and mo then pcall(function() require(game.ReplicatedStorage.Shared.CatSkin).Apply(mo,"KingWhiskers",l[3]) end) end
	Z.ribbon(f,on and "Shown ✓" or l[1],on and Color3.fromRGB(96,200,146) or l[2],UDim2.new(.5,0,1,-14),UDim2.fromOffset(104,28),{z=6}) end
Z.text({AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,1,-6),Size=UDim2.new(1,-30,0,20),Text="Only the look changes. All bonuses still add up!",TextColor3=C.Brown,ZIndex=4,Parent=lc})
local nw,nc=Z.window(gui,"💗 Name your pet",C.Pink,C.PinkDark,Vector2.new(460,330),UDim2.new(.79,0,.74,20),true)
local sky=Z.panel(nc,{Position=UDim2.fromOffset(12,14),Size=UDim2.fromOffset(170,220),ZIndex=3},Color3.fromRGB(190,232,170),{top=Color3.fromRGB(140,206,255),corner=24,pattern="Heart",pt=.6,dark=C.PinkDark})
Z.cat("KingWhiskers",{Position=UDim2.fromOffset(0,42),Size=UDim2.new(1,0,1,-46),ZIndex=4,Parent=sky},{zoom=1.15})
local tag=K.NameTag("Whiskers",C.Pink) tag.AnchorPoint=Vector2.new(.5,0) tag.Position=UDim2.new(.5,0,0,20) tag.ZIndex=6 tag.Parent=sky
new("Frame",{Position=UDim2.fromOffset(198,18),Size=UDim2.fromOffset(236,46),BackgroundColor3=W,ZIndex=3,Parent=nc},{K.corner(UDim.new(0,16)),K.stroke(C.Pink,3)}) Z.text({Position=UDim2.fromOffset(214,28),Size=UDim2.fromOffset(150,26),Text="Whiskers",TextXAlignment=Enum.TextXAlignment.Left,TextColor3=C.Brown,ZIndex=4,Parent=nc})
local cs={Color3.fromRGB(255,110,160),Color3.fromRGB(255,80,84),Color3.fromRGB(255,146,60),Color3.fromRGB(255,206,70),Color3.fromRGB(96,200,120),Color3.fromRGB(80,176,250),Color3.fromRGB(140,110,250),Color3.fromRGB(240,232,214)}
for i,c in cs do local x,y=(i-1)%4,(i-1)//4 local h=new("Frame",{BackgroundTransparency=1,Position=UDim2.fromOffset(200+x*59,78+y*54),Size=UDim2.fromOffset(52,50),ZIndex=4,Parent=nc})
	Fx.Image("Paw",{Size=UDim2.fromScale(1,1),ImageColor3=c,ZIndex=5,Parent=h}) if i==1 then new("Frame",{Position=UDim2.fromOffset(-2,-1),Size=UDim2.new(1,4,1,2),BackgroundTransparency=1,ZIndex=4,Parent=h},{K.corner(UDim.new(0,14)),K.stroke(C.Gold,3)}) end end
Z.btn(nc,"Save",Color3.fromRGB(96,200,146),UDim2.fromOffset(316,212),UDim2.fromOffset(200,42),{shine=true})
task.wait(1.2) return "ok"