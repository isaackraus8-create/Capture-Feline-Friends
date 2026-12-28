local P=game.Players.LocalPlayer local Z=require(P.ZzKit2) local K,Fx,C,new=Z.K,Z.Fx,Z.C,Z.new local W=Color3.new(1,1,1) local g=P.PlayerGui.ZzPreview
for _,d in g:GetDescendants() do if d:IsA("TextLabel") and d.Text:find("5 / 13") then for _,f in d.Parent:GetChildren() do if f:IsA("Frame") then f.Size=UDim2.new(.385,0,1,-8) end end end end
local win=g:FindFirstChild("Zz📖 Cat Index")
for i,t in {{"🐱 Cats",Color3.fromRGB(110,200,222),true},{"🐟 Fish",Color3.fromRGB(150,214,160),false}} do
 local f=Z.panel(win,{AnchorPoint=Vector2.new(0,1),Position=UDim2.new(.5,40+(i-1)*150,0,t[3] and -14 or -20),Size=UDim2.fromOffset(140,t[3] and 62 or 52),ZIndex=-2},t[2],{corner=16,dark=t[3] and Color3.fromRGB(38,112,140) or nil})
 Z.text({Position=UDim2.fromOffset(8,8),Size=UDim2.new(1,-16,0,26),Text=t[1],TextColor3=W,ZIndex=-1,Parent=f},Z.dark(t[2]),2.5)
end task.wait(.4) return tostring(win)