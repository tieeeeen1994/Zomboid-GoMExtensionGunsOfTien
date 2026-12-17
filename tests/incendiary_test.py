"""The B-32's fire (shared/GunsOfTien/Incendiary.lua) against mocks: every hit lights, 10 s, a hit restarts it,
a client re-sends one zombie at most once a second. Needs lupa: py tests/incendiary_test.py"""
import os
import lupa
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
L=lupa.LuaRuntime()
src=open('Contents/mods/GoMExtensionGunsOfTien/42/media/lua/shared/GunsOfTien/Incendiary.lua',encoding='utf-8').read()
L.execute('''
now=0; mode="sp"; sent=0; H={}
Events=setmetatable({},{__index=function(t,k) t[k]={Add=function(f) H[k]=f end}; return t[k] end})
function getTimestampMs() return now end
function isClient() return mode=="cl" end
function isServer() return false end
function instanceof() return true end
function ZombRandFloat(a,b) return 0.999999 end
function sendClientCommand(...) sent=sent+1 end
IsoFlagType={burning=1}
GunsOfTien_AmmoTypes={BULLET_762x54_B32="b32"}
function Z(id) local z={fire=false,md={}}
 function z:getX() return 50 end function z:getY() return 0 end function z:isDead() return false end
 function z:isOnFire() return self.fire end function z:getOnlineID() return id end
 function z:getModData() return self.md end function z:setFireSpreadProbability(v) self.spread=v end
 function z:setFireKillRate(v) self.rate=v end function z:SetOnFire() self.fire=true end function z:StopBurning() self.fire=false end
 function z:getCurrentSquare() return nil end function z:isRemoteZombie() return false end return z end
W={getAmmoType=function() return "b32" end,getMaxRange=function() return 60 end}
P={getX=function() return 0 end,getY=function() return 0 end,isLocalPlayer=function() return true end}
list={}
function getCell() return {getZombieList=function() return {size=function() return #list end,get=function(_,i) return list[i+1] end} end} end
''')
L.execute(src)
L.execute('''
local zs={Z(1),Z(2),Z(3),Z(4)}
for _,z in ipairs(zs) do H.OnHitZombie(z,P,nil,W); assert(z.fire,"lit") end
local function run(ms) for i=1,ms/100 do now=now+100; for k=1,6 do H.OnTick() end end end
run(9800); assert(zs[1].fire,"still burning at 9.8 s")
H.OnHitZombie(zs[1],P,nil,W); run(400)
assert(zs[1].fire and not zs[2].fire,"restart / out at 10 s"); run(10000); assert(not zs[1].fire)
mode="cl"
''')
L.execute(src)
L.execute('''
local z=Z(7); list={z}
H.OnHitZombie(z,P,nil,W); assert(sent==1)
H.OnServerCommand("GunsOfTien","burn",{id=7,ms=10000}); z.fire=true
H.OnHitZombie(z,P,nil,W); now=now+900; H.OnHitZombie(z,P,nil,W); assert(sent==1,"throttled")
now=now+200; H.OnHitZombie(z,P,nil,W); assert(sent==2,"re-sent after 1 s")
''')
print('b32 fire ok: 4 of 4 lit at 50 tiles, 10 s, restart, MP throttle')
