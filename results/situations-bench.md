# situations-bench

Wall time over PancakeSlicer 0.6.2-dev on the same VM in the same pass. Median of 5 trials.

| Slicer | Fine detail, 0.12 mm layers | Tree supports | Functional, 4 walls and 40% gyroid | Arachne walls | Classic walls | Geomean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| PancakeSlicer 0.6.2-dev (low-mem) | 1.03 | 1.07 | 1.05 | 1.07 | 1.05 | 1.05 |
| PancakeSlicer 0.6.1-dev | 1.25 | 1.15 | 0.88 | 1.22 | 1.13 | 1.12 |
| CuraEngine 5.14.1 | 1.02 | 5.67 | 1.40 | 2.16 | none | none |
| OrcaSlicer 2.5.4 | 1.91 | 1.85 | 1.71 | 2.31 | 1.98 | 1.94 |
| PancakeSlicer 0.5.15 | 2.42 | 2.06 | 1.81 | 2.37 | 2.04 | 2.13 |
| PrusaSlicer 2.9.8 | 4.14 | 2.33 | 2.26 | 3.81 | 2.17 | 2.82 |
| Bambu Studio 02.09.02.65 | 3.42 | 3.33 | 2.35 | 3.43 | 1.83 | 2.79 |

Median wall seconds

| Slicer | Fine detail, 0.12 mm layers | Tree supports | Functional, 4 walls and 40% gyroid | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 29.69 | 12.45 | 8.37 | 2.12 | 2.28 |
| PancakeSlicer 0.6.2-dev (low-mem) | 31.12 | 13.27 | 8.84 | 2.19 | 2.41 |
| PancakeSlicer 0.6.1-dev | 38.44 | 14.06 | 6.97 | 2.40 | 2.46 |
| CuraEngine 5.14.1 | 27.55 | 64.66 | 10.41 | 4.16 | none |
| OrcaSlicer 2.5.4 | 57.00 | 22.38 | 13.90 | 4.73 | 4.38 |
| PancakeSlicer 0.5.15 | 73.51 | 24.84 | 14.30 | 4.71 | 4.39 |
| PrusaSlicer 2.9.8 | 116.49 | 26.55 | 17.19 | 7.29 | 4.57 |
| Bambu Studio 02.09.02.65 | 94.60 | 37.59 | 17.51 | 6.48 | 3.85 |

Median peak memory, MiB

| Slicer | Fine detail, 0.12 mm layers | Tree supports | Functional, 4 walls and 40% gyroid | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 826 | 451 | 363 | 191 | 200 |
| PancakeSlicer 0.6.2-dev (low-mem) | 818 | 451 | 305 | 160 | 162 |
| PancakeSlicer 0.6.1-dev | 576 | 411 | 263 | 140 | 126 |
| CuraEngine 5.14.1 | 925 | 762 | 372 | 214 | none |
| OrcaSlicer 2.5.4 | 4269 | 1748 | 1371 | 523 | 530 |
| PancakeSlicer 0.5.15 | 3348 | 1378 | 1061 | 351 | 341 |
| PrusaSlicer 2.9.8 | 3135 | 1059 | 1346 | 373 | 355 |
| Bambu Studio 02.09.02.65 | 2997 | 1524 | 1095 | 370 | 344 |

195 of 195 slices are valid and pass the parity check.


- bench-all-1: Intel(R) Xeon(R) 6975P-C
- bench-all-2: Intel(R) Xeon(R) 6975P-C
- bench-all-3: INTEL(R) XEON(R) PLATINUM 8573C
- bench-all-4: AMD EPYC 9V74 80-Core Processor
- bench-all-5: INTEL(R) XEON(R) PLATINUM 8573C
