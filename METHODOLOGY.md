# Methodology

## Slicers

| Slicer | Version | Linux | macOS | Windows |
| --- | --- | --- | --- | --- |
| PancakeSlicer | 0.6.2-dev, 0.6.1-dev, 0.6.0 | yes | yes | yes |
| OrcaSlicer | 2.5.4 | yes | yes | yes |
| Bambu Studio | 02.09.02.65 | yes | yes | yes |
| PrusaSlicer | 2.9.8 | yes | yes | yes |
| CuraEngine | 5.14.1 | yes | yes | yes |
| SuperSlicer | 2.5.59.13 | yes | yes | yes |
| Mica | commit ff33da4 | yes | yes | |
| Gladius | 0.3.0a | yes | | |
| MacSlice | commit 6185076 | | yes | |

All of them are the official builds, except Mica and MacSlice, which have none and are compiled in the workflow. PrusaSlicer stopped publishing Linux files on GitHub after 2.8.1, so the Linux build is the official Flathub package at a fixed commit. We run its program directly with the libraries it ships with, without the Flatpak sandbox. The two PancakeSlicer dev builds are checked against [dev.sha256](dev.sha256).

## Tests

| Workflow | What it slices | Machines | Trials |
| --- | --- | --- | ---: |
| `single-part-bench` | six everyday parts, one at a time | Linux | 10 |
| `speed-mem-bench` | Voron 2.4 plates 1 to 7 | Linux, macOS, Windows | 5, 4, 5 |
| `xl-stress-bench` | a full 350 × 350 mm plate and a 4× 3DBenchy | Linux | 5 |
| `situations-bench` | fine layers, tree supports, a functional part, Arachne and classic walls | Linux | 5 |

Every model is public. [models.json](models.json) has the link, license and checksum of each one, and [plates.sha256](plates.sha256) has the checksum of every plate we build from them.

The XL plate is packed by [cases.py](cases.py). It takes the Voron 2.4 parts with the most plastic for their footprint first and places each one in the first free spot, 3.5 mm apart, until nothing else fits. That gives 53 parts in 344 × 344 mm.

## Settings

Every slicer gets the same layers, walls, infill, line widths, speeds, accelerations and seam. [configs/README.md](configs/README.md) has the full list and what can't be matched.

CuraEngine and MacSlice read one STL with all parts in it. The others read the same parts as a 3MF. Giving CuraEngine each part as its own file made the XL plate about a third slower in a local test, so it keeps the single file.

## Timing

GitHub gives each job a random machine, and some are much faster than others. Seconds from two jobs can't be compared. So each machine slices the same model with every slicer, one after another, and we divide each time by PancakeSlicer 0.6.2-dev's time in the same pass. The results show the median of those ratios. With several models, it is the geometric mean of the medians.

The charts and result files also give seconds. Those are medians over different machines, so they can disagree slightly with the ratios. The ratios are the fair comparison.

We time the whole program from start to exit. Each slicer first slices one small part, untimed. The order changes between passes. The checks run after all slicers have finished a model, never during a timed slice.

The Voron ranking uses plates 1 to 6. Mica's plate 7 stops at 34.0 of 34.4 mm, so Mica is not run there, and plate 7 is reported on its own.

## Memory

Peak memory is the most physical memory the program used at any moment: `ru_maxrss` on Linux and macOS, `PeakWorkingSetSize` on Windows. Before each job a small program fills 300 MiB to check the reading.

## Checks

A slice counts only if it passes both checks. A run with one bad slice fails.

1. The file has the right number of layers and the right height, every part is there at full height, nothing is printed outside the parts, and the extruded filament matches what the slicer reports.
2. [parity.py](parity.py) reads the settings each slicer wrote into the file and fails if one was ignored. It then measures wall and infill widths, speeds and accelerations from the moves. Each must be within 3% of the setting, and the filament, without supports, within 3% of OrcaSlicer's.

For one trial of each model it also compares the outline of every layer with OrcaSlicer's and PrusaSlicer's. They must overlap by 99.5%.

CuraEngine gets wider limits, 7% for filament and 98% for the outline, because it can't add solid infill under slopes and treats horizontal faces differently. Gladius is only checked for height, layers and parts, because it has no gyroid infill, no Arachne and one line width.
