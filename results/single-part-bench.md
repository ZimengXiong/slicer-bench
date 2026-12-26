# single-part-bench

Wall time over PancakeSlicer 0.6.2-dev on the same VM in the same pass. Median of 10 trials.

| Slicer | 3DBenchy | Raspberry Pi 4 case | Prusa MINI Z bottom | Gridfinity 5x3 baseplate | NEMA 23 gearbox | NASA Moon, Tycho crater | Geomean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| PancakeSlicer 0.6.2-dev (low-mem) | 1.04 | 1.07 | 1.06 | 1.07 | 1.03 | 1.03 | 1.05 |
| PancakeSlicer 0.6.1-dev | 1.04 | 1.12 | 1.03 | 1.15 | 0.90 | 1.30 | 1.08 |
| CuraEngine 5.14.1 | 0.97 | 1.56 | 1.83 | 2.02 | 1.42 | 0.85 | 1.38 |
| OrcaSlicer 2.5.4 | 1.62 | 1.95 | 1.86 | 2.31 | 1.79 | 2.00 | 1.91 |
| PancakeSlicer 0.5.15 | 1.96 | 1.95 | 2.17 | 2.33 | 1.70 | 2.40 | 2.07 |
| Bambu Studio 02.09.02.65 | 3.38 | 2.32 | 2.63 | 3.14 | 2.29 | 4.15 | 2.92 |
| PrusaSlicer 2.9.8 | 4.59 | 2.61 | 3.70 | 3.52 | 2.28 | 5.81 | 3.57 |

Median wall seconds

| Slicer | 3DBenchy | Raspberry Pi 4 case | Prusa MINI Z bottom | Gridfinity 5x3 baseplate | NEMA 23 gearbox | NASA Moon, Tycho crater |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 0.91 | 0.21 | 1.75 | 2.03 | 6.90 | 21.03 |
| PancakeSlicer 0.6.2-dev (low-mem) | 0.94 | 0.22 | 1.85 | 2.02 | 6.93 | 21.33 |
| PancakeSlicer 0.6.1-dev | 0.95 | 0.23 | 1.79 | 2.24 | 6.28 | 26.96 |
| CuraEngine 5.14.1 | 0.90 | 0.34 | 3.29 | 3.98 | 10.03 | 17.85 |
| OrcaSlicer 2.5.4 | 1.44 | 0.39 | 3.34 | 4.29 | 12.09 | 41.99 |
| PancakeSlicer 0.5.15 | 1.76 | 0.41 | 3.79 | 4.37 | 12.00 | 48.76 |
| Bambu Studio 02.09.02.65 | 3.18 | 0.51 | 4.76 | 6.40 | 16.47 | 86.15 |
| PrusaSlicer 2.9.8 | 4.25 | 0.56 | 6.58 | 7.08 | 16.49 | 122.54 |

Median peak memory, MiB

| Slicer | 3DBenchy | Raspberry Pi 4 case | Prusa MINI Z bottom | Gridfinity 5x3 baseplate | NEMA 23 gearbox | NASA Moon, Tycho crater |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 97 | 84 | 180 | 192 | 223 | 670 |
| PancakeSlicer 0.6.2-dev (low-mem) | 92 | 75 | 178 | 160 | 223 | 657 |
| PancakeSlicer 0.6.1-dev | 89 | 72 | 177 | 135 | 200 | 485 |
| CuraEngine 5.14.1 | 80 | 66 | 242 | 214 | 282 | 718 |
| OrcaSlicer 2.5.4 | 221 | 164 | 491 | 523 | 859 | 2972 |
| PancakeSlicer 0.5.15 | 136 | 86 | 306 | 352 | 647 | 2304 |
| Bambu Studio 02.09.02.65 | 179 | 132 | 342 | 368 | 645 | 1954 |
| PrusaSlicer 2.9.8 | 262 | 117 | 667 | 376 | 1018 | 1852 |

480 of 480 slices are valid and pass the parity check.


- bench-moon-1: Intel(R) Xeon(R) 6975P-C
- bench-moon-2: AMD EPYC 7763 64-Core Processor
- bench-moon-3: AMD EPYC 9V74 80-Core Processor
- bench-moon-4: Intel(R) Xeon(R) 6975P-C
- bench-moon-5: Intel(R) Xeon(R) 6975P-C
- bench-small-1: AMD EPYC 9V74 80-Core Processor
- bench-small-2: Intel(R) Xeon(R) 6975P-C
- bench-small-3: Intel(R) Xeon(R) 6975P-C
- bench-small-4: AMD EPYC 9V45 96-Core Processor
- bench-small-5: AMD EPYC 9V74 80-Core Processor
