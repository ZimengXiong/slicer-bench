# situations-bench

Wall time over PancakeSlicer 0.6.2-dev on the same VM in the same pass. Median of 5 trials.

| Slicer | Fine detail, 0.12 mm layers | Tree supports | Functional, 4 walls and 40% gyroid | Arachne walls | Classic walls | Geomean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| PancakeSlicer 0.6.2-dev (low-mem) | 1.04 | 1.07 | 1.06 | 1.05 | 1.04 | 1.05 |
| PancakeSlicer 0.6.0 | 1.61 | 1.54 | 1.46 | 1.80 | 1.47 | 1.57 |
| CuraEngine 5.14.1 | 1.04 | 5.47 | 1.37 | 2.13 | none | none |
| OrcaSlicer 2.5.4 | 1.93 | 1.84 | 1.72 | 2.36 | 1.97 | 1.95 |
| PrusaSlicer 2.9.8 | 4.30 | 2.32 | 2.23 | 3.72 | 2.10 | 2.80 |
| Bambu Studio 02.09.02.65 | 3.52 | 3.26 | 2.27 | 3.22 | 1.74 | 2.71 |

Median wall seconds

| Slicer | Fine detail, 0.12 mm layers | Tree supports | Functional, 4 walls and 40% gyroid | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 29.52 | 12.37 | 8.33 | 2.11 | 2.40 |
| PancakeSlicer 0.6.2-dev (low-mem) | 30.30 | 13.33 | 8.98 | 2.17 | 2.41 |
| PancakeSlicer 0.6.0 | 47.64 | 18.47 | 11.68 | 3.51 | 3.25 |
| CuraEngine 5.14.1 | 27.57 | 65.06 | 10.56 | 4.12 | none |
| OrcaSlicer 2.5.4 | 56.37 | 22.55 | 13.94 | 4.76 | 4.36 |
| PrusaSlicer 2.9.8 | 116.10 | 26.53 | 17.30 | 7.25 | 4.49 |
| Bambu Studio 02.09.02.65 | 94.35 | 37.87 | 17.50 | 6.52 | 3.78 |

Median peak memory, MiB

| Slicer | Fine detail, 0.12 mm layers | Tree supports | Functional, 4 walls and 40% gyroid | Arachne walls | Classic walls |
| --- | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 828 | 450 | 363 | 190 | 196 |
| PancakeSlicer 0.6.2-dev (low-mem) | 829 | 451 | 301 | 156 | 162 |
| PancakeSlicer 0.6.0 | 2598 | 1172 | 888 | 288 | 296 |
| CuraEngine 5.14.1 | 909 | 762 | 375 | 212 | none |
| OrcaSlicer 2.5.4 | 4273 | 1749 | 1373 | 520 | 529 |
| PrusaSlicer 2.9.8 | 3162 | 1060 | 1347 | 378 | 354 |
| Bambu Studio 02.09.02.65 | 3005 | 1507 | 1093 | 371 | 344 |

170 of 170 slices are valid and pass the parity check.


- bench-all-1: AMD EPYC 7763 64-Core Processor
- bench-all-2: AMD EPYC 9V45 96-Core Processor
- bench-all-3: AMD EPYC 7763 64-Core Processor
- bench-all-4: Intel(R) Xeon(R) 6975P-C
- bench-all-5: AMD EPYC 9V74 80-Core Processor
