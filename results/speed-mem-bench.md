Ratio is wall time over PancakeSlicer 0.6.2-dev on the same VM, above 1 is slower.
Each plate is the median over VMs, with the lowest and highest VM in brackets.

## Linux x64 (ubuntu-24.04)

| # | Slicer | Geomean ratio | P1 ratio | P2 ratio | P3 ratio | P4 ratio | P5 ratio | P6 ratio | P1 median s | P2 median s | P3 median s | P4 median s | P5 median s | P6 median s | P1 peak MiB | P2 peak MiB | P3 peak MiB | P4 peak MiB | P5 peak MiB | P6 peak MiB | P7 peak MiB | Valid |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | PancakeSlicer 0.6.1-dev | 0.906 | 1.00 (0.86 to 1.15) | 0.73 (0.69 to 0.88) | 0.94 (0.91 to 1.02) | 0.94 (0.92 to 0.97) | 0.89 (0.81 to 0.90) | 0.97 (0.90 to 0.97) | 2.22 | 1.60 | 3.91 | 3.59 | 5.57 | 5.13 | 154 | 150 | 226 | 213 | 282 | 303 | 421 | 30/30 |
| 2 | PancakeSlicer 0.6.2-dev | 1.000 | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 2.19 | 2.21 | 4.23 | 3.83 | 6.22 | 5.29 | 209 | 223 | 381 | 353 | 447 | 542 | 641 | 30/30 |
| 3 | PancakeSlicer 0.6.2-dev (low-mem) | 1.125 | 1.14 (1.13 to 1.32) | 1.02 (0.99 to 1.16) | 1.14 (1.13 to 1.15) | 1.16 (1.14 to 1.16) | 1.12 (1.07 to 1.13) | 1.18 (1.13 to 1.19) | 2.82 | 2.25 | 4.79 | 4.43 | 7.04 | 6.31 | 168 | 181 | 292 | 277 | 341 | 414 | 484 | 30/30 |
| 4 | PancakeSlicer 0.6.0 | 1.679 | 1.84 (1.57 to 2.05) | 1.41 (1.36 to 1.81) | 1.72 (1.59 to 1.88) | 1.78 (1.65 to 1.81) | 1.62 (1.44 to 1.64) | 1.73 (1.55 to 1.76) | 4.20 | 3.21 | 7.23 | 6.82 | 10.10 | 9.19 | 440 | 365 | 691 | 643 | 1007 | 1063 | 1756 | 30/30 |
| 5 | Gladius 0.3.0a | 1.770 | 1.72 (1.51 to 1.83) | 1.88 (1.70 to 2.31) | 2.13 (1.99 to 2.35) | 2.47 (2.29 to 2.68) | 1.33 (1.19 to 1.38) | 1.36 (1.13 to 1.37) | 3.86 | 4.15 | 8.90 | 9.46 | 8.40 | 7.27 | 247 | 207 | 496 | 479 | 705 | 501 | 1299 | 30/30 |
| 6 | OrcaSlicer 2.5.4 | 1.953 | 2.09 (1.84 to 2.22) | 1.63 (1.55 to 1.91) | 1.97 (1.92 to 2.21) | 2.09 (1.98 to 2.13) | 1.87 (1.65 to 1.89) | 2.11 (1.95 to 2.15) | 4.52 | 3.49 | 8.47 | 8.00 | 11.64 | 11.18 | 746 | 667 | 1216 | 1185 | 1621 | 2175 | 2993 | 30/30 |
| 7 | CuraEngine 5.14.1 | 2.146 | 1.94 (1.63 to 1.97) | 1.50 (1.37 to 1.68) | 2.33 (2.13 to 2.42) | 2.73 (2.48 to 2.83) | 2.39 (2.10 to 2.50) | 2.19 (1.88 to 2.26) | 4.25 | 3.07 | 9.97 | 10.82 | 15.38 | 11.80 | 225 | 201 | 391 | 397 | 482 | 514 | 834 | 30/30 |
| 8 | Mica ff33da4 | 2.272 | 2.52 (2.04 to 2.62) | 1.83 (1.69 to 2.22) | 2.38 (2.18 to 2.42) | 2.38 (2.11 to 2.40) | 2.29 (2.00 to 2.32) | 2.30 (1.97 to 2.34) | 5.52 | 4.00 | 10.06 | 9.10 | 14.21 | 12.39 | 423 | 370 | 671 | 645 | 837 | 809 | not run | 30/30 |
| 9 | Bambu Studio 02.09.02.65 | 2.398 | 2.66 (2.12 to 2.98) | 1.88 (1.76 to 2.31) | 2.49 (2.25 to 2.61) | 2.63 (2.35 to 2.71) | 2.30 (2.10 to 2.42) | 2.53 (2.17 to 2.65) | 5.82 | 4.17 | 10.72 | 10.26 | 14.91 | 13.89 | 575 | 456 | 857 | 809 | 1260 | 1337 | 2227 | 30/30 |
| 10 | PrusaSlicer 2.9.8 | 2.471 | 2.76 (2.48 to 3.20) | 1.95 (1.76 to 2.37) | 2.51 (2.27 to 2.58) | 2.69 (2.42 to 2.73) | 2.47 (2.23 to 2.56) | 2.53 (2.14 to 2.59) | 5.97 | 4.31 | 10.61 | 10.29 | 15.85 | 13.58 | 463 | 368 | 669 | 655 | 944 | 955 | 1794 | 30/30 |
| 11 | SuperSlicer 2.5.59.13 | 3.047 | 3.75 (3.28 to 4.34) | 2.61 (2.13 to 2.83) | 3.31 (3.04 to 3.39) | 2.83 (2.57 to 2.90) | 2.80 (2.37 to 2.87) | 3.12 (2.70 to 3.24) | 8.05 | 5.17 | 13.96 | 10.77 | 17.31 | 16.37 | 264 | 199 | 377 | 365 | 555 | 599 | 927 | 30/30 |

Plate 1 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 15.6 GiB

Plate 1 VM 2: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 1 VM 3: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 1 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 1 VM 5: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 2 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 15.6 GiB

Plate 2 VM 2: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 2 VM 3: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 2 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 2 VM 5: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 3 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 15.6 GiB

Plate 3 VM 2: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 3 VM 3: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 3 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 3 VM 5: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 4 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 15.6 GiB

Plate 4 VM 2: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 4 VM 3: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 4 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 4 VM 5: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 5 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 15.6 GiB

Plate 5 VM 2: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 5 VM 3: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 5 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 5 VM 5: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 6 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 15.6 GiB

Plate 6 VM 2: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 6 VM 3: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 6 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 6 VM 5: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

## macOS arm64 (macos-15)

| # | Slicer | Geomean ratio | P1 ratio | P2 ratio | P3 ratio | P4 ratio | P5 ratio | P6 ratio | P1 median s | P2 median s | P3 median s | P4 median s | P5 median s | P6 median s | P1 peak MiB | P2 peak MiB | P3 peak MiB | P4 peak MiB | P5 peak MiB | P6 peak MiB | P7 peak MiB | Valid |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | PancakeSlicer 0.6.2-dev | 1.000 | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 2.34 | 1.85 | 4.95 | 4.37 | 7.08 | 4.62 | 258 | 244 | 409 | 390 | 531 | 606 | 811 | 24/24 |
| 2 | PancakeSlicer 0.6.1-dev | 1.002 | 1.09 (1.07 to 1.28) | 0.92 (0.89 to 1.22) | 1.02 (0.72 to 1.08) | 1.06 (0.94 to 1.38) | 0.91 (0.82 to 1.20) | 1.03 (0.94 to 1.10) | 2.56 | 1.84 | 5.07 | 4.43 | 6.36 | 4.64 | 192 | 175 | 270 | 258 | 349 | 358 | 526 | 24/24 |
| 3 | PancakeSlicer 0.6.2-dev (low-mem) | 1.273 | 1.45 (1.17 to 1.54) | 1.26 (1.13 to 1.37) | 1.17 (1.05 to 1.32) | 1.46 (1.20 to 1.78) | 1.06 (0.98 to 1.22) | 1.28 (1.24 to 1.39) | 3.53 | 2.35 | 5.68 | 6.12 | 7.09 | 5.94 | 192 | 192 | 321 | 298 | 385 | 461 | 546 | 24/24 |
| 4 | PancakeSlicer 0.6.0 | 2.047 | 2.12 (2.02 to 2.31) | 2.03 (1.77 to 3.04) | 2.09 (1.53 to 2.36) | 2.12 (2.00 to 2.43) | 1.79 (1.58 to 2.48) | 2.16 (2.00 to 2.29) | 4.89 | 4.06 | 10.23 | 9.00 | 12.63 | 10.03 | 441 | 370 | 690 | 655 | 1000 | 1072 | 1815 | 24/24 |
| 5 | OrcaSlicer 2.5.4 | 2.309 | 2.55 (1.97 to 2.99) | 2.36 (2.16 to 2.80) | 2.47 (2.05 to 2.78) | 2.28 (2.17 to 2.44) | 1.83 (1.45 to 1.95) | 2.46 (2.24 to 2.70) | 6.22 | 4.70 | 12.34 | 10.17 | 11.81 | 11.15 | 868 | 825 | 1384 | 1163 | 1802 | 2357 | 3100 | 24/24 |
| 6 | CuraEngine 5.14.1 | 2.362 | 1.96 (1.84 to 3.41) | 1.75 (1.70 to 1.95) | 2.58 (2.41 to 2.65) | 2.99 (2.75 to 3.36) | 2.46 (2.13 to 3.15) | 2.68 (2.17 to 3.08) | 4.73 | 3.28 | 12.80 | 12.48 | 16.56 | 11.46 | 209 | 195 | 403 | 402 | 485 | 541 | 870 | 24/24 |
| 7 | Mica ff33da4 | 2.455 | 2.70 (2.43 to 2.85) | 2.37 (2.26 to 2.77) | 2.38 (2.32 to 2.94) | 2.43 (2.04 to 2.71) | 2.07 (1.77 to 2.77) | 2.87 (2.64 to 2.91) | 6.36 | 4.55 | 11.99 | 9.36 | 14.15 | 12.76 | 387 | 319 | 584 | 556 | 727 | 719 | not run | 24/24 |
| 8 | Bambu Studio 02.09.02.65 | 2.840 | 2.88 (2.53 to 3.26) | 2.55 (2.45 to 4.03) | 2.79 (2.43 to 3.04) | 3.13 (2.69 to 3.58) | 2.53 (2.09 to 2.77) | 3.25 (2.44 to 3.65) | 7.27 | 5.11 | 13.36 | 13.16 | 17.49 | 13.87 | 726 | 606 | 1006 | 965 | 1448 | 1540 | 2437 | 24/24 |
| 9 | SuperSlicer 2.5.59.13 | 2.984 | 3.63 (3.46 to 3.79) | 2.64 (2.53 to 3.44) | 2.93 (2.92 to 3.00) | 2.96 (2.59 to 3.21) | 2.51 (2.06 to 3.31) | 3.37 (2.96 to 3.77) | 8.56 | 5.33 | 14.53 | 11.96 | 17.13 | 14.64 | 405 | 257 | 479 | 462 | 778 | 789 | 1181 | 24/24 |
| 10 | PrusaSlicer 2.9.8 | 3.085 | 3.51 (2.96 to 4.06) | 2.68 (2.52 to 3.31) | 3.11 (2.86 to 3.57) | 3.38 (2.81 to 3.62) | 2.75 (2.19 to 3.29) | 3.17 (2.63 to 3.92) | 8.32 | 5.40 | 15.71 | 13.37 | 19.95 | 14.68 | 521 | 464 | 744 | 719 | 1078 | 1088 | 1946 | 24/24 |
| 11 | MacSlice 6185076 | 6.196 | 7.45 (7.33 to 7.89) | 6.31 (6.18 to 6.49) | 5.14 (4.53 to 5.47) | 5.86 (5.47 to 6.51) | 5.17 (4.62 to 6.11) | 7.73 (7.26 to 9.65) | 18.01 | 11.70 | 25.16 | 24.88 | 34.51 | 35.68 | 525 | 540 | 843 | 767 | 1277 | 1366 | 2074 | 24/24 |

Plate 1 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 1 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 1 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 1 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 2 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 2 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 2 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 2 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 3 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 3 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 3 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 3 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 4 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 4 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 4 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 4 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 5 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 5 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 5 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 5 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 6 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 6 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 6 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 6 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

## Windows x64 (windows-latest)

| # | Slicer | Geomean ratio | P1 ratio | P2 ratio | P3 ratio | P4 ratio | P5 ratio | P6 ratio | P1 median s | P2 median s | P3 median s | P4 median s | P5 median s | P6 median s | P1 peak MiB | P2 peak MiB | P3 peak MiB | P4 peak MiB | P5 peak MiB | P6 peak MiB | P7 peak MiB | Valid |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | PancakeSlicer 0.6.2-dev | 1.000 | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 2.86 | 2.33 | 5.19 | 4.83 | 7.71 | 6.61 | 244 | 233 | 390 | 359 | 492 | 575 | 739 | 30/30 |
| 2 | PancakeSlicer 0.6.2-dev (low-mem) | 1.144 | 1.13 (1.04 to 1.14) | 1.16 (1.15 to 1.24) | 1.14 (1.10 to 1.15) | 1.14 (1.11 to 1.23) | 1.11 (1.08 to 1.16) | 1.18 (1.13 to 1.26) | 3.23 | 2.81 | 5.97 | 5.53 | 8.60 | 7.79 | 173 | 182 | 292 | 277 | 352 | 423 | 501 | 30/30 |
| 3 | PancakeSlicer 0.6.1-dev | 1.221 | 1.31 (1.27 to 1.49) | 1.14 (1.09 to 1.17) | 1.25 (1.21 to 1.27) | 1.28 (1.21 to 1.29) | 1.17 (1.14 to 1.46) | 1.20 (1.18 to 1.24) | 3.64 | 2.64 | 6.59 | 6.04 | 8.89 | 7.93 | 173 | 167 | 254 | 238 | 315 | 349 | 492 | 30/30 |
| 4 | PancakeSlicer 0.6.0 | 1.771 | 1.87 (1.85 to 1.92) | 1.77 (1.69 to 2.06) | 1.76 (1.75 to 1.83) | 1.83 (1.78 to 1.87) | 1.63 (1.61 to 2.00) | 1.77 (1.72 to 1.79) | 5.34 | 4.07 | 9.17 | 8.83 | 12.59 | 11.70 | 413 | 332 | 630 | 602 | 969 | 1028 | 1698 | 30/30 |
| 5 | OrcaSlicer 2.5.4 | 1.975 | 2.01 (1.79 to 2.10) | 1.85 (1.66 to 2.15) | 1.94 (1.90 to 2.00) | 2.02 (1.97 to 2.07) | 2.03 (1.80 to 2.20) | 2.02 (1.91 to 2.07) | 5.69 | 4.26 | 10.17 | 9.74 | 16.85 | 13.35 | 641 | 502 | 952 | 940 | 1431 | 1892 | 2871 | 30/30 |
| 6 | Bambu Studio 02.09.02.65 | 2.589 | 2.61 (2.29 to 2.82) | 2.40 (2.19 to 2.45) | 2.59 (2.51 to 2.60) | 2.77 (2.62 to 2.79) | 2.45 (2.24 to 2.78) | 2.73 (2.57 to 2.90) | 7.48 | 5.58 | 13.52 | 13.16 | 18.64 | 17.77 | 481 | 373 | 730 | 693 | 1131 | 1207 | 2000 | 30/30 |
| 7 | CuraEngine 5.14.1 | 2.596 | 2.29 (2.20 to 2.50) | 2.06 (1.91 to 2.12) | 2.75 (2.61 to 2.78) | 3.21 (3.07 to 3.27) | 2.86 (2.64 to 3.03) | 2.57 (2.51 to 2.63) | 6.51 | 4.87 | 14.20 | 15.25 | 21.97 | 16.99 | 142 | 135 | 252 | 259 | 325 | 346 | 544 | 30/30 |
| 8 | PrusaSlicer 2.9.8 | 2.647 | 2.75 (2.46 to 2.94) | 2.43 (2.24 to 2.48) | 2.62 (2.54 to 2.70) | 2.81 (2.65 to 3.60) | 2.60 (2.40 to 2.68) | 2.69 (2.59 to 2.86) | 7.87 | 5.71 | 13.83 | 13.58 | 19.97 | 17.59 | 381 | 345 | 562 | 555 | 1005 | 983 | 1556 | 30/30 |
| 9 | SuperSlicer 2.5.59.13 | 3.951 | 4.68 (4.13 to 5.34) | 3.55 (3.21 to 3.61) | 4.10 (3.88 to 4.30) | 3.85 (3.30 to 4.47) | 3.52 (3.27 to 4.41) | 4.12 (4.00 to 4.29) | 13.40 | 8.26 | 21.29 | 18.62 | 28.23 | 26.56 | 257 | 187 | 374 | 381 | 562 | 691 | 1085 | 30/30 |

Plate 1 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 1 VM 2: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 1 VM 3: Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz, 4 cores, 16.0 GiB

Plate 1 VM 4: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 1 VM 5: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 2 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 2 VM 2: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 2 VM 3: Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz, 4 cores, 16.0 GiB

Plate 2 VM 4: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 2 VM 5: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 2: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 3: Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz, 4 cores, 16.0 GiB

Plate 3 VM 4: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 5: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 4 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 4 VM 2: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 4 VM 3: Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz, 4 cores, 16.0 GiB

Plate 4 VM 4: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 4 VM 5: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 5 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 5 VM 2: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 5 VM 3: Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz, 4 cores, 16.0 GiB

Plate 5 VM 4: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 5 VM 5: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 2: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 4: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 16.0 GiB

G-code hashes ubuntu-24.04 plate 1: {'CuraEngine 5.14.1': ['7edd16af8b643b40', '86e97ca80c7d694a', 'bc0f1c9410592070', 'db9550d6137ced69', 'dc7d0f7068b7c054'], 'Mica ff33da4': ['c8428dab9b90db1c'], 'Gladius 0.3.0a': ['ed1f864f5c125437'], 'PancakeSlicer 0.6.2-dev': ['03a6f377b604e2b9'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['03a6f377b604e2b9'], 'PancakeSlicer 0.6.1-dev': ['949df8ff45aa4e29'], 'PancakeSlicer 0.6.0': ['949df8ff45aa4e29'], 'OrcaSlicer 2.5.4': ['d04b6cc0ffdfe5eb'], 'PrusaSlicer 2.9.8': ['10eabc95b8d22f3f'], 'Bambu Studio 02.09.02.65': ['b3be6722c1d117ad'], 'SuperSlicer 2.5.59.13': ['3704185a54720b8b', '9f47065164cb79ac', 'cf668e2c47862bce', 'e4e83d15e73c13b1', 'e9a0c6f017e99463']} 

G-code hashes ubuntu-24.04 plate 2: {'PancakeSlicer 0.6.2-dev': ['4fe1729e90d73238'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['4fe1729e90d73238'], 'PancakeSlicer 0.6.1-dev': ['382fd79ac796dd3e'], 'PancakeSlicer 0.6.0': ['382fd79ac796dd3e'], 'OrcaSlicer 2.5.4': ['019fb0642aeca425'], 'PrusaSlicer 2.9.8': ['ecc417b4ebfd31bd'], 'Bambu Studio 02.09.02.65': ['20ad9a22cd5b002c'], 'SuperSlicer 2.5.59.13': ['0fc90c8a48bdedc1', '1cf029b90f76e2b9', '30e0d09246cc4bc0', '6e4e93da0d71f701', '9b159affad20b377'], 'CuraEngine 5.14.1': ['2131fa32e9956c68', '375ff475afffec73', '3d5ec4f523fad6bd', '3f2bfc39f1096f81', '4019c377735f3464'], 'Mica ff33da4': ['89b7af754d468456'], 'Gladius 0.3.0a': ['bc6a0150b2217e63']} 

G-code hashes ubuntu-24.04 plate 3: {'PancakeSlicer 0.6.0': ['99967bf4e6375419'], 'OrcaSlicer 2.5.4': ['553acabcd6008ab7'], 'PrusaSlicer 2.9.8': ['e3b90c762eeac8e4'], 'Bambu Studio 02.09.02.65': ['1bd77dc85a6f0854', '269a6754a7c3353f', '6ddacb6a5c67bd87', '781405b8854870cb', 'd00bc65855542171'], 'SuperSlicer 2.5.59.13': ['02f091ccb6351723', '079dea7b91605eb4', '1eb119fdeddf5d19', '2e9f8dec84a2e7db', 'ecbcd4878c37f44a'], 'CuraEngine 5.14.1': ['05533a8ec7331897', '230feb1090e5ed17', '8fe13eecf0b75047', '935e5d89fede11a9', 'cdb49cd09722500c'], 'Mica ff33da4': ['97c5ae0a1ca0c67a'], 'Gladius 0.3.0a': ['7560267da7e534c3'], 'PancakeSlicer 0.6.2-dev': ['af9d728f0a562a47'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['af9d728f0a562a47'], 'PancakeSlicer 0.6.1-dev': ['99967bf4e6375419']} 

G-code hashes ubuntu-24.04 plate 4: {'Bambu Studio 02.09.02.65': ['67bea55c4eef8ff1', '9ff5e256df54da26', 'b22be8c6f74d2e24', 'b305c2b154472273', 'dd9a21f7b549ef45'], 'SuperSlicer 2.5.59.13': ['213e73243c290df2', '24b67ac637bed05d', '2d9fd0c58dc59525', '2f477cac575d3266', '4957c54704520ba0'], 'CuraEngine 5.14.1': ['0fa4890546c55e2c', '2f842906544be1f7', '822c7088413dfe3b', '9964e7fcf23945be', 'd515d87be0b5a5e0'], 'Mica ff33da4': ['51d285438a1fd1af'], 'Gladius 0.3.0a': ['685901f45992f482'], 'PancakeSlicer 0.6.2-dev': ['884dd910130893b8'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['884dd910130893b8'], 'PancakeSlicer 0.6.1-dev': ['a9054d4b8be64cae'], 'PancakeSlicer 0.6.0': ['a9054d4b8be64cae'], 'OrcaSlicer 2.5.4': ['562d04b33492f344'], 'PrusaSlicer 2.9.8': ['4aa00e377b3f0af2']} 

G-code hashes ubuntu-24.04 plate 5: {'Mica ff33da4': ['03a06c9e30b9480d'], 'Gladius 0.3.0a': ['7f12787d6b89e39d'], 'PancakeSlicer 0.6.2-dev': ['cfc57688064565e5'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['cfc57688064565e5'], 'PancakeSlicer 0.6.1-dev': ['1ec120a47975cbfa'], 'PancakeSlicer 0.6.0': ['1ec120a47975cbfa'], 'OrcaSlicer 2.5.4': ['1d5fa0178a138136'], 'PrusaSlicer 2.9.8': ['99ea9e2ed3ececd7'], 'Bambu Studio 02.09.02.65': ['15582bf53b7358d0', '344020ad5c3bb2ec', '36851283a3f4a515', '7f8e5235cc663987'], 'SuperSlicer 2.5.59.13': ['518a55a4e4c21680', '94342688bd898792', 'a1db463bca4f9a6e', 'aa5227e02ad437cb', 'f5e1b3d9e91a8d80'], 'CuraEngine 5.14.1': ['00bb627e79206fd5', '1143a96572bb3526', '724bb7e9b821b0da', '959b58a574628b90', 'ecd7d0d00835c87c']} 

G-code hashes ubuntu-24.04 plate 6: {'PancakeSlicer 0.6.2-dev (low-mem)': ['29652df4729b36fc'], 'PancakeSlicer 0.6.1-dev': ['3466d059a06e03ec'], 'PancakeSlicer 0.6.0': ['3466d059a06e03ec'], 'OrcaSlicer 2.5.4': ['9393e011db663947'], 'PrusaSlicer 2.9.8': ['6a82d64815c49697'], 'Bambu Studio 02.09.02.65': ['042a84d30382f426', 'c4aa07090c508d02'], 'SuperSlicer 2.5.59.13': ['323f0e0cda6cfecd', '4c7f09ec8744ecba', '56bd96be74f24366', 'dfed5ec0f140752c', 'e93f16078e371378'], 'CuraEngine 5.14.1': ['0a26f7e0a674f6c9', '19b6c6546213212b', '46fea47d6ecfa101', '5dbdd57b007be7f2', 'bf7b9e72e6566358'], 'Mica ff33da4': ['58e9b540edfbfe56'], 'Gladius 0.3.0a': ['1042bf38097df3ee'], 'PancakeSlicer 0.6.2-dev': ['29652df4729b36fc']} 

G-code hashes ubuntu-24.04 plate 7: {'OrcaSlicer 2.5.4': ['6a498021b37d8876'], 'PrusaSlicer 2.9.8': ['c1062e648906cfe8'], 'Bambu Studio 02.09.02.65': ['1addd8a912b42b66', '320102fa21ba6aa3', '71f497ffe65ac3f6', '8854752cac02ffd2', 'cec408bdd10949e7'], 'SuperSlicer 2.5.59.13': ['2c85c343b67967ca', '664579d5c41bfa89', '982e462f1bbd51ff', 'a7537caf4ce158d8', 'a95aa5ef765902c1'], 'CuraEngine 5.14.1': ['0935419f9cc264e6', '4d7395eb8b97fc98', '5baa4d0cb68564d4', '880f118c0cb38d94', 'd8c736f5717d84c8'], 'Gladius 0.3.0a': ['005fa08c67d0433d'], 'PancakeSlicer 0.6.2-dev': ['10387c1dc17043cf'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['10387c1dc17043cf'], 'PancakeSlicer 0.6.1-dev': ['2d0d064d351f6757'], 'PancakeSlicer 0.6.0': ['2d0d064d351f6757']} 

G-code hashes macos-15 plate 1: {'CuraEngine 5.14.1': ['7efc016496a960f2', 'b058271434ed6e06', 'e2b13a16287de5a0', 'ea1603da3a2641a1'], 'Mica ff33da4': ['c8428dab9b90db1c'], 'MacSlice 6185076': ['0f6bfa898d5a6bc9'], 'PancakeSlicer 0.6.2-dev': ['4916725789ded462'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['4916725789ded462'], 'PancakeSlicer 0.6.1-dev': ['9137ad7b96bda274'], 'PancakeSlicer 0.6.0': ['9137ad7b96bda274'], 'OrcaSlicer 2.5.4': ['d8b0743b868c9dff'], 'PrusaSlicer 2.9.8': ['1016635d18145a97'], 'Bambu Studio 02.09.02.65': ['67079c9bfb0c8617'], 'SuperSlicer 2.5.59.13': ['7a22d50e6f9d6fab', 'dc078e0c34d3846e', 'f30479b9ae26af2f', 'fc27b91948e23cd9']} 

G-code hashes macos-15 plate 2: {'PancakeSlicer 0.6.2-dev': ['bc8ff1e8f3408ee8'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['bc8ff1e8f3408ee8'], 'PancakeSlicer 0.6.1-dev': ['09640a54767dd07b'], 'PancakeSlicer 0.6.0': ['09640a54767dd07b'], 'OrcaSlicer 2.5.4': ['0d66b70e510ae49b'], 'PrusaSlicer 2.9.8': ['6d369bd537975d5d'], 'Bambu Studio 02.09.02.65': ['4d40623c0ea56e2b'], 'SuperSlicer 2.5.59.13': ['3cfd0cc8562454cb', '4a456c6eb60aacba', 'e4a5cd6b011c9e61', 'ec3235d3c232916b'], 'CuraEngine 5.14.1': ['559df54429b2b986', '5ce70e2d418d2d3a', '80d06a58206a554f', 'b8a55499add4fef7'], 'Mica ff33da4': ['89b7af754d468456'], 'MacSlice 6185076': ['3435f621a10067a4']} 

G-code hashes macos-15 plate 3: {'PancakeSlicer 0.6.0': ['b1410e3793346c34'], 'OrcaSlicer 2.5.4': ['1b90ec7461d89223'], 'PrusaSlicer 2.9.8': ['05741b2e17be2e3e'], 'Bambu Studio 02.09.02.65': ['1cf9ae52192d341a', '815a8af50ed9f2cd', 'acdca1227793bf76'], 'SuperSlicer 2.5.59.13': ['4dd128748f80f73d', '7c0a87d504ac2367', 'b9ea64ba95b536ee', 'f984fe5574084b7c'], 'CuraEngine 5.14.1': ['33beba762eaae5f5', '73b17179131c5137', 'b31c2c22b3c2af63', 'f5563f965a7dc4b9'], 'Mica ff33da4': ['97c5ae0a1ca0c67a'], 'MacSlice 6185076': ['37ae9c64adae682a'], 'PancakeSlicer 0.6.2-dev': ['eff6a8a9b336eab1'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['eff6a8a9b336eab1'], 'PancakeSlicer 0.6.1-dev': ['b1410e3793346c34']} 

G-code hashes macos-15 plate 4: {'Bambu Studio 02.09.02.65': ['2c32a810dd916bac', '52d4d9c40e94a307', '89b42811c95bb374', 'daed7c6b46013771'], 'SuperSlicer 2.5.59.13': ['5b597b232f88b15c', '853a77ba20cd484c', 'c638c9546daa0808', 'e5864c20b4d0f032'], 'CuraEngine 5.14.1': ['3cfd47d85cdbe56a', 'a98b8f78aa58194d', 'a9b2f80bd2ca833e', 'c3180a96feaec424'], 'Mica ff33da4': ['51d285438a1fd1af'], 'MacSlice 6185076': ['fa7a6f0faf349d40'], 'PancakeSlicer 0.6.2-dev': ['494fa28c64abf089'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['494fa28c64abf089'], 'PancakeSlicer 0.6.1-dev': ['c55256d93d0841dc'], 'PancakeSlicer 0.6.0': ['c55256d93d0841dc'], 'OrcaSlicer 2.5.4': ['0d0884af742ee0c1'], 'PrusaSlicer 2.9.8': ['85f038a1dbc4faf6']} 

G-code hashes macos-15 plate 5: {'Mica ff33da4': ['03a06c9e30b9480d'], 'MacSlice 6185076': ['03bcf68b01de7683'], 'PancakeSlicer 0.6.2-dev': ['f70f192630057e56'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['f70f192630057e56'], 'PancakeSlicer 0.6.1-dev': ['07c5d6b38c72b178'], 'PancakeSlicer 0.6.0': ['07c5d6b38c72b178'], 'OrcaSlicer 2.5.4': ['8f43ecd34fb05d8b'], 'PrusaSlicer 2.9.8': ['f853ec1ef959a347'], 'Bambu Studio 02.09.02.65': ['076d5b50aa9819bb', 'ed69f7b01ac0bb84'], 'SuperSlicer 2.5.59.13': ['30c458e29f12d1b7', '80e3ae718328f1f4', 'a69d796376bb74a8', 'eed1b953c19975bd'], 'CuraEngine 5.14.1': ['3a1e824826428b26', '6bfbafb0c059e928', 'd7ca5a9a28011ce4', 'd85454e1b4bb66a9']} 

G-code hashes macos-15 plate 6: {'PancakeSlicer 0.6.2-dev (low-mem)': ['4e10d5944b775c4f'], 'PancakeSlicer 0.6.1-dev': ['f6f469df19308090'], 'PancakeSlicer 0.6.0': ['f6f469df19308090'], 'OrcaSlicer 2.5.4': ['7bb60da0c4418f3d'], 'PrusaSlicer 2.9.8': ['fcee5f5c42df133e'], 'Bambu Studio 02.09.02.65': ['4811f6528c1b69e3'], 'SuperSlicer 2.5.59.13': ['10ff4c52330940bf', '5089982e91e23049', 'b7892b57c0e7cb74', 'f240a1aa08f6d137'], 'CuraEngine 5.14.1': ['0da27b8227e86ca5', '4f44fe89df1cdb66', '6e40338ba38a65e1', 'cd34aef1d84d9cbc'], 'Mica ff33da4': ['58e9b540edfbfe56'], 'MacSlice 6185076': ['745bbb23f205cbb1'], 'PancakeSlicer 0.6.2-dev': ['4e10d5944b775c4f']} 

G-code hashes macos-15 plate 7: {'OrcaSlicer 2.5.4': ['e137759634255472'], 'PrusaSlicer 2.9.8': ['2d4aea15263e5d7b'], 'Bambu Studio 02.09.02.65': ['0ef858f253a612b5', '112d59378aa94e06', 'b223d9297b144dbb', 'ebd4edeefe383467'], 'SuperSlicer 2.5.59.13': ['013225bd20f6450e', '1dadb790c314fbab', '3d8ef83400d7f3d2', 'f379494a1ffefe75'], 'CuraEngine 5.14.1': ['347bff05c84dddca', '42e75f79c400b08d', '4c97f476dccfd7da', 'af6805b074398c33'], 'MacSlice 6185076': ['a32ba37f1736b78a'], 'PancakeSlicer 0.6.2-dev': ['228930c5b09d0840'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['228930c5b09d0840'], 'PancakeSlicer 0.6.1-dev': ['7aa0020e17459527'], 'PancakeSlicer 0.6.0': ['7aa0020e17459527']} 

G-code hashes windows-latest plate 1: {'PrusaSlicer 2.9.8': ['9e6cea86ac567e39'], 'Bambu Studio 02.09.02.65': ['13b00cce4c50bd38'], 'SuperSlicer 2.5.59.13': ['43a7ed3b56b1aa8e', '99ebcea6e0caa6a2', '9fcb7c4235708482', 'aab8cb4c59d0fb17', 'e5ecea4ee5cdcba6'], 'CuraEngine 5.14.1': ['03f4ef4fc06c9140', '8618f5f909203fed', 'bdb23066b0124aed', 'c2021eb922593b2b', 'd654e7199c0678c3'], 'PancakeSlicer 0.6.2-dev': ['46523f4554f028f2'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['46523f4554f028f2'], 'PancakeSlicer 0.6.1-dev': ['f9e748500c0d83f3'], 'PancakeSlicer 0.6.0': ['f9e748500c0d83f3'], 'OrcaSlicer 2.5.4': ['c83312fadb354363']} 

G-code hashes windows-latest plate 2: {'SuperSlicer 2.5.59.13': ['1aa31252977f3335', '7c28b419db78fa49', '91d617bbb3fb8725', '9c3fe779a1a52aaf', 'a7849a81b0842517'], 'CuraEngine 5.14.1': ['195d919c349c981d', '32697a4819d735b2', '4617e0af517e9ecc', '4f56551d8441740f', 'cc3ee18a24e96a38'], 'PancakeSlicer 0.6.2-dev': ['1348dde2c51cdcf0'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['1348dde2c51cdcf0'], 'PancakeSlicer 0.6.1-dev': ['22dc22b23c1ec32d'], 'PancakeSlicer 0.6.0': ['22dc22b23c1ec32d'], 'OrcaSlicer 2.5.4': ['fc906a680ac162a6'], 'PrusaSlicer 2.9.8': ['8e4c3327d89ecee8'], 'Bambu Studio 02.09.02.65': ['1ef692271bed18f8']} 

G-code hashes windows-latest plate 3: {'PancakeSlicer 0.6.2-dev': ['555cde69741978a9'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['555cde69741978a9'], 'PancakeSlicer 0.6.1-dev': ['d175bb58c2d584a2'], 'PancakeSlicer 0.6.0': ['d175bb58c2d584a2'], 'OrcaSlicer 2.5.4': ['68c417fe9ee492df'], 'PrusaSlicer 2.9.8': ['cab5407283fb09ef'], 'Bambu Studio 02.09.02.65': ['0be3679b6551fbc9', '7b6c6b733718055f', 'fd57ac877b0e06b4'], 'SuperSlicer 2.5.59.13': ['260f9235bda2413a', '781990d0486178b7', '89f6e70b704ea1f7', 'ce5479b1fdf5d48f', 'f7b1fb8c4de0958f'], 'CuraEngine 5.14.1': ['38f9ba4d6278815d', '5fc5b9effba1842f', '87abc6244bf4b35e', 'dfaf3ac18759df27', 'e63655c8ff0c26ec']} 

G-code hashes windows-latest plate 4: {'PancakeSlicer 0.6.1-dev': ['e056df55827eb96a'], 'PancakeSlicer 0.6.0': ['e056df55827eb96a'], 'OrcaSlicer 2.5.4': ['dedee853f9386555'], 'PrusaSlicer 2.9.8': ['0a6a263700e6ff5b'], 'Bambu Studio 02.09.02.65': ['27bcf9f4a14b9756', '3853c5f452ee0d27', '69669cb868d9b01d', '6b2041aac33d63dc', 'bf055342261d967c'], 'SuperSlicer 2.5.59.13': ['389cbb84141e9e32', '71e5b1269405f5d9', '7deeeb629683c8bb', '9aae7fd2dc6e7a27', 'a51fc164f032e294'], 'CuraEngine 5.14.1': ['4268c7f4ab894048', '74e13331962e185a', '76a86059d9e0b741', 'c2a38323cb4631d1', 'f0fa39a6be359c10'], 'PancakeSlicer 0.6.2-dev': ['3a972db29ec8dbbf'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['3a972db29ec8dbbf']} 

G-code hashes windows-latest plate 5: {'OrcaSlicer 2.5.4': ['ffd397eda3a582a9'], 'PrusaSlicer 2.9.8': ['267c5fa7d0e21572'], 'Bambu Studio 02.09.02.65': ['11bd079dfdd98055', 'c4e99a32848f5507', 'e5d54c9b0649ec67', 'e8cc47e7844d3fcc'], 'SuperSlicer 2.5.59.13': ['5074e940d5e1ab85', '546e130846a3ce20', '5934e5f56c28ac26', '7ca0287e1937dfad', 'c624a4dc6b3d9b64'], 'CuraEngine 5.14.1': ['2beb2fa19760c624', '95fa84ccf1d3e156', 'a10497b45b443e4a', 'c1807f873f7212fd', 'ec0593ec8912e54e'], 'PancakeSlicer 0.6.2-dev': ['e8e308db1b02c565'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['e8e308db1b02c565'], 'PancakeSlicer 0.6.1-dev': ['94d1060b02c34dd1'], 'PancakeSlicer 0.6.0': ['94d1060b02c34dd1']} 

G-code hashes windows-latest plate 6: {'Bambu Studio 02.09.02.65': ['55ef30c40bdff89b'], 'SuperSlicer 2.5.59.13': ['1ada343f0aaf604a', '2dd8117a9c9c5efa', '30b51b35366d43f2', '318b95d9fa91ae7e', 'd71b4f03e38791e6'], 'CuraEngine 5.14.1': ['01b7e3df49ca27f1', '59b24d512c73aa24', '75ed67edd6b8a098', '78ae997ec1648c37', 'b9169de9aac4971d'], 'PancakeSlicer 0.6.2-dev': ['3a9c25f9200c1660'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['3a9c25f9200c1660'], 'PancakeSlicer 0.6.1-dev': ['7c51757ebda67041'], 'PancakeSlicer 0.6.0': ['7c51757ebda67041'], 'OrcaSlicer 2.5.4': ['e649d9370eb34c9c'], 'PrusaSlicer 2.9.8': ['9c9a6bbaf16ecf6c']} 

G-code hashes windows-latest plate 7: {'CuraEngine 5.14.1': ['249d41996d0cca55', '35c799cedc4a9087', '58dc27322859ba29', '6fefc4a8f55140cd', 'f795a51494a5ad37'], 'PancakeSlicer 0.6.2-dev': ['935c2055d41ab820'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['935c2055d41ab820'], 'PancakeSlicer 0.6.1-dev': ['782f4186e11a5f4f'], 'PancakeSlicer 0.6.0': ['782f4186e11a5f4f'], 'OrcaSlicer 2.5.4': ['d077ee5870db6007'], 'PrusaSlicer 2.9.8': ['f74ee47cd4d9c8dd'], 'Bambu Studio 02.09.02.65': ['086e355dbb013c1b', 'b92e916c325302fc', 'cfb4120245ee299e', 'dec89dba363ba05b', 'e1d592e451603ca7'], 'SuperSlicer 2.5.59.13': ['0fa2ce4564efd3f4', '23b05e3556ade3e5', '5821b9b3597410ef', '9f6b48539d4aa1e1', 'df572479f5da2d50']} 

999 of 999 slices are valid and pass the parity check.

