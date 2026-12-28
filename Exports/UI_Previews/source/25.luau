local P=game.Players.LocalPlayer local s=P.ZzK3.Source local function rep(a,b) local i,j=s:find(a,1,true) assert(i,a) s=s:sub(1,i-1)..b..s:sub(j+1) end
rep('{K.corner(UDim.new(0,20)),K.gradient(t[1],t[2])})','{K.corner(UDim.new(0,24))}) new("Frame",{Size=S(1,1),BackgroundColor3=W,ZIndex=0,Parent=b},{K.gradient(t[1],t[2])})')
rep('Position=U(-17,-12),Size=UDim2.new(1,34,1,30)','Position=U(-19,-14),Size=UDim2.new(1,38,1,32)')
rep('{turn=p[6],fit=true','{turn=p[6]>=100 and p[6]-180 or p[6],fit=true')
P.ZzK3:Destroy() local m=Instance.new("ModuleScript") m.Name="ZzK3" m.Source=s m.Parent=P require(m).index("CoralLagoon") task.wait(2) return 1