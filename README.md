# Voron 2.4 slicing benchmark

Slicing time and peak memory on GitHub's Linux, macOS and Windows runners, using parts from the [Voron 2.4](https://github.com/VoronDesign/Voron-2/tree/7b32e405f0719881cca782500c822e01e3b16bf2/STLs).

*Note: I am affiliated with PancakeSlicer*

All numbers below come from [this GitHub Actions run](https://github.com/ZimengXiong/slicer-bench/actions/runs/51736678659). The logs, results and the Linux and macOS G-code are attached to it. GitHub deletes them after a while, so the results are also in [speed-and-memory.csv](speed-and-memory.csv).

## Slicing time

<img src="charts/speed.png" width="600" alt="Slicing time on Linux, macOS and Windows">

Time relative to PancakeSlicer 0.6.1-dev on plates 1, 2 and 4. Lower is faster.

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.1-dev `--low-memory` | 1.07× | 1.16× | 1.04× |
| PancakeSlicer 0.6.0 | 1.89× | 2.03× | 1.45× |
| OrcaSlicer 2.5.4 | 2.17× | 2.25× | 1.56× |
| CuraEngine 5.14.1 | 2.15× | 2.40× | 1.96× |
| PancakeSlicer 0.5.15 | 2.37× | 2.56× | 1.84× |
| Gladius 0.3.0a | 2.31× | | |
| Bambu Studio 02.09.02.65 | 2.56× | 2.98× | 2.04× |
| Mica ff33da4 | 2.51× | 2.55× | |
| PrusaSlicer 2.8.1 (2.9.8 on macOS) | 2.81× | 3.30× | 2.09× |
| SuperSlicer 2.5.59.13 | 3.36× | 3.32× | 3.07× |
| MacSlice 6185076 | | 6.56× | |

An empty cell means we didn't run that slicer on that system.

### With aligned seams

The seam is at the back in the results above, because that is the one position all of them share except Gladius. Most slicers default to aligned seams, which take PrusaSlicer, OrcaSlicer and Bambu Studio much longer to place. CuraEngine has no aligned seam and uses the sharpest corner here. These are the times [with aligned seams](https://github.com/ZimengXiong/slicer-bench/actions/runs/51738250365):

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.1-dev `--low-memory` | 1.09× | 1.12× | 1.10× |
| CuraEngine 5.14.1 | 1.85× | 2.02× | 1.73× |
| Gladius 0.3.0a | 1.92× | | |
| PancakeSlicer 0.6.0 | 2.43× | 2.73× | 1.92× |
| SuperSlicer 2.5.59.13 | 2.94× | 3.04× | 2.84× |
| OrcaSlicer 2.5.4 | 3.37× | 4.07× | 2.31× |
| Bambu Studio 02.09.02.65 | 3.40× | 4.45× | 2.91× |
| Mica ff33da4 | 3.43× | 3.65× | |
| PrusaSlicer 2.8.1 (2.9.8 on macOS) | 3.57× | 4.47× | 3.08× |
| PancakeSlicer 0.5.15 | 3.99× | 3.95× | 3.65× |
| MacSlice 6185076 | | 5.83× | |

## Peak memory

<img src="charts/memory.png" width="600" alt="Peak memory on Linux, macOS and Windows">

Plate 7, which has 28 parts. One run per slicer and system. 1 MB here is 1024 × 1024 bytes.

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev `--low-memory` | 259 MB | 287 MB | 268 MB |
| PancakeSlicer 0.6.1-dev | 417 MB | 529 MB | 485 MB |
| CuraEngine 5.14.1 | 825 MB | 872 MB | 545 MB |
| SuperSlicer 2.5.59.13 | 929 MB | 1,177 MB | 1,082 MB |
| Gladius 0.3.0a | 1,297 MB | | |
| PrusaSlicer 2.8.1 (2.9.8 on macOS) | 1,804 MB | 1,929 MB | 1,544 MB |
| PancakeSlicer 0.6.0 | 1,751 MB | 1,816 MB | 1,691 MB |
| MacSlice 6185076 | | 1,951 MB | |
| PancakeSlicer 0.5.15 | 2,169 MB | 2,033 MB | 2,133 MB |
| Bambu Studio 02.09.02.65 | 2,163 MB | 2,379 MB | 1,990 MB |
| OrcaSlicer 2.5.4 | 2,969 MB | 2,532 MB | 2,867 MB |

Mica is missing because its plate 7 G-code stopped short of the full height in a test run on macOS, so we left it out of this plate on every system. Memory for plates 1, 2 and 4 is in the CSV.

## Do they slice the same print?

Yes, as closely as each slicer allows. All of them use the settings in [configs](configs), and PancakeSlicer and OrcaSlicer load the same files. [configs/README.md](configs/README.md) lists every setting, what the benchmark used before, and what can't be matched.

Before this, each slicer kept its own line widths and speeds. OrcaSlicer and Bambu Studio also ran without a filament profile, which held them to 2 mm³/s.

| Plate 1 | Filament | was | Print time | was | Outer wall | was | Same shape as Orca |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer | 174.3 g | 164.1 g | 6h 54m | 6h 55m | 0.42 mm | 0.39 mm | 100.0% |
| OrcaSlicer | 174.1 g | 171.5 g | 6h 52m | 21h 50m | 0.42 mm | 0.45 mm | 100.0% |
| Bambu Studio | 174.1 g | 169.0 g | 6h 55m | 23h 29m | 0.42 mm | 0.40 mm | 100.0% |
| PrusaSlicer | 174.4 g | 177.0 g | 6h 28m | 15h 27m | 0.42 mm | 0.45 mm | 100.0% |
| Mica | 174.3 g | 173.3 g | 6h 31m | 5h 31m | 0.42 mm | 0.45 mm | 100.0% |
| SuperSlicer | 172.4 g | 168.1 g | 6h 52m | 13h 01m | 0.42 mm | 0.42 mm | 100.0% |
| MacSlice | 173.9 g | 169.3 g | 6h 49m | 9h 59m | 0.42 mm | 0.41 mm | 99.9% |
| CuraEngine | 169.3 g | 170.0 g | 6h 16m | 14h 39m | 0.42 mm | 0.44 mm | 99.8% |
| Gladius | 170.7 g | 170.7 g | 5h 34m | 9h 44m | 0.45 mm | 0.45 mm | 97.2% |

Print time comes from one motion planner that reads every file, because each slicer's own estimate works differently. The last column compares the outline of every layer with OrcaSlicer's. Plates 2 and 4 look much the same, and the tables for all three systems are in the run.

CuraEngine uses less filament because it can't add solid infill on slopes. Gladius has no gyroid infill, so it prints crossed straight lines.

All PancakeSlicer versions, with and without `--low-memory`, write exactly the same G-code commands. This held for every plate on every system. The commands do differ slightly between Linux, macOS and Windows.

## Method

**What we slice.** We packed the 155 Voron STL files onto nine 350 mm plates and use four of them. Every slicer gets the same settings: 0.20 mm layers, 0.42 mm outer walls, 0.45 mm for everything else, four walls, four top and bottom layers and 40% gyroid infill.

**Why ratios.** GitHub gives each job a random machine, and some have much faster CPUs than others. Seconds from two jobs can't be compared. So each machine slices the same plate with every slicer, one after another, and we divide each time by PancakeSlicer 0.6.1-dev's time on that machine.

**Time.** Each slicer first slices one small part, untimed. Then we time the whole program from start to exit. The slicer order changes between machines and plates. Each plate runs on three machines for Linux and Windows, and two for macOS. We take the median ratio for each plate, then the geometric mean of the three plates.

**Memory.** We record the most physical memory the slicer used at any moment, as reported by the system: `ru_maxrss` on Linux and macOS, `PeakWorkingSetSize` on Windows. Before each job we check this with a small program that fills 300 MB. It reads about 310 MB on all three systems.

**Checks.** For every file we check the layer count, the print height, that every part is there at its full height, and that nothing is printed outside the parts. We also add up the extruded filament and compare it with what the slicer reports. All 368 slices in this run passed. [parity.py](parity.py) also stops the run if a slicer ignores a setting, or if its widths, speeds, filament or shape drift from the others.

## Run it

Fork the repo and start `speed-mem-bench` from the Actions tab. It takes about 10 minutes, or about 17 the first time. The workflow is in [speed-mem-bench.yml](.github/workflows/speed-mem-bench.yml).

The older test, which sliced all 155 files one at a time on a Ryzen 9 9950X, is in [results.csv](results.csv).
