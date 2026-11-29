--[[
    Guns of Tien -- Ammo Maker's clean-up for dropped links (shared/GunsOfTien/BeltLinks.lua).
    Ammo Maker drops a fired link with its casing as the shot's extra item, and puts both on its clean-up list
    (ammoMakerItemCleanUpAddModData: with Hot Brass when Persistent Casings is on, without it always), which every ten
    in-game minutes removes items older than its DroppedCasingsLifetime option (hours, 0 = never). Its removal
    compares "ammomaker." .. getType() with the listed type, so only its own items are ever removed. The shared file
    sends links here instead; they go on Guns of Tien's clean-up queue (CasingCleanUp.lua, which since 2026-11-30 also
    takes Ammo Maker's casings), matched by full type: one link of the type on the square, on the same schedule and
    lifetime. Nothing is noted while the lifetime is 0.
--]]

if isClient() then return end

require "GunsOfTien/CasingCleanUp"

local BeltLinks = GunsOfTien_BeltLinks

function BeltLinks.noteDropped(link, x, y, z)
    GunsOfTien_CleanUp.note(link, x, y, z, true)
end
