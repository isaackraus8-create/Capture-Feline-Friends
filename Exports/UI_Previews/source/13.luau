local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1) local rgb=Color3.fromRGB
local gui=P.PlayerGui.ZzPreview local FU=game.ReplicatedStorage.Assets.Furniture
local function M(n) local t=FU:FindFirstChild(n) if t:IsA("Model") then return t end local m=Instance.new("Model") t:Clone().Parent=m return m end
for _,d in gui["Zz🏠 Furniture Shop"]:GetDescendants() do if d:IsA("TextLabel") then local v=d.Parent:FindFirstChildOfClass("ViewportFrame")
 if d.Text=="Basic TV" then Z.cat(M("TvBasic"),{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,0,134),Size=UDim2.fromOffset(166,136),ZIndex=6,Parent=d.Parent},{turn=208,zoom=1.02,high=.3})
 elseif d.Text=="Bookshelf" then v:Destroy() Z.cat(M("ShelfBasic"),{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,0,134),Size=UDim2.fromOffset(166,136),ZIndex=6,Parent=d.Parent},{turn=208,zoom=1.02,high=.3})
 elseif d.Text=="Small" or d.Text=="Bath" then if v then v:Destroy() end Z.cat(M(d.Text=="Small" and "BearPlush" or "TubBasic"),{AnchorPoint=Vector2.new(.5,1),Position=UDim2.new(.5,0,1,-18),Size=UDim2.fromOffset(74,58),ZIndex=6,Parent=d.Parent},{turn=208,zoom=1.15,high=.3}) end end end
for _,d in gui["Zz🐱 Cats at Home"]:GetDescendants() do if d:IsA("Frame") and d.Size==UDim2.fromOffset(166,222) then d.Position-=UDim2.fromOffset(12,0) end end
local mw=gui["Zz💌 Mailbox"] for _,d in mw:GetDescendants() do if d.Name=="Stamp" then d.Position-=UDim2.fromOffset(8,-6) end end
for i,t in {{"🐾 Visitors",C.Pink,true},{"🌈 Colors",rgb(160,206,250)}} do local f=Z.panel(mw,{AnchorPoint=Vector2.new(0,0),Position=UDim2.fromOffset(20+(i-1)*146,t[3] and -34 or -28),Size=UDim2.fromOffset(138,60),ZIndex=-2},t[2],{corner=16}) Z.text({Position=UDim2.fromOffset(8,7),Size=UDim2.new(1,-16,0,22),Text=t[1],TextColor3=W,ZIndex=-1,Parent=f},Z.dark(t[2]),2.5) end
mw.Position+=UDim2.fromOffset(0,14)
task.wait(2.5) return "ok"