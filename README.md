# Slicer benchmark

Slicing time and peak memory of eleven slicer builds on GitHub's public runners. Every model is public, and every slicer gets the same print settings.

*Note: I am affiliated with PancakeSlicer*

The numbers come from four GitHub Actions runs:

- [`single-part-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887906147): six single parts, 10 trials
- [`speed-mem-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51890844715): all 155 Voron 2.4 parts on nine plates, on Linux, macOS and Windows, 5, 4 and 5 trials
- [`xl-stress-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887904228): a full 350 × 350 mm plate and a 4× 3DBenchy, 5 trials
- [`situations-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887902005): fine layers, tree supports, a functional part and both wall types, 5 trials

`speed-mem-bench` ran twice. In [the first run](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887899763) every slice passed, but the step that builds the summary failed, so we fixed that step and ran it again. The tables use the second run, and the first is in [results/speed-mem-bench-first-run.csv](results/speed-mem-bench-first-run.csv). The second run is kinder to PancakeSlicer 0.6.2-dev on Linux, where the other slicers' averages are 2 to 8% higher than in the first. On macOS and Windows no average moved by more than 3%.

GitHub deletes run files after a while, so the results are also in [results](results). Times are relative to PancakeSlicer 0.6.2-dev on the same machine, and lower is faster. 1 MiB is 1024 × 1024 bytes. An empty cell means that slicer was not run there. [METHODOLOGY.md](METHODOLOGY.md) has the exact versions, checks and method.

PancakeSlicer runs as its command-line engine. OrcaSlicer, Bambu Studio, PrusaSlicer and SuperSlicer only come as a full desktop program, which takes longer to start, so tiny parts favor PancakeSlicer. PancakeSlicer 0.6.1-dev and 0.6.2-dev are development builds, 0.5.15 is an older stable release, and the others are the latest stable releases where there is one.

## Voron 2.4 plates

<img src="charts/plates-speed.png" width="600" alt="Slicing time on Linux, macOS and Windows">

Geometric mean of all nine plates:

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 0.96× | 0.97× | 1.26× |
| PancakeSlicer 0.6.2-dev | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.15× | 1.13× | 1.15× |
| Gladius 0.3.0a | 1.99× |  |  |
| OrcaSlicer 2.5.4 | 2.06× | 2.20× | 2.00× |
| PancakeSlicer 0.5.15 | 2.24× | 2.42× | 2.28× |
| Mica ff33da4 | 2.38× | 2.39× |  |
| Bambu Studio 02.09.02.65 | 2.57× | 2.85× | 2.63× |
| CuraEngine 5.14.1 | 2.57× | 2.74× | 2.94× |
| PrusaSlicer 2.9.8 | 2.61× | 2.87× | 2.71× |
| SuperSlicer 2.5.59.13 | 2.96× | 2.87× | 3.66× |
| MacSlice 6185076 |  | 5.08× |  |

<img src="charts/plates-memory.png" width="600" alt="Peak memory on Linux, macOS and Windows">

Peak memory on plate 7, which has 28 parts and is the heaviest:

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 419 MiB | 530 MiB | 492 MiB |
| PancakeSlicer 0.6.2-dev `--low-memory` | 483 MiB | 543 MiB | 502 MiB |
| PancakeSlicer 0.6.2-dev | 646 MiB | 798 MiB | 741 MiB |
| CuraEngine 5.14.1 | 834 MiB | 866 MiB | 544 MiB |
| SuperSlicer 2.5.59.13 | 925 MiB | 1,176 MiB | 1,084 MiB |
| Mica ff33da4 | 1,133 MiB | 961 MiB |  |
| Gladius 0.3.0a | 1,299 MiB |  |  |
| PrusaSlicer 2.9.8 | 1,791 MiB | 1,935 MiB | 1,554 MiB |
| MacSlice 6185076 |  | 2,101 MiB |  |
| PancakeSlicer 0.5.15 | 2,170 MiB | 2,319 MiB | 2,135 MiB |
| Bambu Studio 02.09.02.65 | 2,228 MiB | 2,410 MiB | 1,995 MiB |
| OrcaSlicer 2.5.4 | 2,962 MiB | 2,829 MiB | 2,868 MiB |

The previous dev build, 0.6.1-dev, is 4% faster than 0.6.2-dev on Linux and 3% faster on macOS, and takes 26% longer on Windows. It uses less memory than 0.6.2-dev on every plate and every system. On plate 7 it even uses less than `--low-memory`.

CuraEngine uses less memory than 0.6.2-dev on all nine Windows plates, seven of nine on macOS and three of nine on Linux. SuperSlicer, Gladius and MacSlice also use less on a few of the smaller plates. CuraEngine gets slow when a file has many parts: plate 8 has 61 and takes 6.3× as long on Linux.

## Single parts

<img src="charts/single-parts-and-xl.png" width="600" alt="Slicing time of single parts and the XL plate">

Two walls and 15% gyroid infill, on Linux:

| Slicer | All | 3DBenchy | Pi 4 case | Prusa MINI Z bottom | Gridfinity 5×3 | NEMA 23 gearbox | Moon crater |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.05× | 1.04× | 1.07× | 1.06× | 1.07× | 1.03× | 1.03× |
| PancakeSlicer 0.6.1-dev | 1.08× | 1.04× | 1.12× | 1.03× | 1.15× | 0.90× | 1.30× |
| CuraEngine 5.14.1 | 1.38× | 0.97× | 1.56× | 1.83× | 2.02× | 1.42× | 0.85× |
| OrcaSlicer 2.5.4 | 1.91× | 1.62× | 1.95× | 1.86× | 2.31× | 1.79× | 2.00× |
| PancakeSlicer 0.5.15 | 2.07× | 1.96× | 1.95× | 2.17× | 2.33× | 1.70× | 2.40× |
| Bambu Studio 02.09.02.65 | 2.92× | 3.38× | 2.32× | 2.63× | 3.14× | 2.29× | 4.15× |
| PrusaSlicer 2.9.8 | 3.57× | 4.59× | 2.61× | 3.70× | 3.52× | 2.28× | 5.81× |

Peak memory:

| Slicer | 3DBenchy | Pi 4 case | Prusa MINI Z bottom | Gridfinity 5×3 | NEMA 23 gearbox | Moon crater |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 89 MiB | 72 MiB | 177 MiB | 135 MiB | 200 MiB | 485 MiB |
| PancakeSlicer 0.6.2-dev `--low-memory` | 92 MiB | 75 MiB | 178 MiB | 160 MiB | 223 MiB | 657 MiB |
| PancakeSlicer 0.6.2-dev | 97 MiB | 84 MiB | 180 MiB | 192 MiB | 223 MiB | 670 MiB |
| CuraEngine 5.14.1 | 80 MiB | 66 MiB | 242 MiB | 214 MiB | 282 MiB | 718 MiB |
| PancakeSlicer 0.5.15 | 136 MiB | 86 MiB | 306 MiB | 352 MiB | 647 MiB | 2,304 MiB |
| Bambu Studio 02.09.02.65 | 179 MiB | 132 MiB | 342 MiB | 368 MiB | 645 MiB | 1,954 MiB |
| PrusaSlicer 2.9.8 | 262 MiB | 117 MiB | 667 MiB | 376 MiB | 1,018 MiB | 1,852 MiB |
| OrcaSlicer 2.5.4 | 221 MiB | 164 MiB | 491 MiB | 523 MiB | 859 MiB | 2,972 MiB |

CuraEngine is faster than PancakeSlicer 0.6.2-dev on the Moon crater (0.85×) and slightly on the 3DBenchy (0.97×), and it uses the least memory on the 3DBenchy and the Pi 4 case. PancakeSlicer 0.6.1-dev is faster than 0.6.2-dev on the gearbox (0.90×) and uses less memory on all six parts. `--low-memory` saves nothing on the gearbox.

## XL plate

53 Voron parts packed into 344 × 344 mm, and a 3DBenchy at 400%, on Linux:

| Slicer | XL plate | time | memory | 4× 3DBenchy | time | memory |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 0.99× | 19.9 s | 590 MiB | 0.80× | 11.8 s | 499 MiB |
| PancakeSlicer 0.6.2-dev | 1.00× | 20.0 s | 937 MiB | 1.00× | 14.0 s | 777 MiB |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.11× | 22.1 s | 696 MiB | 1.17× | 16.9 s | 648 MiB |
| OrcaSlicer 2.5.4 | 2.16× | 41.8 s | 4,317 MiB | 1.40× | 21.5 s | 4,587 MiB |
| PancakeSlicer 0.5.15 | 2.25× | 43.9 s | 3,232 MiB | 1.87× | 28.6 s | 3,591 MiB |
| PrusaSlicer 2.9.8 | 2.52× | 50.4 s | 2,164 MiB | 1.71× | 26.1 s | 2,920 MiB |
| Bambu Studio 02.09.02.65 | 2.65× | 51.7 s | 3,130 MiB | 1.70× | 26.0 s | 3,287 MiB |
| CuraEngine 5.14.1 | 5.18× | 103.7 s | 1,127 MiB | 0.97× | 14.9 s | 738 MiB |

CuraEngine is also slightly faster on the 4× 3DBenchy (0.97×) and uses less memory there. PancakeSlicer 0.6.1-dev takes 0.80× on it, and uses less memory than 0.6.2-dev on both.

## Print situations

<img src="charts/situations.png" width="600" alt="Slicing time for fine layers, tree supports, a functional part and both wall types">

On Linux. CuraEngine has no classic walls.

| Slicer | 0.12 mm layers | Tree supports | 4 walls, 40% | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.03× | 1.07× | 1.05× | 1.07× | 1.05× |
| PancakeSlicer 0.6.1-dev | 1.25× | 1.15× | 0.88× | 1.22× | 1.13× |
| OrcaSlicer 2.5.4 | 1.91× | 1.85× | 1.71× | 2.31× | 1.98× |
| CuraEngine 5.14.1 | 1.02× | 5.67× | 1.40× | 2.16× |  |
| PancakeSlicer 0.5.15 | 2.42× | 2.06× | 1.81× | 2.37× | 2.04× |
| Bambu Studio 02.09.02.65 | 3.42× | 3.33× | 2.35× | 3.43× | 1.83× |
| PrusaSlicer 2.9.8 | 4.14× | 2.33× | 2.26× | 3.81× | 2.17× |

Peak memory:

| Slicer | 0.12 mm layers | Tree supports | 4 walls, 40% | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 576 MiB | 411 MiB | 263 MiB | 140 MiB | 126 MiB |
| PancakeSlicer 0.6.2-dev `--low-memory` | 818 MiB | 451 MiB | 305 MiB | 160 MiB | 162 MiB |
| PancakeSlicer 0.6.2-dev | 826 MiB | 451 MiB | 363 MiB | 191 MiB | 200 MiB |
| CuraEngine 5.14.1 | 925 MiB | 762 MiB | 372 MiB | 214 MiB |  |
| PancakeSlicer 0.5.15 | 3,348 MiB | 1,378 MiB | 1,061 MiB | 351 MiB | 341 MiB |
| PrusaSlicer 2.9.8 | 3,135 MiB | 1,059 MiB | 1,346 MiB | 373 MiB | 355 MiB |
| Bambu Studio 02.09.02.65 | 2,997 MiB | 1,524 MiB | 1,095 MiB | 370 MiB | 344 MiB |
| OrcaSlicer 2.5.4 | 4,269 MiB | 1,748 MiB | 1,371 MiB | 523 MiB | 530 MiB |

No other slicer is faster than PancakeSlicer 0.6.2-dev here, but CuraEngine comes close with 0.12 mm layers (1.02×). PancakeSlicer 0.6.1-dev is faster with 4 walls and 40% infill (0.88×) and uses less memory in all five. `--low-memory` saves next to nothing with 0.12 mm layers or tree supports.

## Do they slice the same print?

Yes, as closely as each slicer allows. All 2,051 slices passed the checks we run on them: size, missing parts, filament, widths, speeds and accelerations. Those checks have gaps:

- The 45 Gladius slices are only checked for size and missing parts. Gladius has no gyroid infill, no Arachne and one line width.
- The width of solid infill is not checked for any slicer.
- Speeds are checked by their median, and for walls and sparse infill also by the share printed at the right speed. Top surface and first layer speeds are not checked.
- PrusaSlicer prints small inner wall loops at 120 mm/s and not 200, because it has one setting for all small loops.
- CuraEngine and Mica get wider limits for the outline, and CuraEngine for filament.
- The outline is compared in one trial per model.

[METHODOLOGY.md](METHODOLOGY.md#checks) has the limits and reasons.

| Plate 1 on Linux | Filament | Print time | Outer wall | Printing moves | Same shape as Orca |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 174.3 g | 6h 30m | 0.42 mm | 1,647,807 | 100.0% |
| PancakeSlicer 0.6.1-dev | 174.3 g | 6h 54m | 0.42 mm | 1,175,756 | 100.0% |
| PancakeSlicer 0.5.15 | 174.3 g | 6h 54m | 0.42 mm | 1,175,756 | 100.0% |
| OrcaSlicer | 174.1 g | 6h 51m | 0.42 mm | 1,173,424 | 100.0% |
| Bambu Studio | 174.1 g | 6h 55m | 0.42 mm | 1,180,059 | 100.0% |
| PrusaSlicer | 174.4 g | 6h 26m | 0.42 mm | 1,033,355 | 100.0% |
| SuperSlicer | 172.4 g | 6h 52m | 0.42 mm | 1,226,493 | 100.0% |
| Mica | 174.3 g | 6h 31m | 0.42 mm | 1,030,397 | 100.0% |
| CuraEngine | 169.3 g | 6h 15m | 0.42 mm | 1,132,926 | 99.8% |
| Gladius | 170.7 g | 5h 34m | 0.45 mm | 754,321 | 97.2% |

Print time comes from one motion planner that reads every file.

PancakeSlicer 0.6.2-dev writes a different toolpath from 0.6.1-dev and the others. It bends the corners of inner walls and infill so the printer slows down less. Outer walls stay the same. On four plates we compared with 0.6.1-dev, inner walls moved by up to about 0.02 mm, and 95% of the gyroid moved by less than 0.03 mm. That is more than the 0.0125 mm tolerance every slicer is set to. It is always on for flat prints, and there is no setting for it.

It makes the print 5 to 9% shorter on the nine plates. It also takes 33 to 57% more moves and makes the files larger: plate 6 is 159 MB, against 104 MB from 0.6.1-dev and 103 MB from OrcaSlicer. The extra moves cost PancakeSlicer slicing time and memory.

The seam is at the back because that is the one position they share, except Gladius. It affects the ranking. In [an earlier run with aligned seams](https://github.com/ZimengXiong/slicer-bench/actions/runs/51738250365), PrusaSlicer, OrcaSlicer and Bambu Studio took much longer compared to the others.

## Run it

Fork the repo, open the Actions tab and start any of the four workflows. Each takes 10 to 30 minutes. To slice one model on your own machine you need Ubuntu 24.04, `sudo` for the packages, and a display or Xvfb:

```bash
sudo apt-get install curl git g++ python3 flatpak zstd xvfb libwebkit2gtk-4.1-0 libgtk-3-0t64 libgtk2.0-0t64 libopengl0 libegl1 libgl1 libglu1-mesa libsoup-3.0-0 libmspack0t64 libgstreamer1.0-0 libgstreamer-plugins-base1.0-0 libwayland-egl1 libwayland-server0 libsecret-1-0 libpython3.12t64 libsm6 libice6 libdbus-1-3
Xvfb :99 -screen 0 1280x1024x24 & export DISPLAY=:99
bash setup.sh --kit
bash setup_extras.sh --build prusa
bash setup_extras.sh dev prev old orca bambu prusa cura
python3 cases.py benchy
python3 extras.py 1 dev,low,prev,old,orca,bambu,prusa,cura benchy
```

To draw the charts again from the files in [results](results), with Inter installed:

```bash
pip install matplotlib numpy pillow
python3 charts/render.py
```

The names of the models and tests are in [cases.json](cases.json). The older test, which sliced all 155 Voron files one at a time on a Ryzen 9 9950X, is in [results.csv](results.csv).
