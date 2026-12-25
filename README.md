# Voron 2.4 slicing benchmark

Slicing time and peak memory on GitHub's Linux, macOS and Windows runners, using parts from the [Voron 2.4](https://github.com/VoronDesign/Voron-2/tree/7b32e405f0719881cca782500c822e01e3b16bf2/STLs).

*Note: I am affiliated with PancakeSlicer*

All numbers below come from [this GitHub Actions run](https://github.com/ZimengXiong/slicer-bench/actions/runs/51724750192). The logs, results and Linux G-code are attached to it. GitHub deletes them after a while, so the results are also in [speed-and-memory.csv](speed-and-memory.csv).

## Slicing time

<img src="charts/speed.png" width="600" alt="Slicing time on Linux, macOS and Windows">

Time relative to PancakeSlicer 0.6.1-dev on plates 1, 2 and 4. Lower is faster.

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.1-dev `--low-memory` | 1.10× | 1.19× | 1.08× |
| CuraEngine 5.14.1 | 1.54× | 1.60× | 1.48× |
| PancakeSlicer 0.6.0 | 2.33× | 2.45× | 1.84× |
| OrcaSlicer 2.5.4 | 2.85× | 3.00× | 2.05× |
| PrusaSlicer 2.8.1 (2.9.8 on macOS) | 3.25× | 3.65× | 2.63× |
| PancakeSlicer 0.5.15 | 3.60× | 3.38× | 3.26× |
| Mica ff33da4 | 3.54× | 3.40× | |
| SuperSlicer 2.5.59.13 | 3.95× | 3.55× | 3.66× |
| Bambu Studio 02.09.02.65 | 4.02× | 4.53× | 3.31× |
| MacSlice 6185076 | | 4.26× | |

An empty cell means we didn't run that slicer on that system.

## Peak memory

<img src="charts/memory.png" width="600" alt="Peak memory on Linux, macOS and Windows">

Plate 7, which has 28 parts. One run per slicer and system. 1 MB here is 1024 × 1024 bytes.

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev `--low-memory` | 291 MB | 323 MB | 291 MB |
| PancakeSlicer 0.6.1-dev | 506 MB | 585 MB | 539 MB |
| CuraEngine 5.14.1 | 857 MB | 866 MB | 569 MB |
| SuperSlicer 2.5.59.13 | 1,051 MB | 1,268 MB | 1,182 MB |
| PrusaSlicer 2.8.1 (2.9.8 on macOS) | 1,483 MB | 1,933 MB | 1,528 MB |
| PancakeSlicer 0.6.0 | 1,905 MB | 1,956 MB | 1,753 MB |
| MacSlice 6185076 | | 2,083 MB | |
| PancakeSlicer 0.5.15 | 2,267 MB | 2,171 MB | 2,209 MB |
| OrcaSlicer 2.5.4 | 2,551 MB | 2,168 MB | 2,186 MB |
| Bambu Studio 02.09.02.65 | 2,659 MB | 2,220 MB | 2,386 MB |

Mica is missing because its plate 7 G-code stopped short of the full height in a test run on macOS, so we left it out of this plate on every system. Memory for plates 1, 2 and 4 is in the CSV.

## Is the G-code the same?

PancakeSlicer 0.6.1-dev, with and without `--low-memory`, writes exactly the same G-code commands as 0.6.0 and 0.5.15. This held for every plate on every system where we ran them. Only comments differ: the date, the build id and a few new settings listed at the end of the file. The commands do differ slightly between Linux, macOS and Windows.

PancakeSlicer is based on OrcaSlicer, so we also gave OrcaSlicer 2.5.4 the same printer, filament and print settings and compared the Linux files:

| | Plate 1 | Plate 2 | Plate 4 |
| --- | ---: | ---: | ---: |
| Layers, both | 225 | 100 | 100 |
| Extrusion moves, Pancake | 1,118,736 | 920,958 | 1,713,569 |
| Extrusion moves, Orca | 1,116,644 | 919,524 | 1,710,247 |
| Filament, Pancake | 164.10 g | 126.95 g | 226.33 g |
| Filament, Orca | 163.91 g | 126.82 g | 226.09 g |
| Print time, Pancake | 6h 20m 32s | 5h 1m 36s | 9h 19m 8s |
| Print time, Orca | 6h 19m 11s | 5h 0m 47s | 9h 18m 22s |
| Pancake's extrusion lines also in Orca's file | 98.1% | 98.0% | 98.1% |

Walls, solid infill, bridges and top and bottom surfaces use the same length of filament to the nearest millimeter. The gyroid infill uses 0.6 to 0.8% more in PancakeSlicer.

We made these OrcaSlicer files on our own Linux machine with the profiles in [orca-matched](orca-matched), and compared them with [compare_gcode.py](compare_gcode.py). The timed runs above don't use these profiles. They only set the options listed below, so OrcaSlicer kept its own line widths and speeds there and its G-code differs more, with about 4% more filament.

## Method

**What we slice.** We packed the 155 Voron STL files onto nine 350 mm plates and use four of them. Every slicer gets 0.20 mm layers, a 0.4 mm nozzle, four walls, four top and bottom layers, 40% gyroid infill and no supports. Other settings stay at each slicer's defaults.

**Why ratios.** GitHub gives each job a random machine, and some have much faster CPUs than others. Seconds from two jobs can't be compared. So each machine slices the same plate with every slicer, one after another, and we divide each time by PancakeSlicer 0.6.1-dev's time on that machine.

**Time.** Each slicer first slices one small part, untimed. Then we time the whole program from start to exit. The slicer order changes between machines and plates. Each plate runs on three machines for Linux and Windows, and two for macOS. We take the median ratio for each plate, then the geometric mean of the three plates.

**Memory.** We record the most physical memory the slicer used at any moment, as reported by the system: `ru_maxrss` on Linux and macOS, `PeakWorkingSetSize` on Windows. Before each job we check this with a small program that fills 300 MB. It reads about 310 MB on all three systems.

**Checks.** For every file we check the layer count, the print height, that every part is there at its full height, and that nothing is printed outside the parts. We also add up the extruded filament and compare it with what the slicer reports. All 280 slices in this run passed.

## Run it

Fork the repo and start `speed-mem-bench` from the Actions tab. It takes about 10 minutes, or about 17 the first time. The workflow is in [speed-mem-bench.yml](.github/workflows/speed-mem-bench.yml).

The older test, which sliced all 155 files one at a time on a Ryzen 9 9950X, is in [results.csv](results.csv).
