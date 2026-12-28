local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1) local rgb=Color3.fromRGB
local gui=P.PlayerGui.ZzPreview local fw=gui:FindFirstChild("Zz🏠 Furniture Shop") local FU=game.ReplicatedStorage.Assets.Furniture
local names={} for _,x in FU:GetChildren() do if x.Name:find("Basic") or x.Name:find("^Cat") or x.Name:find("Bear") or x.Name:find("Plush") or x.Name:find("Teddy") then table.insert(names,x.Name) end end
local function setvp(vp,name,turn,zoom) local t=FU:FindFirstChild(name) if not t then return end for _,c in vp:GetChildren() do if c:IsA("WorldModel") or c:IsA("Camera") then c:Destroy() end end
	local n=Z.cat((function() if t:IsA("Model") then return t end local m=Instance.new("Model") t:Clone().Parent=m return m end)(),{Size=vp.Size,Position=vp.Position,AnchorPoint=vp.AnchorPoint,ZIndex=vp.ZIndex,Parent=vp.Parent},{turn=turn,zoom=zoom,high=.3}) vp:Destroy() return n end
for _,d in fw:GetDescendants() do if d.Name=="Shelf" then d.Size=UDim2.fromOffset(516,16) end
 if d:IsA("TextLabel") then local v=d.Parent:FindFirstChildOfClass("ViewportFrame")
  local m=({["Basic Sofa"]="SofaBasic",["Basic Armchair"]="ArmchairBasic",["Coffee Table"]="CoffeeTableBasic",["Basic TV"]="TvBasic",Bookshelf="BookshelfBasic",["Basic Lamp"]="LampBasic",Living="SofaBasic",Bedroom="BedBasic",Kitchen="FridgeBasic",Bath="BathtubBasic",Cats="CatTeepee",Small="PhotoFrame"})[d.Text]
  if m and v then if m=="TvBasic" then for _,x in FU:GetChildren() do if x.Name:lower():find("^tv") and x.Name:find("Basic") then m=x.Name end end end if m=="BookshelfBasic" then for _,x in FU:GetChildren() do if x.Name:find("^Book") and x.Name:find("Basic") then m=x.Name end end end if m=="BathtubBasic" then for _,x in FU:GetChildren() do if (x.Name:find("^Bath") or x.Name:find("^Tub")) and x.Name:find("Basic") then m=x.Name end end end setvp(v,m,208,1.02) end end end
local hc for _,d in gui["Zz🐱 Cats at Home"]:GetDescendants() do if d.Name=="Content" or d.Name=="Body" then hc=d end end
if not hc then local fc for _,d in fw:GetDescendants() do if d:IsA("TextLabel") and d.Text=="Bedroom" then fc=d.Parent.Parent end end hc=gui["Zz🐱 Cats at Home"]:FindFirstChild(fc.Name) end
local cats={{"KingWhiskers","King Whiskers","Living room",rgb(130,196,250)},{"PeppermintCat","Peppermint","Bedroom",rgb(196,160,250)},{"EvergreenCat","Christmas Tree","Whole house",rgb(255,206,100)}}
for i,v in cats do local d=Z.panel(hc,{Position=UDim2.fromOffset(14+(i-1)*178,54),Size=UDim2.fromOffset(166,222),ZIndex=3},v[4],{corner=24,pattern="Paw",pt=.72}) 
	new("Frame",{AnchorPoint=Vector2.new(.5,0),Position=UDim2.new(.5,0,0,14),Size=UDim2.fromOffset(124,138),BackgroundColor3=rgb(255,248,232),ZIndex=4,Parent=d},{new("UICorner",{CornerRadius=UDim.new(0,62)}),K.stroke(Z.dark(v[4]),3)})
	Z.cat(v[1],{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,0,150),Size=UDim2.fromOffset(150,138),ZIndex=5,Parent=d},{zoom=1.05})
	Z.ribbon(d,v[2],v[4],UDim2.new(.5,0,0,158),UDim2.fromOffset(140,24),{z=6})
	for _,s in {-1,1} do Z.btn(d,s<0 and "<" or ">",Z.dark(v[4]):Lerp(v[4],.4),UDim2.new(.5,s*62,1,-26),UDim2.fromOffset(32,32),{z=6}) end
	Z.text({AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.5,0,1,-26),Size=UDim2.fromOffset(86,20),Text=v[3],TextColor3=W,ZIndex=6,Parent=d},Z.dark(v[4]),2.2) end
Z.btn(hc,"🏠 All roam free",rgb(96,200,120),UDim2.new(.5,0,0,26),UDim2.fromOffset(210,36))
local mw,mc=Z.window(gui,"💌 Mailbox",C.Pink,C.PinkDark,Vector2.new(560,340),UDim2.new(.785,0,.76,8),true)
local who={{"Everyone","PebbleKitten",rgb(120,214,150),true},{"Friends","DaisyKitten",rgb(130,196,250)},{"Locked","MossKitten",rgb(190,170,240)}}
for i,v in who do local s=new("Frame",{Name="Stamp",Position=UDim2.fromOffset(24+(i-1)*176,v[4] and 14 or 24),Size=UDim2.fromOffset(150,138),Rotation=({-4,2,5})[i],BackgroundColor3=W,ZIndex=4,Parent=mc},{K.corner(UDim.new(0,4)),new("UIShadow",{Color=rgb(90,50,100),Transparency=.7,BlurRadius=UDim.new(0,7),Offset=UDim2.fromOffset(0,4)})})
	for k=0,8 do for _,e in {{UDim2.new((k+.5)/9,0,0,0)},{UDim2.new((k+.5)/9,0,1,0)},{UDim2.new(0,0,(k+.5)/9,0)},{UDim2.new(1,0,(k+.5)/9,0)}} do new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=e[1],Size=UDim2.fromOffset(9,9),BackgroundColor3=C.Cream,ZIndex=4,Parent=s},{K.corner(UDim.new(.5,0))}) end end
	local p=Z.panel(s,{Position=UDim2.fromOffset(11,11),Size=UDim2.new(1,-22,1,-22),ZIndex=5},v[3],{corner=6,rim=2.5,pattern="Heart",pt=.6}) Z.cat(v[2],{Position=UDim2.fromOffset(0,2),Size=UDim2.new(1,0,1,-24),ZIndex=6,Parent=p},{zoom=1.2})
	Z.text({AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,1,-4),Size=UDim2.new(1,-8,0,22),Text=v[1],TextColor3=W,ZIndex=7,Parent=p},Z.dark(v[3]),2.6)
	if v[4] then local b=Fx.Burst("",rgb(96,210,120),rgb(30,120,60),50,{Position=UDim2.new(1,-8,0,6),ZIndex=9,Parent=s}) Z.text({AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.fromScale(.6,.6),Text="✓",ZIndex=11,Parent=b}) end end
local pr=Z.panel(mc,{Position=UDim2.fromOffset(18,176),Size=UDim2.new(1,-36,0,66),ZIndex=3},rgb(255,232,240),{corner=18,dark=C.Pink,rim=3,top=W}) Z.face(pr,"ButtercupKitten",rgb(255,214,120),UDim2.fromOffset(38,33),54,{})
Z.text({Position=UDim2.fromOffset(76,20),Size=UDim2.fromOffset(100,26),Text="Player",TextXAlignment=Enum.TextXAlignment.Left,TextColor3=C.Brown,ZIndex=5,Parent=pr}) Z.btn(pr,"Decorate",rgb(130,196,250),UDim2.new(1,-176,.5,0),UDim2.fromOffset(124,38)) Z.btn(pr,"Block",rgb(255,130,140),UDim2.new(1,-58,.5,0),UDim2.fromOffset(94,38))
task.wait(3) return table.concat(names,",")