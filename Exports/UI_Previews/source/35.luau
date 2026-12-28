local P=game.Players.LocalPlayer local s=P.ZzK3.Source
local function rp(t,a,b) local i,j=t:find(a,1,true) assert(i,a) return t:sub(1,i-1)..b..t:sub(j+1) end
s=rp(s,'if not t.roof then new("Frame"','if t.showSun then new("Frame"')
s=rp(s,'Z.Themes=T',[==[
T.Fish={rgb(160,226,255),rgb(255,246,214),rgb(110,204,226),rgb(255,236,190),rgb(250,220,160),pat="Fish",sun=rgb(255,250,200),col=rgb(96,190,236),props={{"Lighthouse",.93,.96,190,290,0,2},{"PalmBeach",.05,.98,170,230,0,3},{"RowBoat",.24,1.0,150,80,30,4},{"BeachBall",.38,1.0,54,54,0,4},{"BeachUmbrella",.55,1.0,120,110,0,4},{"Starfish",.68,1.0,52,46,0,4},{"Seashell",.79,1.0,60,50,0,4}}}
T.FishTropics={rgb(255,226,130),rgb(214,246,180),rgb(120,206,150),rgb(96,190,120),rgb(70,168,98),pat="Leaf",sun=rgb(255,250,190),col=rgb(96,200,130),props={{"TropicFalls",.88,.99,280,230,0,2},{"TropicBanana",.05,.99,160,210,0,3},{"TropicHut",.25,1.0,150,120,0,4},{"TropicPineapple",.42,1.0,70,80,0,4},{"TropicTotem",.56,1.0,80,120,0,4},{"TropicLilies",.71,1.0,100,56,0,4}}}
Z.Themes=T]==])
local i=s:find("function Z.index",1,true) local j=s:find("\nreturn Z",i,true) local f=s:sub(i,j)
f=rp(f,"function Z.index(zone,foundN)","function Z.fish(zone)") f=rp(f,'"📖 Cat Index"','"🐟 Fish Index"')
local a=f:find("local at=table.find",1,true) local b=f:find("local c=t.col local ban",a,true)
f=f:sub(1,a-1)..[==[local pl=zone=="Fish" and "Island" or "Tropics" local FM=R.Assets.Fish
	for n,id in {"Fish","FishTropics"} do local c=T[id].col local on=id==zone local f=new("Frame",{Position=U(on and 4 or 12,30+(n-1)*92),Size=U(on and 204 or 182,76),BackgroundColor3=W,ZIndex=3,Parent=ct},{K.corner(UDim.new(0,18)),K.stroke(Z.dark(c),on and 4 or 2.5),K.gradient(c:Lerp(W,on and .3 or .55),c:Lerp(W,on and 0 or .3))}) Fx.Halftone(W,.55,60,18).Parent=f
		local r=new("Frame",{AnchorPoint=A5,Position=UDim2.new(0,34,.5,-3),Size=U(on and 70 or 60,on and 70 or 60),BackgroundColor3=W,ZIndex=5,Parent=f},{K.corner(UDim.new(.5,0)),K.stroke(Z.dark(c),on and 4 or 3),K.gradient(c:Lerp(W,.6),c)}) Z.view(FM[n==1 and "Clownfish" or "Toucanfish"],{AnchorPoint=A5,Position=S(.5,.5),Size=S(1.1,1.1),ZIndex=6,Parent=r},{turn=-60,zoom=1.15,amb=rgb(225,225,225)})
		Z.text({Position=U(74,14),Size=UDim2.new(1,-84,0,23),Text=Config.FishPlaceById[n==1 and "Island" or "Tropics"].Name,TextColor3=W,TextXAlignment=Enum.TextXAlignment.Left,ZIndex=5,Parent=f},Z.dark(c),2.5) local b=new("Frame",{Position=U(76,45),Size=UDim2.new(1,-90,0,15),BackgroundColor3=Z.dark(c),ZIndex=5,Parent=f},{K.corner(UDim.new(.5,0))}) new("Frame",{Position=U(2,2),Size=UDim2.new(.3,0,1,-4),BackgroundColor3=rgb(255,222,96),ZIndex=6,Parent=b},{K.corner(UDim.new(.5,0))}) end
	]==]..f:sub(b)
f=rp(f,'Z.view(R.Assets.MotherCats[zone],{AnchorPoint=V(.5,1),Position=UDim2.new(0,86,1,-2),Size=U(170,132),ZIndex=5,Parent=ban},{zoom=1.12})','Z.view(FM[zone=="Fish" and "GoldenKoi" or "MacawFish"],{AnchorPoint=A5,Position=UDim2.new(0,86,.5,-4),Size=U(170,132),ZIndex=5,Parent=ban},{turn=-65,zoom=1.15,amb=rgb(225,225,225)})')
f=rp(f,'mi and mi.Name or "Mama"','Config.FishPlaceById[pl].Name')
f=rp(f,'for _,x in Config.Cats do if x.Zone==zone then','for _,x in Config.Fish do if Config.FishPlace(x.Id).Id==pl then')
f=rp(f,'" cats found"','" fish caught"')
f=rp(f,'Z.cat(x.Id,{Size=S(1,1),ZIndex=5,Parent=pic},{zoom=1.12})','Z.view(FM[x.Id],{Size=S(1,1),ZIndex=5,Parent=pic},{turn=-65,zoom=1.15,amb=rgb(225,225,225)})')
f=rp(f,'q[3] and -14 or -20),Size=U(140,q[3] and 62 or 52)','i==2 and -14 or -20),Size=U(140,i==2 and 62 or 52)')
s=s:sub(1,j)..f..s:sub(j)
P.ZzK3:Destroy() local m=Instance.new("ModuleScript") m.Name="ZzK3" m.Source=s m.Parent=P require(m).fish("Fish") task.wait(2) return "ok"