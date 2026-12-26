# Slicer benchmark

Slicing time and peak memory for 11 slicer builds on public GitHub Actions runners (Linux, macOS, Windows), using public models and matched print settings.

*Disclosure: I work on PancakeSlicer.*

- **Runs:** [`speed-mem-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51890844715) (155 Voron 2.4 parts across 9 plates, 3 OSes), [`single-part-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887906147) (6 single parts), [`xl-stress-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887904228) (53-part XL plate and 4× 3DBenchy), and [`situations-bench`](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887902005) (5 print settings).
- **Conventions:** times are relative to PancakeSlicer `0.6.2-dev` on the same VM (lower is faster); memory is peak RSS in MiB; blank cells were not run.
- **Details:** full slicer versions, configs, parity checks, and the earlier `speed-mem-bench` run ([51887899763](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887899763), where Linux rival ratios were 2–8% lower) are in [METHODOLOGY.md](METHODOLOGY.md) and [results/](results).
- **Important context:** PancakeSlicer runs as a standalone CLI binary (`--force-planar`), while OrcaSlicer, Bambu Studio, PrusaSlicer, and SuperSlicer launch full desktop binaries (noticeable on tiny parts). `0.6.1-dev` and `0.6.2-dev` are dev builds; `0.5.15` and the other slicers are releases.

## Voron 2.4 plates (9 plates, 155 parts)

<img src="charts/plates-speed.png" width="600" alt="Voron 2.4 slicing time">

<img src="charts/plates-memory.png" width="600" alt="Voron 2.4 plate 7 peak memory">

| Slicer | Lang | Linux | macOS | Windows | Plate 7 MiB (L / M / W) |
| --- | --- | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | C++ | 0.96× | 0.97× | 1.26× | 419 / 530 / 492 |
| **PancakeSlicer 0.6.2-dev** | C++ | **1.00×** | **1.00×** | **1.00×** | 646 / 798 / 741 |
| PancakeSlicer 0.6.2-dev `--low-memory` | C++ | 1.15× | 1.13× | 1.15× | 483 / 543 / 502 |
| Gladius 0.3.0a | Rust | 1.99× | | | 1,299 / — / — |
| OrcaSlicer 2.5.4 | C++ | 2.06× | 2.20× | 2.00× | 2,962 / 2,829 / 2,868 |
| PancakeSlicer 0.5.15 | C++ | 2.24× | 2.42× | 2.28× | 2,170 / 2,319 / 2,135 |
| Mica ff33da4 | Rust | 2.38× | 2.39× | | 1,133 / 961 / — |
| Bambu Studio 02.09.02.65 | C++ | 2.57× | 2.85× | 2.63× | 2,228 / 2,410 / 1,995 |
| CuraEngine 5.14.1 | C++ | 2.57× | 2.74× | 2.94× | 834 / 866 / 544 |
| PrusaSlicer 2.9.8 | C++ | 2.61× | 2.87× | 2.71× | 1,791 / 1,935 / 1,554 |
| SuperSlicer 2.5.59.13 | C++ | 2.96× | 2.87× | 3.66× | 925 / 1,176 / 1,084 |
| MacSlice 6185076 | Swift | | 5.08× | | — / 2,101 / — |

`0.6.1-dev` is slightly faster than `0.6.2-dev` on Linux and macOS and uses less RAM on every plate and OS. CuraEngine uses less RAM than `0.6.2-dev` on all Windows plates and 7 of 9 macOS plates.

## Single parts and XL prints (Linux)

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

Per-part breakdowns: [results/single-part-bench.md](results/single-part-bench.md) and [results/xl-stress-bench.md](results/xl-stress-bench.md).

## Everyday print settings (Linux)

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

## Parity and caveats

All 2,051 slices passed size, missing-part, filament, width, speed, and acceleration checks, with a few known exceptions (full list in [METHODOLOGY.md](METHODOLOGY.md#checks)): Gladius skips width/speed checks (no gyroid or Arachne); solid infill width is exempt; PrusaSlicer slows small inner loops to 120 mm/s because it shares that setting with small outer loops; CuraEngine and Mica use wider outline tolerances (Cura also for filament); outlines are checked on one trial per model.

PancakeSlicer `0.6.2-dev` rounds inner-wall (~0.02 mm) and gyroid (<0.03 mm) corners on flat prints (outer walls match Orca 100.0%). That cuts estimated print time 5–9% on the Voron plates (6h 30m vs Orca 6h 51m on plate 1), adds 33–57% more moves (plate 6 G-code 159 MB vs 103 MB), and costs PancakeSlicer some slicing time and RAM. Seams are set to `back` (the one setting every slicer shares; an [aligned-seam run](https://github.com/ZimengXiong/slicer-bench/actions/runs/51738250365) widened Pancake's lead).

## Repo layout

- `bench/` — benchmark runners, parity/shape checkers, slicer setup scripts, and model manifests
- `configs/` — matched print, filament, and machine configs for each slicer
- `results/` — raw CI CSVs and per-suite markdown tables
- `charts/` — chart renderer (`render.py`), logos, and published PNGs

## Reproduce

Fork this repo and run any workflow under **Actions**, or re-render the charts from [results/](results):

```bash
pip install matplotlib numpy pillow
python3 charts/render.py
```
