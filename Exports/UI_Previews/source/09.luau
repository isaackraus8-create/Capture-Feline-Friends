local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1) local rgb=Color3.fromRGB local gui=P.PlayerGui.ZzPreview
local ice for _,d in gui:GetDescendants() do if d:IsA("TextLabel") and d.Text=="Phoenix Fish" then ice=d.Parent.Parent end end local mc=ice.Parent
for _,f in ice:GetChildren() do if f:IsA("Frame") then local i=math.floor((f.Position.X.Offset-10)/114+.5) f.Position=UDim2.fromOffset(9+i*109,14) end end
local sb=Z.btn(mc,"Sell all  🔔 1.33M",rgb(96,200,120),UDim2.new(.5,40,0,282),UDim2.fromOffset(300,52),{shine=true})
Z.face(mc,"PebbleKitten",rgb(255,190,170),UDim2.new(0,90,0,278),96,{z=6})
local tk=Z.panel(gui,{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.new(.75,0,.77,16),Size=UDim2.fromOffset(600,250),ZIndex=3},rgb(255,214,120),{pattern="Leaf",pt=.65,corner=26,top=rgb(255,240,190)})
local isl=Z.panel(tk,{Position=UDim2.fromOffset(14,14),Size=UDim2.fromOffset(380,222),ZIndex=3},rgb(94,206,180),{corner=18,top=rgb(130,214,255),rim=3}) Fx.Rays({Position=UDim2.fromScale(.5,.62),Size=UDim2.fromOffset(330,330),ImageColor3=W,ImageTransparency=.45,Parent=isl},18)
Z.cat(Z.obj("FerryPlaces","Tropics"),{Position=UDim2.fromOffset(10,18),Size=UDim2.new(1,-20,1,-10),ZIndex=4,Parent=isl},{zoom=1.25,turn=20,high=.35})
Z.ribbon(tk,"Toucan Tropics",rgb(255,110,150),UDim2.new(0,204,0,14),UDim2.fromOffset(280,40),{rot=-2,z=7})
for k=0,8 do new("Frame",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromOffset(408,30+k*24),Size=UDim2.fromOffset(5,13),BackgroundColor3=rgb(176,120,40),ZIndex=5,Parent=tk},{K.corner(UDim.new(.5,0))}) end
Z.text({Position=UDim2.fromOffset(426,24),Size=UDim2.fromOffset(160,26),Text="Boat ticket",TextColor3=rgb(150,96,24),ZIndex=5,Parent=tk}) K.Icon("Rod",{Position=UDim2.fromOffset(462,56),Size=UDim2.fromOffset(92,92),Rotation=-8,ZIndex=5,Parent=tk})
local pl=Z.Config.Fishing.Places local cost for _,p in pl do if p.Name=="Toucan Tropics" then cost=p.Cost or p.UnlockCost end end
Z.btn(tk,"🔔 "..require(game.ReplicatedStorage.Shared.Util).FormatNumber(cost or 0),rgb(96,200,120),UDim2.fromOffset(506,196),UDim2.fromOffset(152,52),{shine=true})
local o={} for k,v in Z.Config.Fishing.Rods[4] do table.insert(o,k.."="..tostring(v)) end
task.wait(2) return tostring(cost).." "..table.concat(o," ")