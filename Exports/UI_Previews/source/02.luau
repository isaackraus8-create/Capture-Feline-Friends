local P=game.Players.LocalPlayer
local s=P.ZzKit.Source
s=s:gsub('zoom=o.zoom or 2.1,up=o.up or .24,high=.05','zoom=o.zoom or 1.35,up=o.up or .1,high=.05'):gsub('size%*%.16%)','size*(o.sink or .42))')
s=s:gsub('return Z\n*$',[==[
-- the usual window of this preview: header in the window's colour, no ears when a cat peeks over it
function Z.window(gui,title,color,dark,size,pos,noears)
	local win,content=K.Window("Zz"..title,title,color,dark,size,gui) win.Visible=true win.AnchorPoint=Vector2.new(.5,.5) win.Position=pos or UDim2.new(.5,0,.5,40)
	for _,d in win:GetDescendants() do if d:IsA("TextLabel") then K.Iconify(d) end end if noears and win:FindFirstChild("CatEars") then win.CatEars:Destroy() end return win,content
end
function Z.obj(path,name) return game.ReplicatedStorage.Assets[path]:FindFirstChild(name) end
function Z.face(parent,id,color,pos,size,o) -- round portrait
	o=o or {} local f=new("Frame",{Name="Face",AnchorPoint=Vector2.new(.5,.5),Position=pos,Size=UDim2.fromOffset(size,size),BackgroundColor3=W,ZIndex=o.z or 4,Parent=parent},{K.corner(UDim.new(.5,0)),K.stroke(o.rim or Z.dark(color),o.th or 3),K.gradient(color:Lerp(W,.65),color)})
	Z.cat(id,{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.fromScale(.94,.94),ZIndex=(o.z or 4)+1,Parent=f},{turn=o.turn or 195,zoom=o.zoom or 1.5,up=o.up or .16}) return f
end
return Z
]==])
local old=P:FindFirstChild("ZzKit2") if old then old:Destroy() end
local m=Instance.new("ModuleScript") m.Name="ZzKit2" m.Source=s m.Parent=P
local Z=require(m) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1)
local gui=Z.stage()
-- INDEX: a scrapbook
local col,dk=Color3.fromRGB(110,200,222),Color3.fromRGB(38,112,140)
local win,ct=Z.window(gui,"📖 Cat Index",col,dk,Vector2.new(900,640),UDim2.new(.5,0,.5,46),true)
Z.peek(win,"CloverKitten",.2,120,Color3.fromRGB(214,216,226),{edge=-29})
local zones={{"CatMeadow","Cat Meadow",Color3.fromRGB(132,214,120)},{"SunnyDesert","Sunny Desert",Color3.fromRGB(246,190,96)},{"SnowyPeaks","Snowy Peaks",Color3.fromRGB(140,196,250)},{"CoralLagoon","Coral Lagoon",Color3.fromRGB(80,210,200)},{"CrystalGarden","Crystal Garden",Color3.fromRGB(196,140,246)},{"CatCastle","Cat Castle",Color3.fromRGB(246,140,170)}}
for i,z in zones do local on=i==1
	local t=new("Frame",{Name=z[1],Position=UDim2.fromOffset(on and 2 or 10,8+(i-1)*86),Size=UDim2.fromOffset(on and 206 or 184,74),BackgroundColor3=W,ZIndex=3,Parent=ct},{K.corner(UDim.new(0,18)),K.stroke(Z.dark(z[3]),on and 4 or 2.5),K.gradient(z[3]:Lerp(W,on and .3 or .55),z[3]:Lerp(W,on and 0 or .3))})
	Fx.Halftone(W,.55,60,18).Parent=t
	Z.face(t,Z.obj("MotherCats",z[1]),z[3],UDim2.new(0,34,.5,-4),on and 74 or 62,{th=on and 4 or 3})
	Z.text({Position=UDim2.fromOffset(74,14),Size=UDim2.new(1,-84,0,23),Text=z[2],TextColor3=W,TextXAlignment=Enum.TextXAlignment.Left,ZIndex=5,Parent=t},Z.dark(z[3]),2.5)
	local b=new("Frame",{Position=UDim2.fromOffset(76,44),Size=UDim2.new(1,-90,0,15),BackgroundColor3=Z.dark(z[3]),ZIndex=5,Parent=t},{K.corner(UDim.new(.5,0))})
	new("Frame",{Position=UDim2.fromOffset(2,2),Size=UDim2.new(({.62,.4,.25,.12,.12,.12})[i],0,1,-4),BackgroundColor3=Color3.fromRGB(255,222,96),ZIndex=6,Parent=b},{K.corner(UDim.new(.5,0))})
end
-- zone banner: picture of the zone's Mama, stands out of its frame
local z=zones[1] local ban=Z.panel(ct,{Position=UDim2.fromOffset(228,34),Size=UDim2.new(1,-236,0,104),ZIndex=3},z[3],{pattern="Leaf",pt=.6})
Fx.Rays({Position=UDim2.new(0,86,.5,0),Size=UDim2.fromOffset(200,200),ImageColor3=W,ImageTransparency=.35,ZIndex=3,Parent=ban},12).Parent=ban ban.ClipsDescendants=false
Z.cat(Z.obj("MotherCats","CatMeadow"),{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(0,86,1,-2),Size=UDim2.fromOffset(170,140),ZIndex=5,Parent=ban},{zoom=1.15,turn=205})
Z.text({Position=UDim2.fromOffset(172,14),Size=UDim2.fromOffset(300,34),Text="Meadow Mama",TextColor3=W,TextXAlignment=Enum.TextXAlignment.Left,ZIndex=5,Parent=ban},Z.dark(z[3]),3)
local bar=new("Frame",{Position=UDim2.fromOffset(174,58),Size=UDim2.fromOffset(340,28),BackgroundColor3=Z.dark(z[3]),ZIndex=5,Parent=ban},{K.corner(UDim.new(.5,0))})
new("Frame",{Position=UDim2.fromOffset(4,4),Size=UDim2.new(.62,0,1,-8),BackgroundColor3=W,ZIndex=6,Parent=bar},{K.corner(UDim.new(.5,0)),K.gradient(Color3.fromRGB(255,240,140),Color3.fromRGB(255,196,70))})
Z.text({Position=UDim2.fromScale(0,.1),Size=UDim2.fromScale(1,.8),Text="🐾 5 / 8 cats found",TextColor3=W,ZIndex=7,Parent=bar},Z.dark(z[3]),2.2)
local gift=Fx.Burst({AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(0,540,0,68),Size=UDim2.fromOffset(84,84),ImageColor3=Color3.fromRGB(255,226,110),ZIndex=6,Parent=ban}) gift.Parent=ban
K.Icon("Gift",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.fromScale(.62,.62),ZIndex=7,Parent=gift})
-- photos stuck on the page
local cats={} for _,c in Z.Config.Cats do if c.Zone=="CatMeadow" then table.insert(cats,c) end end
for i=1,math.min(8,#cats) do local c=cats[i] local found=i<=5 local rc=found and Z.rar(c.Rarity) or Color3.fromRGB(190,186,206) local x,y=(i-1)%4,(i-1)//4
	local ph=new("Frame",{Name=c.Id,Position=UDim2.fromOffset(234+x*156,160+y*196),Size=UDim2.fromOffset(144,180),Rotation=({-2,1.4,-1,2})[x+1]*(y==0 and 1 or -1),BackgroundColor3=W,ZIndex=3,Parent=ct},{K.corner(UDim.new(0,12)),new("UIStroke",{Color=Z.dark(rc):Lerp(W,.25),Thickness=2.5,ApplyStrokeMode=Enum.ApplyStrokeMode.Border}),new("UIShadow",{Color=Color3.fromRGB(70,60,110),Transparency=.75,BlurRadius=UDim.new(0,8),Offset=UDim2.fromOffset(0,4)})})
	local pic=Z.panel(ph,{Position=UDim2.fromOffset(9,10),Size=UDim2.new(1,-18,0,112),ZIndex=4},rc,{corner=10,rim=2,pattern=found and "Leaf" or "Paw",pt=.6,tile=80})
	Z.cat(c.Id,{Size=UDim2.fromScale(1,1),ZIndex=5,Parent=pic,ImageColor3=found and W or Color3.fromRGB(70,58,96)},{zoom=1.15,turn=200})
	if not found then for _,v in pic:GetDescendants() do if v:IsA("ViewportFrame") then v.Ambient=Color3.new() v.LightColor=Color3.new() v.ImageColor3=W v.ImageTransparency=.35 end end end
	new("Frame",{Name="Tape",AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,1),Size=UDim2.fromOffset(52,17),Rotation=({-6,5,-3,7})[x+1],BackgroundColor3=({Color3.fromRGB(255,196,214),Color3.fromRGB(190,230,250),Color3.fromRGB(255,232,150),Color3.fromRGB(206,240,190)})[(i-1)%4+1],BackgroundTransparency=.12,ZIndex=7,Parent=ph})
	Z.text({Position=UDim2.fromOffset(6,126),Size=UDim2.new(1,-12,0,20),Text=found and c.Name or "???",TextColor3=C.Brown,ZIndex=5,Parent=ph})
	Z.ribbon(ph,c.Rarity,rc,UDim2.new(.5,0,1,-18),UDim2.fromOffset(94,20),{z=5,tails=false,corner=10,rim=2})
end
task.wait(1) return #cats