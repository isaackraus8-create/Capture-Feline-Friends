local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1)
local win for _,d in P.PlayerGui.ZzPreview:GetDescendants() do if d.Name=="SunnyDesert" then win=d.Parent end end local ct=win
local cats={} for _,c in Z.Config.Cats do if c.Zone=="CatMeadow" then table.insert(cats,c) end end
for i=1,math.min(8,#cats) do local c=cats[i] local found=i<=5 local rc=found and Z.rar(c.Rarity) or Color3.fromRGB(190,186,206) local x,y=(i-1)%4,(i-1)//4
	local ph=new("Frame",{Name=c.Id,Position=UDim2.fromOffset(234+x*156,162+y*200),Size=UDim2.fromOffset(144,182),Rotation=({-2,1.4,-1,2})[x+1]*(y==0 and 1 or -1),BackgroundColor3=W,ZIndex=3,Parent=ct},{K.corner(UDim.new(0,12)),new("UIStroke",{Color=Z.dark(rc):Lerp(W,.25),Thickness=2.5,ApplyStrokeMode=Enum.ApplyStrokeMode.Border}),new("UIShadow",{Color=Color3.fromRGB(70,60,110),Transparency=.75,BlurRadius=UDim.new(0,8),Offset=UDim2.fromOffset(0,4)})})
	local pic=Z.panel(ph,{Position=UDim2.fromOffset(9,10),Size=UDim2.new(1,-18,0,112),ZIndex=4},rc,{corner=10,rim=2,pattern=found and "Leaf" or "Paw",pt=.6,tile=80})
	local vp=Z.cat(c.Id,{Size=UDim2.fromScale(1,1),ZIndex=5,Parent=pic},{zoom=1.15,turn=200})
	if not found then vp.Ambient=Color3.new() vp.LightColor=Color3.new() vp.ImageColor3=Color3.new() vp.ImageTransparency=.5 end
	new("Frame",{Name="Tape",AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,0,1),Size=UDim2.fromOffset(52,17),Rotation=({-6,5,-3,7})[x+1],BackgroundColor3=({Color3.fromRGB(255,196,214),Color3.fromRGB(190,230,250),Color3.fromRGB(255,232,150),Color3.fromRGB(206,240,190)})[(i-1)%4+1],BackgroundTransparency=.12,ZIndex=7,Parent=ph})
	Z.text({Position=UDim2.fromOffset(6,126),Size=UDim2.new(1,-12,0,20),Text=found and c.Name or "???",TextColor3=C.Brown,ZIndex=5,Parent=ph})
	Z.ribbon(ph,c.Rarity,found and rc or Color3.fromRGB(160,154,180),UDim2.new(.5,0,1,-18),UDim2.fromOffset(94,20),{z=5,tails=false,corner=10,rim=2})
end
task.wait(1) return #cats