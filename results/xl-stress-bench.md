# xl-stress-bench

Wall time over PancakeSlicer 0.6.2-dev on the same VM in the same pass. Median of 5 trials.

| Slicer | XL plate | XL 3DBenchy | Geomean |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00 | 1.00 | 1.00 |
| PancakeSlicer 0.6.2-dev (low-mem) | 1.13 | 1.17 | 1.15 |
| PancakeSlicer 0.6.0 | 1.81 | 1.44 | 1.62 |
| OrcaSlicer 2.5.4 | 2.16 | 1.39 | 1.73 |
| PrusaSlicer 2.9.8 | 2.59 | 1.65 | 2.07 |
| Bambu Studio 02.09.02.65 | 2.68 | 1.74 | 2.16 |
| CuraEngine 5.14.1 | 5.24 | 0.95 | 2.23 |

Median wall seconds

| Slicer | XL plate | XL 3DBenchy |
| --- | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 14.22 | 12.21 |
| PancakeSlicer 0.6.2-dev (low-mem) | 17.53 | 13.75 |
| PancakeSlicer 0.6.0 | 26.73 | 16.49 |
| OrcaSlicer 2.5.4 | 31.15 | 15.96 |
| PrusaSlicer 2.9.8 | 37.61 | 19.03 |
| Bambu Studio 02.09.02.65 | 40.03 | 20.03 |
| CuraEngine 5.14.1 | 79.43 | 10.88 |

Median peak memory, MiB

| Slicer | XL plate | XL 3DBenchy |
| --- | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 940 | 779 |
| PancakeSlicer 0.6.2-dev (low-mem) | 695 | 642 |
| PancakeSlicer 0.6.0 | 2582 | 2750 |
| OrcaSlicer 2.5.4 | 4302 | 4591 |
| PrusaSlicer 2.9.8 | 2136 | 2948 |
| Bambu Studio 02.09.02.65 | 3210 | 3286 |
| CuraEngine 5.14.1 | 1125 | 737 |

70 of 70 slices are valid and pass the parity check.


- bench-xl-1: Intel(R) Xeon(R) 6975P-C
- bench-xl-2: AMD EPYC 7763 64-Core Processor
- bench-xl-3: AMD EPYC 9V45 96-Core Processor
- bench-xl-4: AMD EPYC 7763 64-Core Processor
- bench-xl-5: Intel(R) Xeon(R) 6975P-C
