local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1) local gui=P.PlayerGui.ZzPreview local A5=Vector2.new(.5,.5)
local src={} local on=false for l in (P.PlayerScripts.Controllers.UIKit.Source.."\n"):gmatch("([^\n]*)\n") do if l:find("^function UIKit.CatEars") then on=true end if on then table.insert(src,l) if l=="end" then break end end end
local hosts={} for _,d in gui:GetDescendants() do if d.Name=="Ear" then hosts[d.Parent]=d.Size.X.Offset d:Destroy() end end
for f,s in hosts do local rim=f:FindFirstChildOfClass("UIStroke") rim=rim and rim.Color or W local g=f:FindFirstChildOfClass("UIGradient") local c=g and g.Color.Keypoints[2].Value or W
 for _,sd in {-1,1} do local sz=s*1.02
  -- a triangle ear: outer in the rim colour, inner in the button's
  local o=new("ImageLabel",{Name="Ear",BackgroundTransparency=1,Image=K.Images.Ear,ImageColor3=W,AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,sd*f.Size.X.Offset*.3,0,s*.36),Size=UDim2.fromOffset(sz*sd,sz),Rotation=sd*8,ZIndex=-1,Parent=f}) end end
for _,d in gui:GetDescendants() do if d:IsA("ImageLabel") and d.Name=="Bells" then d.Visible=false end end
task.wait(.8) return table.concat(src,"\n")