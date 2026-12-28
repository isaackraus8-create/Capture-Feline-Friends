local c=require(game.ReplicatedStorage.Shared.Config) local f={} for _,x in c.Fish do table.insert(f,x.Id..":"..x.Rarity..":"..tostring(c.FishPlace(x.Id)).." "..(typeof(c.FishPlace(x.Id))=="table" and tostring(c.FishPlace(x.Id).Id) or "")) end
local p={} for k,v in c.FishPlaceById do table.insert(p,k.."="..v.Name) end
local s=game.Players.LocalPlayer.ZzK3.Source local i=s:find("function Z.view",1,true)
return table.concat(f," ").."\n"..table.concat(p,",").."\n"..s:sub(i,i+1500)