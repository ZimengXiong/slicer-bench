# Methodology

## Slicers

| Slicer | Version | Linux | macOS | Windows |
| --- | --- | --- | --- | --- |
| PancakeSlicer | 0.6.2-dev, 0.6.1-dev, 0.5.15 | yes | yes | yes |
| OrcaSlicer | 2.5.4 | yes | yes | yes |
| Bambu Studio | 02.09.02.65 | yes | yes | yes |
| PrusaSlicer | 2.9.8 | yes | yes | yes |
| CuraEngine | 5.14.1 | yes | yes | yes |
| SuperSlicer | 2.5.59.13 | yes | yes | yes |
| Mica | commit ff33da4 | yes | yes | |
| Gladius | 0.3.0a | yes | | |
| MacSlice | commit 6185076 | | yes | |

All of them are the official builds, except Mica and MacSlice, which the workflow compiles from a fixed commit with a current Rust or Swift compiler. PrusaSlicer stopped publishing Linux files on GitHub after 2.8.1, so the Linux build is the official Flathub package at a fixed commit. We run its program directly with the libraries it ships with, without the Flatpak sandbox. The two PancakeSlicer dev builds are checked against [dev.sha256](bench/dev.sha256).

Three things to know when comparing them:

- PancakeSlicer runs as its command-line engine, `nonplanar_slice_tool`, which is the program its desktop app starts. CuraEngine, Gladius, Mica and MacSlice are command-line programs too. OrcaSlicer, Bambu Studio, PrusaSlicer and SuperSlicer only come as one desktop program, so we use its command-line mode, and that loads more at startup. It matters most on parts that slice in under a second, such as the Pi 4 case.
- PancakeSlicer gets `--force-planar`, which turns off its curved layers. Every slicer prints flat layers here.
- PancakeSlicer 0.6.1-dev and 0.6.2-dev are development builds. 0.5.15 is an older stable release. OrcaSlicer, Bambu Studio, PrusaSlicer, SuperSlicer and CuraEngine are the latest stable releases. SuperSlicer's is from 2024. PrusaSlicer 3.0 and SuperSlicer 2.7 only have prereleases, which we don't test. Gladius is an alpha from 2022, and Mica and MacSlice are source commits.

## Tests

| Workflow | What it slices | Machines | Trials |
| --- | --- | --- | ---: |
| `single-part-bench` | six everyday parts, one at a time | Linux | 10 |
| `speed-mem-bench` | all 155 Voron 2.4 parts on 9 plates | Linux, macOS, Windows | 5, 4, 5 |
| `xl-stress-bench` | a full 350 × 350 mm plate and a 4× 3DBenchy | Linux | 5 |
| `situations-bench` | fine layers, tree supports, a functional part, Arachne and classic walls | Linux | 5 |

Every model is public. [models.json](bench/models.json) has the link, license and checksum of each one, and [plates.sha256](bench/plates.sha256) has the checksum of every plate we build from them.

No machine slices all nine plates, because that would take too long. Each plate still gets its 5 or 4 trials on different machines, and each machine slices its plates with every slicer.

The XL plate is packed by [cases.py](bench/cases.py). It takes the Voron 2.4 parts with the most plastic for their footprint first and places each one in the first free spot, 3.5 mm apart, until nothing else fits. That gives 53 parts in 344 × 344 mm.

## Settings

Every slicer gets the same layers, walls, infill, line widths, speeds, accelerations and seam. [configs/README.md](configs/README.md) has the full list and what can't be matched.

CuraEngine and MacSlice read one STL with all parts in it. The others read the same parts as a 3MF. Giving CuraEngine each part as its own file made the XL plate about a third slower in a local test, so it keeps the single file.

## Timing

GitHub gives each job a random machine, and some are much faster than others. Seconds from two jobs can't be compared. So each machine slices the same model with every slicer, one after another, and we divide each time by PancakeSlicer 0.6.2-dev's time in the same pass. The results show the median of those ratios. With several models, it is the geometric mean of the medians.

The charts and result files also give seconds. Those are medians over different machines, so they can disagree slightly with the ratios. The ratios are the fair comparison. Where a chart bar covers several plates or parts, its seconds are the geometric mean for one of them, so they are not the time for all nine plates.

We time the whole program from start to exit. Each slicer first slices one small part, untimed. The order changes between passes. The checks run after all slicers have finished a model, never during a timed slice.

The Voron ranking uses all nine plates. The macOS machines are virtual M1s with three cores, and their times vary more than on Linux and Windows.

## Memory

Peak memory is the most physical memory the program used at any moment, in MiB (1024 × 1024 bytes): `ru_maxrss` on Linux and macOS, `PeakWorkingSetSize` on Windows. Before each job a small program fills 300 MiB to check the reading.

## Checks

A slice counts only if it passes both checks. A run with one bad slice fails.

1. The file has the right number of layers and the right height, every part is there at full height, nothing is printed outside the parts, and the extruded filament matches what the slicer reports.
2. [parity.py](bench/parity.py) reads the settings each slicer wrote into the file and fails if one was ignored. It then measures walls, sparse infill, solid infill and travel from the moves. The median width, speed and acceleration of each must be within 3% of the setting, and at least 97% of the length of the outer walls, inner walls and sparse infill above the first layer must be printed at the right speed. The filament, without supports, must be within 3% of OrcaSlicer's.

For one trial of each model it also compares the outline of every layer with OrcaSlicer's and PrusaSlicer's. They must overlap by 99.5%.

What these checks don't cover, or allow:

- **Gladius** is only checked for height, layers and parts, because it has no gyroid infill, no Arachne and one line width.
- **CuraEngine** gets 7% for filament and 98% for the outline, because it can't add solid infill under slopes and treats horizontal faces differently.
- **PrusaSlicer** prints inner walls shorter than about 41 mm at 120 mm/s where the others use 200. One setting covers all its small loops, and we set it for the outer wall. Its inner wall is only checked by the median.
- **Mica** gets 99% for the outline and may have extra layers at the exact top of a part. See below.
- The width of solid infill is not checked for any slicer. SuperSlicer's is up to 8% off.
- Top surface and first layer speeds are set, but not checked.
- Where the infill lines run is not compared.

When a part ends between two layers, Mica prints its last layer at the exact height of the part, and the others round to a full layer. Plate 7 has a part that is 11.998 mm tall and one that is 21.598 mm, so Mica writes 172 layers there and the others write 170. Both parts are complete, and so is the plate, at 34.0 mm. The checks count such a layer only if a part really ends at that height. Earlier versions of this page said that Mica's plate 7 stops short, which was wrong.
