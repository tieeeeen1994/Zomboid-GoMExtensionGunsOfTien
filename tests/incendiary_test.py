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

# contact spread (single player): 1 s on the burning zombie's square or within 0.5 tiles lights the other one
L.execute('mode="sp"; now=100000')
L.execute(src)
L.execute('''
local all={}
local function at(x,y) local z=Z(0); z.x,z.y=x,y
 function z:getX() return self.x end function z:getY() return self.y end
 function z:isReanimatedForGrappleOnly() return false end
 function z:getCurrentSquare() return getCell():getGridSquare(math.floor(self.x),math.floor(self.y),0) end
 all[#all+1]=z; return z end
local sqs={}
function getCell() return {getZombieList=function() return {size=function() return 0 end} end,
 getGridSquare=function(_,x,y,z) local k=x..","..y; if not sqs[k] then
  local s={}; function s:getX() return x end function s:getY() return y end function s:getZ() return 0 end
  function s:has() return false end
  function s:getMovingObjects() local m={} for _,o in ipairs(all) do
   if math.floor(o.x)==x and math.floor(o.y)==y then m[#m+1]=o end end
   return {size=function() return #m end,get=function(_,i) return m[i+1] end} end
  sqs[k]=s end return sqs[k] end} end
local function run(ms, f) for i=1,ms/100 do now=now+100; if f then f() end; H.OnTick() end end
local A,B,C=at(10.5,10.5),at(10.2,10.8),at(11.1,10.5)       -- B same square, C next square 0.6 away
H.OnHitZombie(A,P,nil,W)
run(900); assert(not B.fire,"B not yet at 0.9 s")
run(200); assert(B.fire and B.rate==0.196,"B lit after 1 s")
run(2000); assert(not C.fire,"C never: other square, 0.6 tiles")
local G=at(10.3,10.9); run(1100); assert(G.fire,"chain")    -- next to A and B, both burning
-- sprinters side by side across square edges, 0.3 apart: lit after 1 s together
local D,E=at(20.9,5.5),at(21.2,5.5); H.OnHitZombie(D,P,nil,W)
run(1100,function() D.x=D.x+0.5; E.x=E.x+0.5 end); assert(E.fire,"sprinter lit")
-- contact broken half way: counts from zero again
local F,J=at(40.5,5.5),at(40.6,5.5); H.OnHitZombie(F,P,nil,W)
run(600); J.x=45.5; run(200); J.x=40.6; run(600); assert(not J.fire,"broken contact restarts")
run(500); assert(J.fire,"then lit")
''')
print('spread ok: 1 s same square, not 0.6 away next square, chain, sprinters, broken contact')

# the same on a dedicated server: the catch goes out to every client as `burn`
L.execute('''mode="sv"; now=200000; burnSent={}
function isServer() return true end
function sendServerCommand(m,c,a) burnSent[#burnSent+1]=a.id end''')
L.execute(src)
L.execute('''
local A,B=Z(11),Z(12); A.x,A.y,B.x,B.y=30.5,30.5,30.2,30.8
for _,z in ipairs({A,B}) do
 function z:getX() return self.x end function z:getY() return self.y end
 function z:isReanimatedForGrappleOnly() return false end function z:getOwnerPlayer() return "owner" end
 function z:getCurrentSquare() return getCell():getGridSquare(math.floor(self.x),math.floor(self.y),0) end end
local cell=getCell(); local gs=cell.getGridSquare
function getCell() return {getGridSquare=gs,getZombieList=function() return {size=function() return 2 end,
 get=function(_,i) return ({A,B})[i+1] end} end} end
-- the square mock lists `all` from the previous block: put these two there
local s=getCell():getGridSquare(30,30,0); local m={A,B}
function s:getMovingObjects() return {size=function() return 2 end,get=function(_,i) return m[i+1] end} end
H.OnClientCommand("GunsOfTien","ignite",{getPrimaryHandItem=function() return W end,getX=function() return 30 end,
 getY=function() return 30 end},{id=11})
assert(burnSent[1]==11,"hit sent")
for i=1,9 do now=now+100; H.OnTick() end; assert(#burnSent==1,"not yet")
for i=1,2 do now=now+100; H.OnTick() end; assert(burnSent[2]==12,"B caught, sent to clients")
''')
print('server spread ok: caught zombie broadcast as burn')
