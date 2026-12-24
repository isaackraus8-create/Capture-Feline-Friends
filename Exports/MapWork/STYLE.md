# Map style guide (Capture Feline Friends, 2026-12-22)

Owner's wish: a cosy, painted, toy-like world with depth; a valley of rocky terraces with grass tops, waterfalls and ruins; a round
spawn with a free-standing pink pet store. References are inspiration only: never copy a design from them, no creatures from them.
Reference pictures: `C:/Users/micha/AppData/Local/Temp/claude/5d9a625c99deabff/dbc734b2-aabf-41ae-a6ac-bc203e564023/images/22.webp` (nine meadow/village tiles), `23.webp` (zone tiles), `24.webp` (the spawn), `6.jpg`, `13.jpg` (rock and grass).

## Shapes
- Chunky, slightly oversized, wide bevels that catch light; tapered posts, nothing thin or spiky. Slightly uneven, hand-made (`wob`), never crooked.
- Few big shapes, then a few medium, then very few small. Empty surface is good. Cat motifs (ears, paw prints) are used sparingly and on purpose.
- Everything touches what holds it up; nothing floats, no two faces in the same plane (keep 0.05 or more between them), no holes seen from the front or sides.
- Scale: a player is 5 studs tall, a door 9, a bench seat 1.8 high, a fence 3.6, a lamp 11, an oak 16-24, a cliff step 14-30.

## Colour (light and colour lead the eye)
- Only palette names from `kit.P`. Every piece gets lo/hi colours: cool violet-leaning darks below, warm lights on top. No pure gray or black.
- Saturation order: cats and boxes (not ours) > landmark (shop, fountain) > flowers and path edges > ground and trees > cliffs > far shapes.
- So rocks stay calm lavender-gray, flowers are small bright accents in groups of 3-5, pink belongs to the shop, banners and paw signs.

## Triangles (phones!)
prop 100-500, bush 300-700, tree 900-2000, cliff module 600-2200, far shape 100-400, fountain/lamp up to 1500, pet store up to 14000 over all layers.
Models repeat many times, so every triangle counts; use n=6-8 on small tubes, sub=1 on small balls.

## Files
`kit.py` is shared: do not edit it (ask the lead). Make your own `<file>.py` that does `from kit import *`, defines one function per model returning a `Model`,
and ends with `main("<file>", {...})`. Run: `"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b -t 2 --factory-startup -P <file>.py -- --sheet`
(add model names to do only some; `--noexport` for looks only). It writes `out/<file>.glb`, `out/<file>.json`, `renders/<file>.png`.
Look at the sheet with the Read tool, compare with the reference tiles, fix, repeat until it is really good. Judge silhouettes, colours, contacts.
Front = -Y in Blender. Base centre at the origin, z = 0 is the ground (sink roots/rocks 0.3-1 below it).
Layers become separate MeshParts: "Main" for the body, "Leaves" for foliage that sways, "Glow" for lit glass (flag material="Neon"),
"Glass"/"Water" (flag transparency), other names only for parts a script must move (say "Rotor").
