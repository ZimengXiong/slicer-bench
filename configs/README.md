# Print settings

Every slicer gets the same print. PancakeSlicer, OrcaSlicer and Bambu Studio load the same `machine.json` and `filament.json`. PancakeSlicer and OrcaSlicer also share `process.json`. Bambu Studio has its own copy, `process-bambu.json`, because it names a few options differently.

| Setting | Value |
| --- | --- |
| Layers | 0.20 mm, first layer 0.20 mm |
| Nozzle, filament, bed | 0.4 mm, 1.75 mm at 1.24 g/cm³ and 100% flow, 350 × 350 mm |
| Outer wall width | 0.42 mm |
| All other widths | 0.45 mm |
| Walls | 4, Arachne, inner walls first |
| Top and bottom | 4 + 4 layers, monotonic, extra solid infill on slopes |
| Infill | 40% gyroid, printed after the walls, 25% overlap, not combined |
| Bridges | round 0.4 mm threads at 50 mm/s |
| Speed | outer wall 120, inner wall 200, infill 200, top surface 100, first layer 50, travel 350 mm/s |
| Acceleration | outer wall 3000, travel 7000, first layer 500, everything else 5000 mm/s² |
| Seam | back |
| Retraction | 0.8 mm at 30 mm/s for any travel over 1 mm and at each layer change |
| Off | brim, skirt, supports, wipe, Z hop, arcs, scarf seam, ironing, elephant foot, thin wall and gap fill, slowing for overhangs, small loops or cooling, avoiding walls on travel, object labels |

If a feature is missing from some slicers and the others can turn it off, it is off everywhere. The seam is at the back because all of the slicers except Gladius can put it there. Aligned seams change the speed ranking a lot, and the main README links to a run with them.

[parity.py](../bench/parity.py) checks the result. It reads the settings each slicer writes into its G-code and fails if one was ignored. Then it measures widths, speeds, accelerations, filament and shape from the moves themselves. [METHODOLOGY.md](../METHODOLOGY.md#checks) lists what it leaves out.

## Settings per test

The table above is the `standard` profile. The Voron plates, the XL tests and the functional part use it. [profiles.py](../bench/profiles.py) builds the others from it and changes only this:

| Profile | Used for | Changes |
| --- | --- | --- |
| `everyday` | single parts, Arachne walls | 2 walls, 15% gyroid |
| `fine` | fine detail | `everyday` with 0.12 mm layers |
| `tree` | tree supports | `everyday` with organic tree supports |
| `classic` | classic walls | `everyday` with classic walls and gap fill |

Tree supports are the organic kind in every slicer: 30° threshold measured from the bed, 40° branches with a 2 mm diameter and 0.8 mm tips, one hollow wall, 0.2 mm gap above and below, 0.35 mm gap to the side and two interface layers on top. Each slicer still decides where the branches go, so the amount of support plastic differs. The parity table lists it.

## What can't be matched

- **CuraEngine** treats a line as a rectangle and the others give it round edges. Its widths are set to 0.377 and 0.407 mm so that each line holds the same plastic as 0.42 and 0.45 mm elsewhere, and `xy_offset` moves its outer wall by the same 0.02 mm. Its gyroid came out 6% denser on a test cube, so its line distance is 1.08 mm. It can't add solid infill on slopes or print the first solid layer over infill as a bridge, so it uses 1 to 3% less filament on the Voron plates. On the small parts it ranges from 6% less on the 3DBenchy to 1% more on the 0.12 mm Moon crater.
- **MacSlice** has no Arachne. It uses fixed-width walls and fills what is left with gap fill, so its thin-wall and gap fill options stay on.
- **Gladius** has one line width, no gyroid, no Arachne, no seam or bridge options. It runs with 0.45 mm lines and crossed straight infill at 40%.
- **SuperSlicer** fills solid areas with slightly thinner lines and uses up to 1% less filament.
- **PrusaSlicer** uses one speed for every wall loop shorter than about 41 mm. It is set to 120 mm/s, which is right for outer walls, so its small inner loops print at 120 and not at 200 mm/s.
- **Mica** ends a part at its exact height with a thinner last layer when it stops between two layers.
- **Mica** and **MacSlice** use 0.45 mm for the outer wall on the first layer.
- **Cura** has no classic walls, so it is not in that test. PrusaSlicer, OrcaSlicer, Bambu Studio and PancakeSlicer are.

## What the benchmark used before

Only layer height, wall count, shell layers, infill pattern and density, brim and supports were set. Everything else was each slicer's default.

| | Pancake | Orca | Bambu | Prusa 2.8.1 | Super | Cura | Mica | MacSlice | Gladius |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Wall generator | Arachne | Arachne | Arachne | Arachne | Classic | Arachne | Arachne | own | own |
| Outer wall width, mm | 0.40 | 0.45 | 0.40 | 0.45 | 0.42 | 0.40 | 0.45 | 0.42 | 0.45 |
| Inner wall width, mm | 0.40 | 0.45 | 0.40 | 0.45 | 0.45 | 0.40 | 0.45 | 0.42 | 0.45 |
| Infill width, mm | 0.45 | 0.45 | 0.40 | 0.45 | 0.45 | 0.40 | 0.45 | 0.45 | 0.45 |
| First layer width | 0.50 mm | auto | 0.40 mm | 200% | 140% | 0.40 mm | 0.50 mm | 0.50 mm | 0.45 mm |
| Flow | 98% | 100% | 100% | 100% | 100% | 100% | 100% | 98% | 100% |
| Flow limit, mm³/s | 12 | 2 | 2 | none | none | none | 24 | 15 | none |
| Outer / inner wall speed, mm/s | 120 / 200 | 60 / 60 | 60 / 60 | 30 / 60 | 30 / 60 | 30 / 60 | 200 / 250 | 60 / 100 | 100 / 100 |
| Speed after the flow limit, mm/s | 120 / 172 | 25 / 25 | 28 / 28 | 30 / 60 | 30 / 60 | 30 / 60 | 200 / 250 | 60 / 100 | 100 / 100 |
| Infill / solid / top speed, mm/s | 200 / 200 / 100 | 100 / 100 / 100 | 100 / 100 / 100 | 80 / 20 / 15 | 90 / 30 / 30 | 60 / 30 / 30 | 300 / 250 / 100 | 150 / 120 / 60 | 100 / 100 / 100 |
| First layer / travel speed, mm/s | 50 / 350 | 30 / 120 | 30 / 120 | 30 / 130 | 30 / 130 | 30 / 120 | 45 / 350 | 30 / 250 | 100 / 200 |
| Default / outer wall acceleration, mm/s² | 5000 / 3000 | 500 / 500 | 500 / 500 | not set | not set | not set | 3000 / 3000 | 3000 / 2000 | 1000 / 1000 |
| Travel acceleration, mm/s² | 7000 | 10000 | 500 | not set | 1500 | not set | 7000 | 3000 | 1000 |
| Seam | aligned | aligned | aligned | aligned | cost | sharpest corner | aligned | aligned | none |
| Single wall on top surfaces | no | no | all top | no | yes | no | no | no | no |
| Extra solid infill on slopes | yes | yes | yes | yes | no | not available | yes | yes | not available |
| Minimum top thickness, mm | 0.8 | 0.6 | 0.6 | 0 | 0 | none | 0.7 | none | none |
| Fill small areas solid below, mm² | 15 | 15 | 15 | 70 | 4 | 0 | 0 | 70 | none |
| Infill overlap | 25% | 15% | 15% | 25% | 25% | 0.04 mm | 15% | 15% | 25% |
| Infill pattern | gyroid | gyroid | gyroid | gyroid | gyroid | gyroid | gyroid | gyroid | crossed lines |
| Bridges | thin, thick inside | thin, thick inside | thin, thick inside | thick | thick | off | thin, thick inside | thick | thin |
| Slow down for overhangs | yes | yes | yes | no | yes | no | yes | no | no |
| Slow down for cooling, layers under | 4 s | 5 s | 5 s | 5 s | 5 s | 5 s | 8 s | 6 s | no |
| Elephant foot, mm | 0 | 0 | 0 | 0 | 0 | 0 | 0.2 | 0.1 | 0 |
| Arcs | no | no | no | no | no | no | yes | no | no |
| G-code tolerance, mm | 0.012 | 0.010 | 0.010 | 0.0125 | 0.0125 | 0.025 | 0.008 | fixed | none |
| Retraction, mm | 0.8 | 0.8 | 0.8 | 2 | 2 | 6.5 | 0.7 | 0.8 | 0.8 |
| Z hop, mm | 0.4 | 0.4 | 0.4 | 0 | 0 | 0 | 0.2 | 0.4 | 0 |
| Wipe | yes | no | no | no | no | no | no | no | no |
| Skirt loops | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

Every slicer had 4 walls, 4 + 4 shell layers, 40% infill, 0.20 mm layers, no supports, no brim, no scarf seam and no combined infill.
