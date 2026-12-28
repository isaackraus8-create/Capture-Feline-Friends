local P=game.Players.LocalPlayer
local m=Instance.new("ModuleScript") m.Name="ZzKit" m.Source=[==[
local P=game.Players.LocalPlayer local pg=P.PlayerGui
local Con=P.PlayerScripts.Controllers local K=require(Con.UIKit) local Fx=require(Con.UIFx) local Config=require(game.ReplicatedStorage.Shared.Config) local C,new=K.Colors,K.new
local Z={K=K,Fx=Fx,C=C,new=new,Config=Config}
local W=Color3.new(1,1,1)
Z.Hidden={}
function Z.rgb(r,g,b) return Color3.fromRGB(r,g,b) end
function Z.dark(c) local h,s,v=c:ToHSV() return Color3.fromHSV(h,math.clamp(s*1.35+.1,0,.92),v*.55) end
function Z.rar(r) if r=="Divine" then return Color3.fromRGB(246,196,70) elseif r=="Secret" then return Color3.fromRGB(96,80,150) elseif r=="Common" then return Color3.fromRGB(176,180,198) end return Config.RarityByName[r].Color end
function Z.stage(keep)
	for _,g in pg:GetChildren() do if g:IsA("ScreenGui") and g.Name~="ZzPreview" and g.Enabled and not (keep and keep[g.Name]) then g.Enabled=false end end
	local old=pg:FindFirstChild("ZzPreview") if old then old:Destroy() end
	return new("ScreenGui",{Name="ZzPreview",DisplayOrder=50,IgnoreGuiInset=true,ZIndexBehavior=Enum.ZIndexBehavior.Sibling,Parent=pg})
end
function Z.text(props,stroke,th)
	props.BackgroundTransparency=props.BackgroundTransparency or 1 if props.TextScaled==nil then props.TextScaled=true end
	local l=new("TextLabel",props,stroke and {K.textStroke(stroke,th or 2.5)} or nil) K.Iconify(l) return l
end
function Z.model(id) local i=Config.CatById[id] return game.ReplicatedStorage.Assets.Cats[i.Zone]:FindFirstChild(id) end
-- a cat in a viewport. o: turn (deg), zoom (1 = whole cat), up (share of height the camera looks above the middle), dark
function Z.cat(id,props,o)
	o=o or {} props.BackgroundTransparency=1 props.Ambient=props.Ambient or Color3.fromRGB(205,205,205) props.LightColor=W props.LightDirection=Vector3.new(-1,-1,-1)
	local vp=new("ViewportFrame",props)
	local t=typeof(id)=="Instance" and id or Z.model(id) if not t then return vp end
	local mo=t:Clone() for _,d in mo:GetDescendants() do if d:IsA("ParticleEmitter") or d:IsA("Light") or d:IsA("Highlight") or d:IsA("Beam") or d:IsA("BillboardGui") then d:Destroy() end end
	mo:PivotTo(CFrame.Angles(0,math.rad(o.turn or 205),0)) mo.Parent=new("WorldModel",{Parent=vp})
	local cf,size=mo:GetBoundingBox() local cam=new("Camera",{FieldOfView=30,Parent=vp})
	local at=cf.Position+Vector3.new(o.side and size.X*o.side or 0,size.Y*(o.up or 0),0)
	cam.CFrame=CFrame.lookAt(at+Vector3.new(0,size.Y*(o.high or .12),size.Magnitude/2/math.tan(math.rad(15))*.8/(o.zoom or 1)),at) vp.CurrentCamera=cam
	return vp,mo
end
-- a cat that looks over the top edge of a panel, paws on the edge
function Z.peek(panel,id,x,size,paw,o)
	o=o or {} local h=new("Frame",{Name="Peek",BackgroundTransparency=1,AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(x,0,0,(o.edge or 0)+size*.16),Size=UDim2.fromOffset(size,size),ZIndex=-1,Parent=panel})
	local vp=Z.cat(id,{Size=UDim2.fromScale(1,1),ZIndex=-1,Parent=h},{turn=o.turn or 180,zoom=o.zoom or 2.1,up=o.up or .24,high=.05})
	Fx.Bob(vp,3,3.2,4)
	for _,s in {-1,1} do
		local f=new("Frame",{Name="Paw",AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(x,s*size*.36,0,(o.edge or 0)+2),Size=UDim2.fromOffset(size*.25,size*.21),BackgroundColor3=paw,Rotation=s*-5,ZIndex=o.z or 8,Parent=panel},{K.corner(UDim.new(.5,0)),new("UIStroke",{Color=Z.dark(paw):Lerp(paw,.35),Thickness=2.5,ApplyStrokeMode=Enum.ApplyStrokeMode.Border}),K.gradient(W,paw)})
		for k=-1,1,2 do new("Frame",{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,k*size*.04,1,-2),Size=UDim2.fromOffset(2.5,size*.075),BackgroundColor3=Z.dark(paw):Lerp(paw,.35),ZIndex=(o.z or 8)+1,Parent=f},{K.corner(UDim.new(.5,0))}) end
	end
	return h
end
-- a clip that holds a card
function Z.clip(card,color,z)
	local d=Z.dark(color)
	local c=new("Frame",{Name="Clip",AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,-1),Size=UDim2.fromOffset(44,15),BackgroundColor3=d,ZIndex=z or 6,Parent=card},{K.corner(UDim.new(0,6)),K.gradient(d:Lerp(W,.25),d)})
	new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,-2),Size=UDim2.fromOffset(15,15),BackgroundColor3=d,ZIndex=z or 6,Parent=c},{K.corner(UDim.new(.5,0)),K.gradient(d:Lerp(W,.35),d)})
	new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,-2),Size=UDim2.fromOffset(6,6),BackgroundColor3=W,ZIndex=(z or 6)+1,Parent=c},{K.corner(UDim.new(.5,0))})
end
-- a slanted label with swallow tails
function Z.ribbon(parent,text,color,pos,size,o)
	o=o or {} local d=Z.dark(color) local z=o.z or 5
	local h=new("Frame",{Name="Ribbon",BackgroundTransparency=1,AnchorPoint=o.anchor or Vector2.new(.5,.5),Position=pos,Size=size,Rotation=o.rot or 0,ZIndex=z,Parent=parent})
	if o.tails~=false then for _,s in {0,1} do local t=new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(s,s==0 and -4 or 4,.5,5),Size=UDim2.new(0,24,1,-2),BackgroundColor3=d,ZIndex=z,Parent=h},{K.corner(UDim.new(0,4))}) end end
	local b=new("Frame",{Name="Band",Size=UDim2.fromScale(1,1),BackgroundColor3=color,ZIndex=z+1,Parent=h},{K.corner(UDim.new(0,o.corner or 7)),new("UIStroke",{Color=d,Thickness=o.rim or 2.5,ApplyStrokeMode=Enum.ApplyStrokeMode.Border}),K.gradient(color:Lerp(W,.35),color)})
	Z.text({Name="Text",AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.new(1,-12,1,-(o.pad or 7)),Text=text,TextColor3=W,ZIndex=z+2,Parent=b},d,o.stroke or 2.2)
	return h,b
end
function Z.panel(parent,props,color,o)
	o=o or {} local d=o.dark or Z.dark(color) props.BackgroundColor3=W props.Parent=parent
	local f=new("Frame",props,{K.corner(UDim.new(0,o.corner or 22)),K.stroke(d,o.rim or 4),K.gradient(o.top or color:Lerp(W,.35),o.bottom or color)})
	if o.pattern then Fx.Pattern(o.pattern,o.pcolor or W,o.pt or .7,o.corner or 22,o.tile or 110).Parent=f end
	return f
end
function Z.btn(parent,text,color,pos,size,o)
	o=o or {} local b=K.Button(text,color,o.dark or Z.dark(color),size) b.AnchorPoint=o.anchor or Vector2.new(.5,.5) b.Position=pos b.ZIndex=o.z or 5 b.Parent=parent K.Iconify(b.Label) b.Label.ZIndex=(o.z or 5)+1
	if o.corner then b:FindFirstChildOfClass("UICorner").CornerRadius=UDim.new(0,o.corner) end
	if o.shine then Fx.Shine(b,UDim.new(o.corner and 0 or .5,o.corner or 0),3.6,.45) end return b
end
return Z
]==] m.Parent=P
local Z=require(m) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1)
local gui=Z.stage()
local win,content=K.Window("Inventory","🐾 Inventory",C.Pink,C.PinkDark,Vector2.new(520,640),gui) win.Visible=true win.Position=UDim2.new(.5,0,.5,50)
for _,d in win:GetDescendants() do if d:IsA("TextLabel") then K.Iconify(d) end end win.CatEars:Destroy()
Z.peek(win,"KingWhiskers",.5,128,Color3.fromRGB(255,214,150),{edge=-29})
local grid=new("Frame",{BackgroundTransparency=1,Position=UDim2.fromOffset(2,104),Size=UDim2.new(1,-4,1,-100),ZIndex=2,Parent=content})
local list={{"KingWhiskers","14.0M/s"},{"DivineNorthStar","250B/s"},{"EvergreenCat","75M/s"},{"GingerbreadCat","1M/s"},{"PeppermintCat","8M/s"},{"CloverKitten","4/s"}}
for i,v in list do local info=Z.Config.CatById[v[1]] local col=Z.rar(info.Rarity) local cx,cy=(i-1)%3,(i-1)//3
	local f=Z.panel(grid,{Name=v[1],Position=UDim2.fromOffset(4+cx*160,10+cy*222),Size=UDim2.fromOffset(150,206),Rotation=({-1.6,1.2,-1})[cx+1],ZIndex=2},col,{corner=20,pattern="Star",pt=.66})
	Fx.Halftone(W,.6,70,20).Parent=f
	Fx.Rays({Position=UDim2.new(.5,0,0,66),Size=UDim2.fromOffset(150,150),ImageColor3=W,ImageTransparency=.25,Parent=f},12)
	Z.cat(v[1],{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,58),Size=UDim2.fromOffset(156,134),ZIndex=3,Parent=f},{zoom=1.12})
	Z.clip(f,col)
	local note=new("Frame",{Name="Note",AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,1,-6),Size=UDim2.new(1,-12,0,82),BackgroundColor3=Color3.fromRGB(255,252,245),ZIndex=3,Parent=f},{K.corner(UDim.new(0,15))})
	Z.ribbon(f,info.Rarity,col,UDim2.new(.5,0,1,-90),UDim2.fromOffset(94,21),{z=5,rot=-2})
	Z.text({Position=UDim2.fromOffset(6,10),Size=UDim2.new(1,-12,0,18),Text=info.Name,TextColor3=Z.dark(col),ZIndex=4,Parent=note})
	Z.text({Position=UDim2.fromOffset(6,27),Size=UDim2.new(1,-12,0,17),Text="🔔 "..v[2],TextColor3=C.GoldText,ZIndex=4,Parent=note})
	Z.btn(note,i<=3 and "In bed ✓" or "Equip",i<=3 and Color3.fromRGB(110,205,150) or C.Lavender,UDim2.new(.5,0,1,-17),UDim2.new(1,-16,0,26),{z=4})
end
Z.btn(content,"🐱 Cats",C.PinkDark,UDim2.new(.27,0,0,22),UDim2.fromOffset(200,42),{corner=14}) Z.btn(content,"🎣 Fishing",Color3.fromRGB(190,222,250),UDim2.new(.73,0,0,22),UDim2.fromOffset(200,42),{corner=14})
Z.ribbon(content,"🛏 In your bed 6/9",C.Pink,UDim2.new(.29,0,0,76),UDim2.fromOffset(220,32),{z=5}) Z.btn(content,"⭐ Equip Best",C.Gold,UDim2.new(.8,0,0,76),UDim2.fromOffset(150,38),{shine=true})
task.wait(1) return "ok"