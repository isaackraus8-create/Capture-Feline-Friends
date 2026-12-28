local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx=Z.K,Z.Fx local g=P.PlayerGui.ZzPreview local ct,wrong
for _,d in g:GetDescendants() do if d.Name=="SunnyDesert" then if d:IsA("Frame") then ct=d.Parent else wrong=d.Parent end end end
for _,c in wrong:GetChildren() do if c:IsA("Frame") then c.Parent=ct end end
for _,d in ct:GetDescendants() do if d:IsA("TextLabel") and d.Text:find("5 / 8") then d.Text=d.Text:gsub("5 / 8","5 / 13") end if d:IsA("TextLabel") and d.Text=="Meadow Mama" then
 local b=Fx.Burst("",Color3.fromRGB(255,226,110),Color3.fromRGB(190,126,20),88,{Position=UDim2.new(0,566,.5,0),ZIndex=6,Parent=d.Parent}) K.Icon("Gift",{AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.fromScale(.6,.6),ZIndex=8,Parent=b}) end end
task.wait(.8) return "ok"