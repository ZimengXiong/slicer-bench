# Slicer benchmark

Slicing time and peak memory of eleven slicer builds on GitHub's public runners. Every model is public, and every slicer gets the same print settings.

*Note: I am affiliated with PancakeSlicer*

The numbers come from four GitHub Actions runs on the same commit:

- [`single-part-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51872767295): six single parts, 10 trials
- [`speed-mem-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51872767290): Voron 2.4 plates on Linux, macOS and Windows, 5, 4 and 5 trials
- [`xl-stress-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51872767354): a full 350 × 350 mm plate and a 4× 3DBenchy, 5 trials
- [`situations-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51872767584): fine layers, tree supports, a functional part and both wall types, 5 trials

One of the ten `single-part-bench` machines ran out of time because its model download stalled, so that job was started again in the same run.

GitHub deletes run files after a while, so the results are also in [results](results). Times are relative to PancakeSlicer 0.6.2-dev on the same machine, and lower is faster. 1 MB is 1024 × 1024 bytes. An empty cell means that slicer was not run there. [METHODOLOGY.md](METHODOLOGY.md) has the exact versions, checks and method.

## Voron 2.4 plates

<img src="charts/plates-speed.png" width="600" alt="Slicing time on Linux, macOS and Windows">

Geometric mean of plates 1 to 6:

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 0.91× | 1.00× | 1.22× |
| PancakeSlicer 0.6.2-dev | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.13× | 1.27× | 1.14× |
| PancakeSlicer 0.6.0 | 1.68× | 2.05× | 1.77× |
| Gladius 0.3.0a | 1.77× |  |  |
| OrcaSlicer 2.5.4 | 1.95× | 2.31× | 1.97× |
| CuraEngine 5.14.1 | 2.15× | 2.36× | 2.60× |
| Mica ff33da4 | 2.27× | 2.45× |  |
| Bambu Studio 02.09.02.65 | 2.40× | 2.84× | 2.59× |
| PrusaSlicer 2.9.8 | 2.47× | 3.09× | 2.65× |
| SuperSlicer 2.5.59.13 | 3.05× | 2.98× | 3.95× |
| MacSlice 6185076 |  | 6.20× |  |

<img src="charts/plates-memory.png" width="600" alt="Peak memory on Linux, macOS and Windows">

Peak memory on plate 7, which has 28 parts:

| Slicer | Linux | macOS | Windows |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 421 MB | 526 MB | 492 MB |
| PancakeSlicer 0.6.2-dev `--low-memory` | 484 MB | 546 MB | 501 MB |
| PancakeSlicer 0.6.2-dev | 641 MB | 811 MB | 739 MB |
| CuraEngine 5.14.1 | 834 MB | 870 MB | 544 MB |
| SuperSlicer 2.5.59.13 | 927 MB | 1,181 MB | 1,085 MB |
| Gladius 0.3.0a | 1,299 MB |  |  |
| PancakeSlicer 0.6.0 | 1,756 MB | 1,815 MB | 1,698 MB |
| PrusaSlicer 2.9.8 | 1,794 MB | 1,946 MB | 1,556 MB |
| MacSlice 6185076 |  | 2,074 MB |  |
| Bambu Studio 02.09.02.65 | 2,227 MB | 2,437 MB | 2,000 MB |
| OrcaSlicer 2.5.4 | 2,993 MB | 3,100 MB | 2,871 MB |

The previous dev build, 0.6.1-dev, is still 9% faster than 0.6.2-dev on Linux, and it uses less memory on all three systems.

## Single parts

<img src="charts/single-parts-and-xl.png" width="600" alt="Slicing time of single parts and the XL plate">

Two walls and 15% gyroid infill, on Linux:

| Slicer | All | 3DBenchy | Pi 4 case | Prusa MINI Z bottom | Gridfinity 5×3 | NEMA 23 gearbox | Moon crater |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.05× | 1.03× | 1.06× | 1.06× | 1.06× | 1.03× | 1.03× |
| CuraEngine 5.14.1 | 1.44× | 1.01× | 1.66× | 1.89× | 2.21× | 1.49× | 0.84× |
| PancakeSlicer 0.6.0 | 1.68× | 1.76× | 1.64× | 1.87× | 1.83× | 1.37× | 1.65× |
| OrcaSlicer 2.5.4 | 1.93× | 1.61× | 1.93× | 1.87× | 2.42× | 1.87× | 1.98× |
| Bambu Studio 02.09.02.65 | 3.08× | 3.54× | 2.47× | 2.75× | 3.56× | 2.49× | 3.98× |
| PrusaSlicer 2.9.8 | 3.75× | 4.95× | 2.72× | 3.81× | 3.90× | 2.46× | 5.68× |

Peak memory:

| Slicer | 3DBenchy | Pi 4 case | Prusa MINI Z bottom | Gridfinity 5×3 | NEMA 23 gearbox | Moon crater |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev `--low-memory` | 92 MB | 74 MB | 179 MB | 157 MB | 225 MB | 652 MB |
| PancakeSlicer 0.6.2-dev | 97 MB | 84 MB | 180 MB | 189 MB | 221 MB | 673 MB |
| CuraEngine 5.14.1 | 80 MB | 66 MB | 244 MB | 212 MB | 282 MB | 721 MB |
| PancakeSlicer 0.6.0 | 133 MB | 84 MB | 284 MB | 294 MB | 544 MB | 1,801 MB |
| Bambu Studio 02.09.02.65 | 178 MB | 132 MB | 345 MB | 367 MB | 649 MB | 1,946 MB |
| PrusaSlicer 2.9.8 | 261 MB | 117 MB | 675 MB | 374 MB | 1,018 MB | 1,849 MB |
| OrcaSlicer 2.5.4 | 224 MB | 163 MB | 493 MB | 521 MB | 852 MB | 2,977 MB |

Only CuraEngine beats PancakeSlicer 0.6.2-dev anywhere in these tests: on the Moon crater at 0.84× and on the 4× 3DBenchy at 0.95×.

## XL plate

53 Voron parts packed into 344 × 344 mm, and a 3DBenchy at 400%, on Linux:

| Slicer | XL plate | time | memory | 4× 3DBenchy | time | memory |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00× | 14.2 s | 940 MB | 1.00× | 12.2 s | 779 MB |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.13× | 17.5 s | 695 MB | 1.17× | 13.7 s | 642 MB |
| PancakeSlicer 0.6.0 | 1.81× | 26.7 s | 2,582 MB | 1.44× | 16.5 s | 2,750 MB |
| OrcaSlicer 2.5.4 | 2.16× | 31.1 s | 4,302 MB | 1.39× | 16.0 s | 4,591 MB |
| PrusaSlicer 2.9.8 | 2.59× | 37.6 s | 2,136 MB | 1.65× | 19.0 s | 2,948 MB |
| Bambu Studio 02.09.02.65 | 2.68× | 40.0 s | 3,210 MB | 1.74× | 20.0 s | 3,286 MB |
| CuraEngine 5.14.1 | 5.24× | 79.4 s | 1,125 MB | 0.95× | 10.9 s | 737 MB |

## Print situations

<img src="charts/situations.png" width="600" alt="Slicing time for fine layers, tree supports, a functional part and both wall types">

On Linux. CuraEngine has no classic walls.

| Slicer | 0.12 mm layers | Tree supports | 4 walls, 40% | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.04× | 1.07× | 1.06× | 1.05× | 1.04× |
| PancakeSlicer 0.6.0 | 1.61× | 1.54× | 1.46× | 1.80× | 1.47× |
| OrcaSlicer 2.5.4 | 1.93× | 1.84× | 1.72× | 2.36× | 1.97× |
| CuraEngine 5.14.1 | 1.04× | 5.47× | 1.37× | 2.13× |  |
| Bambu Studio 02.09.02.65 | 3.52× | 3.26× | 2.27× | 3.22× | 1.74× |
| PrusaSlicer 2.9.8 | 4.30× | 2.32× | 2.23× | 3.72× | 2.10× |

Peak memory:

| Slicer | 0.12 mm layers | Tree supports | 4 walls, 40% | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev `--low-memory` | 829 MB | 451 MB | 301 MB | 156 MB | 162 MB |
| PancakeSlicer 0.6.2-dev | 828 MB | 450 MB | 363 MB | 190 MB | 196 MB |
| CuraEngine 5.14.1 | 909 MB | 762 MB | 375 MB | 212 MB |  |
| PancakeSlicer 0.6.0 | 2,598 MB | 1,172 MB | 888 MB | 288 MB | 296 MB |
| PrusaSlicer 2.9.8 | 3,162 MB | 1,060 MB | 1,347 MB | 378 MB | 354 MB |
| Bambu Studio 02.09.02.65 | 3,005 MB | 1,507 MB | 1,093 MB | 371 MB | 344 MB |
| OrcaSlicer 2.5.4 | 4,273 MB | 1,749 MB | 1,373 MB | 520 MB | 529 MB |

## Do they slice the same print?

Yes, as closely as each slicer allows. All 1,659 slices passed the checks for size, missing parts, filament, line widths, speeds and accelerations.

| Plate 1 on Linux | Filament | Print time | Outer wall | Printing moves | Same shape as Orca |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 174.3 g | 6h 30m | 0.42 mm | 1,647,807 | 100.0% |
| PancakeSlicer 0.6.0 | 174.3 g | 6h 54m | 0.42 mm | 1,175,756 | 100.0% |
| OrcaSlicer | 174.1 g | 6h 51m | 0.42 mm | 1,173,424 | 100.0% |
| Bambu Studio | 174.1 g | 6h 55m | 0.42 mm | 1,180,059 | 100.0% |
| PrusaSlicer | 174.4 g | 6h 26m | 0.42 mm | 1,033,355 | 100.0% |
| SuperSlicer | 172.4 g | 6h 52m | 0.42 mm | 1,226,503 | 100.0% |
| Mica | 174.3 g | 6h 31m | 0.42 mm | 1,030,397 | 100.0% |
| CuraEngine | 169.3 g | 6h 15m | 0.42 mm | 1,132,920 | 99.8% |
| Gladius | 170.7 g | 5h 34m | 0.45 mm | 754,321 | 97.2% |

Print time comes from one motion planner that reads every file. PancakeSlicer 0.6.2-dev writes more moves because it eases into corners, and we found no setting that turns this off. CuraEngine and Gladius miss a few features, which [configs/README.md](configs/README.md) lists along with every setting.

The seam is at the back because that is the one position they share, except Gladius. It affects the ranking. In [an earlier run with aligned seams](https://github.com/ZimengXiong/slicer-bench/actions/runs/51738250365), PrusaSlicer, OrcaSlicer and Bambu Studio took much longer compared to the others.

## Run it

Fork the repo, open the Actions tab and start any of the four workflows. Each takes 10 to 30 minutes. To slice one model on your own Linux machine:

```bash
bash setup.sh --kit
bash setup_extras.sh --build prusa
bash setup_extras.sh dev new orca bambu prusa cura
python3 cases.py benchy
python3 extras.py 1 dev,new,orca,bambu,prusa,cura benchy
```

The names of the models and tests are in [cases.json](cases.json). The older test, which sliced all 155 Voron files one at a time on a Ryzen 9 9950X, is in [results.csv](results.csv).
