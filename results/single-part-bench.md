# single-part-bench

Wall time over PancakeSlicer 0.6.2-dev on the same VM in the same pass. Median of 10 trials.

| Slicer | 3DBenchy | Raspberry Pi 4 case | Prusa MINI Z bottom | Gridfinity 5x3 baseplate | NEMA 23 gearbox | NASA Moon, Tycho crater | Geomean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| PancakeSlicer 0.6.2-dev (low-mem) | 1.03 | 1.06 | 1.06 | 1.06 | 1.03 | 1.03 | 1.05 |
| CuraEngine 5.14.1 | 1.01 | 1.66 | 1.89 | 2.21 | 1.49 | 0.84 | 1.44 |
| PancakeSlicer 0.6.0 | 1.76 | 1.64 | 1.87 | 1.83 | 1.37 | 1.65 | 1.68 |
| OrcaSlicer 2.5.4 | 1.61 | 1.93 | 1.87 | 2.42 | 1.87 | 1.98 | 1.93 |
| Bambu Studio 02.09.02.65 | 3.54 | 2.47 | 2.75 | 3.56 | 2.49 | 3.98 | 3.08 |
| PrusaSlicer 2.9.8 | 4.95 | 2.72 | 3.81 | 3.90 | 2.46 | 5.68 | 3.75 |

Median wall seconds

| Slicer | 3DBenchy | Raspberry Pi 4 case | Prusa MINI Z bottom | Gridfinity 5x3 baseplate | NEMA 23 gearbox | NASA Moon, Tycho crater |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 0.94 | 0.20 | 1.73 | 1.82 | 6.71 | 21.78 |
| PancakeSlicer 0.6.2-dev (low-mem) | 0.95 | 0.22 | 2.17 | 1.94 | 7.07 | 21.83 |
| CuraEngine 5.14.1 | 0.92 | 0.33 | 3.28 | 3.97 | 10.03 | 17.79 |
| PancakeSlicer 0.6.0 | 1.57 | 0.33 | 3.22 | 3.42 | 9.17 | 34.72 |
| OrcaSlicer 2.5.4 | 1.42 | 0.39 | 3.20 | 4.54 | 13.25 | 42.61 |
| Bambu Studio 02.09.02.65 | 3.19 | 0.51 | 5.14 | 6.73 | 16.74 | 86.46 |
| PrusaSlicer 2.9.8 | 4.55 | 0.56 | 7.03 | 7.06 | 16.54 | 122.72 |

Median peak memory, MiB

| Slicer | 3DBenchy | Raspberry Pi 4 case | Prusa MINI Z bottom | Gridfinity 5x3 baseplate | NEMA 23 gearbox | NASA Moon, Tycho crater |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PancakeSlicer 0.6.2-dev | 97 | 84 | 180 | 189 | 221 | 673 |
| PancakeSlicer 0.6.2-dev (low-mem) | 92 | 74 | 179 | 157 | 225 | 652 |
| CuraEngine 5.14.1 | 80 | 66 | 244 | 212 | 282 | 721 |
| PancakeSlicer 0.6.0 | 133 | 84 | 284 | 294 | 544 | 1801 |
| OrcaSlicer 2.5.4 | 224 | 163 | 493 | 521 | 852 | 2977 |
| Bambu Studio 02.09.02.65 | 178 | 132 | 345 | 367 | 649 | 1946 |
| PrusaSlicer 2.9.8 | 261 | 117 | 675 | 374 | 1018 | 1849 |

420 of 420 slices are valid and pass the parity check.


- bench-moon-1: AMD EPYC 7763 64-Core Processor
- bench-moon-2: Intel(R) Xeon(R) 6975P-C
- bench-moon-3: Intel(R) Xeon(R) 6975P-C
- bench-moon-4: AMD EPYC 9V74 80-Core Processor
- bench-moon-5: AMD EPYC 9V45 96-Core Processor
- bench-small-1: Intel(R) Xeon(R) 6975P-C
- bench-small-2: Intel(R) Xeon(R) 6975P-C
- bench-small-3: AMD EPYC 7763 64-Core Processor
- bench-small-4: Intel(R) Xeon(R) 6975P-C
- bench-small-5: AMD EPYC 7763 64-Core Processor
