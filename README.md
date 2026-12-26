# slicerBench
<img width="1900" height="519" alt="image" src="https://github.com/user-attachments/assets/437a6e8d-dd4e-4529-9230-27742e8db724" />

while building pancakeslicer, i needed a way to compare pancake against itself to measure any improvements and optimizations we made, so came slicerbench. of course, we can use it to compare different slicers as well.

all benchmarks are designed to run quickly on github actions runners across linux, macos, and windows. all models are public and settings are matched as best as possible.

times are measured relative to pancakeslicer 0.6.2-dev on the same vm, lower is faster.

| suite | run | scope |
| --- | --- | --- |
| speed-mem-bench | [51890844715](https://github.com/ZimengXiong/slicer-bench/actions/runs/51890844715) | 155 voron 2.4 parts on 9 plates, linux / macos / windows |
| single-part-bench | [51887906147](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887906147) | 6 single parts, linux |
| xl-stress-bench | [51887904228](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887904228) | 53-part xl plate and 4x 3dbenchy, linux |
| situations-bench | [51887902005](https://github.com/ZimengXiong/slicer-bench/actions/runs/51887902005) | 5 print settings, linux |

please note: 
- pancakeslicer runs as a standalone cli, while orca/bambu/prusa/superslicer all launch full desktop binaries in cli mode
- this results in <0.4s of startup overhead
  - (on linux, slicing the smallest part takes 0.39 s in orca, 0.51 s in bambu, and 0.57 s in prusa vs 0.21 s in pancakeslicer 0.6.2-dev, so we can reasonably assume startup overhead is no greater than 0.4s).
- pancakeslicer 0.6.1-dev and 0.6.2-dev are dev builds; 0.5.15 and the others are releases.
- i develop pancakeslicer, but i pinky promise this bench is not biased towards any slicer in particular
- github actions runners can assign different CPUs, so to get comparable results, we run all slicers on the same VM and compare relative speedup/slowdown compared to pancakeslicer 0.6.2-dev. this is why we prefer to give comparisons as relative multipliers instead of seconds (unless the entire benchmark happens on one runner). please DO NOT compare results between runners or architectures as physical CPUs may differ.
- if you want to run this benchmark yourself, i recommend you do so locally on dedicated and consistent CCDXs (e.g. for my 9950X, i locked down CCD1 exclusively for benchmarking for the most consistent results). the only reason i am doing this on github actions is for transparency of my results (and maybe to integrate it into CI in the future?)
- if you want to read the detailed methodology, it is at [METHODOLOGY.md](METHODOLOGY.md). sorry i am too tired to write it specifically enough, so I had Gemini 4 Neon write it, its a bit sloppy but i would rather it be sloppy and detailed than not sloppy but not informative
- all results from pancakeslicer are proven by pancakeprover (soon to be released) to be both faithful representations of the source mesh, as well as similar enough to orcaslicer. i.e. the two proof modes are:
  - prove gcode against mesh (easy to explain)
  - prove against another slicer, i.e. if we trust that X slicer's gcode to be correct, then we can prove that Y slicer's gcode is correct.
- all speedups and improvements are results of algorithimic optimizations, we are not taking shortcuts on quality (e.g. decimating meshes before slicing)

## voron 2.4 plates

we slice all 155 parts for a voron 2.4 spread across 9 plates (a common, real world scenario)

<img src="charts/plates-speed.png?v=2" width="600" alt="voron 2.4 slicing time">

<img src="charts/plates-memory.png?v=2" width="600" alt="voron 2.4 plate 7 peak memory">

| slicer | lang | linux | macos | windows | plate 7 mib, l / m / w |
| --- | --- | ---: | ---: | ---: | ---: |
| pancakeslicer 0.6.1-dev | c++ | 0.96x | 0.97x | 1.26x | 419 / 530 / 492 |
| pancakeslicer 0.6.2-dev | c++ | 1.00x | 1.00x | 1.00x | 646 / 798 / 741 |
| pancakeslicer 0.6.2-dev `--low-memory` | c++ | 1.15x | 1.13x | 1.15x | 483 / 543 / 502 |
| gladius 0.3.0a | rust | 1.99x | | | 1,299 / - / - |
| orcaslicer 2.5.4 | c++ | 2.06x | 2.20x | 2.00x | 2,962 / 2,829 / 2,868 |
| pancakeslicer 0.5.15 | c++ | 2.24x | 2.42x | 2.28x | 2,170 / 2,319 / 2,135 |
| mica ff33da4 | rust | 2.38x | 2.39x | | 1,133 / 961 / - |
| bambu studio 02.09.02.65 | c++ | 2.57x | 2.85x | 2.63x | 2,228 / 2,410 / 1,995 |
| curaengine 5.14.1 | c++ | 2.57x | 2.74x | 2.94x | 834 / 866 / 544 |
| prusaslicer 2.9.8 | c++ | 2.61x | 2.87x | 2.71x | 1,791 / 1,935 / 1,554 |
| superslicer 2.5.59.13 | c++ | 2.96x | 2.87x | 3.66x | 925 / 1,176 / 1,084 |
| macslice 6185076 | swift | | 5.08x | | - / 2,101 / - |

0.6.1-dev is faster than 0.6.2-dev on linux and macos and uses less memory on every plate and os. curaengine uses less memory than 0.6.2-dev on all windows plates and 7 of 9 macos plates.

## single parts and xl prints

we slice common models and a stress test (maxed out Prusa XL plate)

<img src="charts/single-parts-and-xl.png?v=2" width="600" alt="single parts and xl plate slicing time">

| slicer | 6-part geo | 3dbenchy | moon crater | 53-part xl | 4x 3dbenchy | xl / 4x benchy mib |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| pancakeslicer 0.6.2-dev | 1.00x | 1.00x | 1.00x | 1.00x, 20.0 s | 1.00x, 14.0 s | 937 / 777 |
| pancakeslicer 0.6.2-dev `--low-memory` | 1.05x | 1.04x | 1.03x | 1.11x, 22.1 s | 1.17x, 16.9 s | 696 / 648 |
| pancakeslicer 0.6.1-dev | 1.08x | 1.04x | 1.30x | 0.99x, 19.9 s | 0.80x, 11.8 s | 590 / 499 |
| curaengine 5.14.1 | 1.38x | 0.97x | 0.85x | 5.18x, 103.7 s | 0.97x, 14.9 s | 1,127 / 738 |
| orcaslicer 2.5.4 | 1.91x | 1.62x | 2.00x | 2.16x, 41.8 s | 1.40x, 21.5 s | 4,317 / 4,587 |
| pancakeslicer 0.5.15 | 2.07x | 1.96x | 2.40x | 2.25x, 43.9 s | 1.87x, 28.6 s | 3,232 / 3,591 |
| bambu studio 02.09.02.65 | 2.92x | 3.38x | 4.15x | 2.65x, 51.7 s | 1.70x, 26.0 s | 3,130 / 3,287 |
| prusaslicer 2.9.8 | 3.57x | 4.59x | 5.81x | 2.52x, 50.4 s | 1.71x, 26.1 s | 2,164 / 2,920 |

## everyday print settings

peak memory in mib after each ratio.

<img src="charts/situations.png?v=2" width="600" alt="everyday print settings slicing time">

| slicer | 0.12 mm layers | tree supports | 4 walls, 40% | arachne walls | classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| pancakeslicer 0.6.2-dev | 1.00x, 826 | 1.00x, 451 | 1.00x, 363 | 1.00x, 191 | 1.00x, 200 |
| pancakeslicer 0.6.2-dev `--low-memory` | 1.03x, 818 | 1.07x, 451 | 1.05x, 305 | 1.07x, 160 | 1.05x, 162 |
| pancakeslicer 0.6.1-dev | 1.25x, 576 | 1.15x, 411 | 0.88x, 263 | 1.22x, 140 | 1.13x, 126 |
| orcaslicer 2.5.4 | 1.91x, 4,269 | 1.85x, 1,748 | 1.71x, 1,371 | 2.31x, 523 | 1.98x, 530 |
| curaengine 5.14.1 | 1.02x, 925 | 5.67x, 762 | 1.40x, 372 | 2.16x, 214 | |
| pancakeslicer 0.5.15 | 2.42x, 3,348 | 2.06x, 1,378 | 1.81x, 1,061 | 2.37x, 351 | 2.04x, 341 |
| bambu studio 02.09.02.65 | 3.42x, 2,997 | 3.33x, 1,524 | 2.35x, 1,095 | 3.43x, 370 | 1.83x, 344 |
| prusaslicer 2.9.8 | 4.14x, 3,135 | 2.33x, 1,059 | 2.26x, 1,346 | 3.81x, 373 | 2.17x, 355 |
