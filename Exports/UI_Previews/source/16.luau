local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1) local gui=P.PlayerGui.ZzPreview local A5=Vector2.new(.5,.5)
local hosts={} for _,d in gui:GetDescendants() do if d.Name=="Ear" then hosts[d.Parent]=true d:Destroy() end end
for f in hosts do local w=f.Size.X.Offset local c=f:FindFirstChildOfClass("UIStroke").Color local e=K.CatEars(c,Color3.fromRGB(255,196,214),w>70 and 24 or 17) e.ZIndex=-1 e.Position=UDim2.fromOffset(0,w>70 and -2 or 0) for _,x in e:GetDescendants() do if x:IsA("GuiObject") then x.ZIndex=x.Name=="Inner" and -1 or -2 end end e.Parent=f end
for _,d in gui:GetChildren() do if d:IsA("Frame") and d.Position.Y.Offset==12 and d.Position.Y.Scale==0 then d.Position+=UDim2.fromOffset(0,6)
  local old for _,x in d:GetDescendants() do if (x:IsA("ImageLabel") or x:IsA("Frame")) and x.Size==UDim2.fromScale(1.12,1.12) then old=x end end if old then local r=old.Parent old:Destroy() local b=K.BellIcon(66,{AnchorPoint=A5,Position=UDim2.fromScale(.5,.46),ZIndex=6,Parent=r}) if b then b.Size=UDim2.fromOffset(62,62) b.Parent=r b.ZIndex=6 end end end
 if d:IsA("Frame") and d.Position.Y.Offset==38 and d.Size.X.Offset==46 then d.Position+=UDim2.fromOffset(0,2) end end
-- the real gear
local gear for _,x in P.PlayerGui.SoundToggles:GetDescendants() do if x:IsA("ImageLabel") and x.Image~="" then gear=x end end
local last for _,d in gui:GetChildren() do if d:IsA("Frame") and d.Size==UDim2.fromOffset(46,46) and d.Position.X.Offset==-38 then last=d end end
local o={} for _,x in P.PlayerGui.SoundToggles:GetDescendants() do if x:IsA("ImageLabel") then table.insert(o,x:GetFullName():sub(30).." "..x.Image:sub(-6).." "..tostring(x.ImageRectOffset)) end end
if last then for _,x in last:GetChildren() do if x:IsA("ImageLabel") and x.ImageRectSize.X>0 and x.Size==UDim2.fromScale(.78,.78) then for _,y in P.PlayerGui.SoundToggles:GetDescendants() do if y:IsA("ImageLabel") and (y.Parent.Name:find("Sett") or y.Parent.Name:find("Gear") or y.Name:find("Gear")) then x.Image=y.Image x.ImageRectOffset=y.ImageRectOffset x.ImageRectSize=y.ImageRectSize end end end end end
task.wait(.8) return table.concat(o,"\n")