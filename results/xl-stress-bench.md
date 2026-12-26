# xl-stress-bench

Wall time over PancakeSlicer 0.6.2-dev on the same VM in the same pass. Median of 5 trials.

| Slicer | XL plate | XL 3DBenchy | Geomean |
| --- | ---: | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 0.99 | 0.80 | 0.89 |
| PancakeSlicer 0.6.2-dev | 1.00 | 1.00 | 1.00 |
| PancakeSlicer 0.6.2-dev (low-mem) | 1.11 | 1.17 | 1.14 |
| OrcaSlicer 2.5.4 | 2.16 | 1.40 | 1.74 |
| PancakeSlicer 0.5.15 | 2.25 | 1.87 | 2.05 |
| PrusaSlicer 2.9.8 | 2.52 | 1.71 | 2.08 |
| Bambu Studio 02.09.02.65 | 2.65 | 1.70 | 2.12 |
| CuraEngine 5.14.1 | 5.18 | 0.97 | 2.24 |

Median wall seconds

| Slicer | XL plate | XL 3DBenchy |
| --- | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 19.89 | 11.83 |
| PancakeSlicer 0.6.2-dev | 20.01 | 14.01 |
| PancakeSlicer 0.6.2-dev (low-mem) | 22.14 | 16.94 |
| OrcaSlicer 2.5.4 | 41.80 | 21.48 |
| PancakeSlicer 0.5.15 | 43.88 | 28.62 |
| PrusaSlicer 2.9.8 | 50.44 | 26.14 |
| Bambu Studio 02.09.02.65 | 51.73 | 25.97 |
| CuraEngine 5.14.1 | 103.71 | 14.86 |

Median peak memory, MiB

| Slicer | XL plate | XL 3DBenchy |
| --- | ---: | ---: |
| PancakeSlicer 0.6.1-dev | 590 | 499 |
| PancakeSlicer 0.6.2-dev | 937 | 777 |
| PancakeSlicer 0.6.2-dev (low-mem) | 696 | 648 |
| OrcaSlicer 2.5.4 | 4317 | 4587 |
| PancakeSlicer 0.5.15 | 3232 | 3591 |
| PrusaSlicer 2.9.8 | 2164 | 2920 |
| Bambu Studio 02.09.02.65 | 3130 | 3287 |
| CuraEngine 5.14.1 | 1127 | 738 |

80 of 80 slices are valid and pass the parity check.


- bench-xl-1: Intel(R) Xeon(R) 6975P-C
- bench-xl-2: INTEL(R) XEON(R) PLATINUM 8573C
- bench-xl-3: AMD EPYC 9V45 96-Core Processor
- bench-xl-4: AMD EPYC 7763 64-Core Processor
- bench-xl-5: AMD EPYC 7763 64-Core Processor
