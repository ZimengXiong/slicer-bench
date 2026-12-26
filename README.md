# Slicer benchmark

Slicing time and peak memory of 11 slicer builds on isolated public GitHub Actions runners. Every model is public and every slicer gets the same print settings.

*Note: I am affiliated with PancakeSlicer.*

- **Runs:** [`speed-mem-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51890844715) (all 155 Voron 2.4 parts on 9 plates, Linux/macOS/Windows, 5/4/5 trials), [`single-part-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887906147) (6 parts, 10 trials), [`xl-stress-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887904228) (53-part XL plate & 4× 3DBenchy, 5 trials), [`situations-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887902005) (5 trials). Raw CSVs are saved in [results](results).
- **Conventions:** times are relative to PancakeSlicer 0.6.2-dev on the same VM (lower is faster); memory is MiB; empty cells were not run. See [METHODOLOGY.md](METHODOLOGY.md) for versions, configs, parity limits, and the first `speed-mem-bench` run ([51887899763](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887899763), whose summary step failed; Linux rival ratios were 2–8% lower there, CSV in `results/speed-mem-bench-first-run.csv`).
- **Scope notes:** PancakeSlicer runs as a standalone CLI engine (`--force-planar`), while OrcaSlicer, Bambu Studio, PrusaSlicer, and SuperSlicer launch full desktop binaries (which affects tiny parts most). PancakeSlicer 0.6.1-dev and 0.6.2-dev are dev builds; 0.5.15 and rivals are stable releases.

## Voron 2.4 plates (9 plates, 155 parts)

<img src="charts/plates-speed.png" width="600" alt="Voron 2.4 slicing time on Linux, macOS and Windows">

<img src="charts/plates-memory.png" width="600" alt="Voron 2.4 plate 7 peak memory on Linux, macOS and Windows">

| Slicer | Linux time | macOS time | Windows time | Plate 7 MiB (L / M / W) |
| --- | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 0.96× | 0.97× | 1.26× | 419 / 530 / 492 |
| **PancakeSlicer 0.6.2-dev** | **1.00×** | **1.00×** | **1.00×** | 646 / 798 / 741 |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.15× | 1.13× | 1.15× | 483 / 543 / 502 |
| Gladius 0.3.0a | 1.99× | | | 1,299 / — / — |
| OrcaSlicer 2.5.4 | 2.06× | 2.20× | 2.00× | 2,962 / 2,829 / 2,868 |
| PancakeSlicer 0.5.15 | 2.24× | 2.42× | 2.28× | 2,170 / 2,319 / 2,135 |
| Mica ff33da4 | 2.38× | 2.39× | | 1,133 / 961 / — |
| Bambu Studio 02.09.02.65 | 2.57× | 2.85× | 2.63× | 2,228 / 2,410 / 1,995 |
| CuraEngine 5.14.1 | 2.57× | 2.74× | 2.94× | 834 / 866 / 544 |
| PrusaSlicer 2.9.8 | 2.61× | 2.87× | 2.71× | 1,791 / 1,935 / 1,554 |
| SuperSlicer 2.5.59.13 | 2.96× | 2.87× | 3.66× | 925 / 1,176 / 1,084 |
| MacSlice 6185076 | | 5.08× | | — / 2,101 / — |

`0.6.1-dev` is slightly faster than `0.6.2-dev` on Linux/macOS and uses less memory on every plate and OS (even less than `--low-memory` on plate 7). CuraEngine uses less memory than `0.6.2-dev` on all Windows plates and 7/9 macOS plates.

## Single parts & XL plate (Linux)

<img src="charts/single-parts-and-xl.png" width="600" alt="Single parts and XL plate slicing time">

| Slicer | 6-part geo | 3DBenchy | Moon crater | 53-part XL plate | 4× 3DBenchy | XL / 4× Benchy MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **PancakeSlicer 0.6.2-dev** | **1.00×** | 1.00× | 1.00× | 1.00× (20.0 s) | 1.00× (14.0 s) | 937 / 777 |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.05× | 1.04× | 1.03× | 1.11× (22.1 s) | 1.17× (16.9 s) | 696 / 648 |
| PancakeSlicer 0.6.1-dev | 1.08× | 1.04× | 1.30× | 0.99× (19.9 s) | 0.80× (11.8 s) | 590 / 499 |
| CuraEngine 5.14.1 | 1.38× | **0.97×** | **0.85×** | 5.18× (103.7 s) | **0.97×** (14.9 s) | 1,127 / 738 |
| OrcaSlicer 2.5.4 | 1.91× | 1.62× | 2.00× | 2.16× (41.8 s) | 1.40× (21.5 s) | 4,317 / 4,587 |
| PancakeSlicer 0.5.15 | 2.07× | 1.96× | 2.40× | 2.25× (43.9 s) | 1.87× (28.6 s) | 3,232 / 3,591 |
| Bambu Studio 02.09.02.65 | 2.92× | 3.38× | 4.15× | 2.65× (51.7 s) | 1.70× (26.0 s) | 3,130 / 3,287 |
| PrusaSlicer 2.9.8 | 3.57× | 4.59× | 5.81× | 2.52× (50.4 s) | 1.71× (26.1 s) | 2,164 / 2,920 |

Full per-part speed and memory tables are in [results/single-part-bench.md](results/single-part-bench.md) and [results/xl-stress-bench.md](results/xl-stress-bench.md).

## Print situations (Linux)

<img src="charts/situations.png" width="600" alt="Everyday print settings slicing time">

| Slicer | 0.12 mm layers | Tree supports | 4 walls, 40% | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| **PancakeSlicer 0.6.2-dev** | **1.00×** (826 MiB) | **1.00×** (451 MiB) | 1.00× (363 MiB) | **1.00×** (191 MiB) | **1.00×** (200 MiB) |
| PancakeSlicer 0.6.2-dev `--low-memory` | 1.03× (818 MiB) | 1.07× (451 MiB) | 1.05× (305 MiB) | 1.07× (160 MiB) | 1.05× (162 MiB) |
| PancakeSlicer 0.6.1-dev | 1.25× (576 MiB) | 1.15× (411 MiB) | **0.88×** (263 MiB) | 1.22× (140 MiB) | 1.13× (126 MiB) |
| OrcaSlicer 2.5.4 | 1.91× (4,269 MiB) | 1.85× (1,748 MiB) | 1.71× (1,371 MiB) | 2.31× (523 MiB) | 1.98× (530 MiB) |
| CuraEngine 5.14.1 | 1.02× (925 MiB) | 5.67× (762 MiB) | 1.40× (372 MiB) | 2.16× (214 MiB) | |
| PancakeSlicer 0.5.15 | 2.42× (3,348 MiB) | 2.06× (1,378 MiB) | 1.81× (1,061 MiB) | 2.37× (351 MiB) | 2.04× (341 MiB) |
| Bambu Studio 02.09.02.65 | 3.42× (2,997 MiB) | 3.33× (1,524 MiB) | 2.35× (1,095 MiB) | 3.43× (370 MiB) | 1.83× (344 MiB) |
| PrusaSlicer 2.9.8 | 4.14× (3,135 MiB) | 2.33× (1,059 MiB) | 2.26× (1,346 MiB) | 3.81× (373 MiB) | 2.17× (355 MiB) |

## Parity & caveats

All 2,051 slices passed size, missing-part, filament, width, speed, and acceleration checks, with these exceptions (details in [METHODOLOGY.md](METHODOLOGY.md#checks)): Gladius (45 slices) skips width/speed checks (no gyroid or Arachne); solid infill width is exempt; speeds use medians + wall/infill share (PrusaSlicer slows small inner loops to 120 mm/s because it shares one setting with small outer loops); CuraEngine/Mica get wider outline tolerances (Cura also for filament); outlines are checked on one trial per model.

PancakeSlicer `0.6.2-dev` rounds inner-wall (~0.02 mm) and gyroid (<0.03 mm) corners (always on for flat prints, above the 0.0125 mm tolerance; outer walls match Orca 100.0%). This cuts print time 5–9% on the Voron plates (6h 30m vs Orca 6h 51m on plate 1), adds 33–57% more moves (plate 6 G-code 159 vs 103 MB), and costs PancakeSlicer slicing time and RAM. Seams are set to `back` (the one shared option; [aligned-seam run](https://github.com/ZimengXiong/slicer-bench/actions/runs/51738250365) widened Pancake's lead).

## Reproduce

Fork this repo and dispatch any workflow under **Actions**, or regenerate the charts from [results](results):

```bash
pip install matplotlib numpy pillow
python3 charts/render.py
```

Local Ubuntu 24.04 run instructions are in [METHODOLOGY.md](METHODOLOGY.md).
