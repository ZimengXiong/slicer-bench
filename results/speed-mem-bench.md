Ratio is wall time over PancakeSlicer 0.6.2-dev on the same VM, above 1 is slower.
Each plate is the median over VMs, with the lowest and highest VM in brackets.

## Linux x64 (ubuntu-24.04)

| # | Slicer | Geomean ratio | P1 ratio | P2 ratio | P3 ratio | P4 ratio | P5 ratio | P6 ratio | P7 ratio | P8 ratio | P9 ratio | P1 median s | P2 median s | P3 median s | P4 median s | P5 median s | P6 median s | P7 median s | P8 median s | P9 median s | P1 peak MiB | P2 peak MiB | P3 peak MiB | P4 peak MiB | P5 peak MiB | P6 peak MiB | P7 peak MiB | P8 peak MiB | P9 peak MiB | Valid |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | PancakeSlicer 0.6.1-dev | 0.960 | 0.99 (0.83 to 1.05) | 0.87 (0.86 to 0.98) | 0.93 (0.87 to 0.96) | 0.96 (0.83 to 0.99) | 0.88 (0.82 to 0.89) | 0.97 (0.94 to 0.98) | 0.99 (0.95 to 1.04) | 1.02 (0.99 to 1.03) | 1.05 (1.02 to 1.08) | 2.75 | 1.87 | 3.95 | 3.89 | 5.85 | 5.25 | 11.92 | 7.19 | 0.40 | 154 | 150 | 227 | 212 | 282 | 299 | 419 | 359 | 76 | 45/45 |
| 2 | PancakeSlicer 0.6.2-dev | 1.000 | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 2.61 | 2.14 | 4.50 | 4.69 | 7.16 | 5.34 | 12.29 | 7.01 | 0.38 | 218 | 224 | 381 | 352 | 449 | 547 | 646 | 562 | 86 | 45/45 |
| 3 | PancakeSlicer 0.6.2-dev (low-mem) | 1.146 | 1.12 (0.94 to 1.30) | 1.15 (1.14 to 1.20) | 1.16 (1.13 to 1.28) | 1.15 (1.03 to 1.16) | 1.11 (1.05 to 1.11) | 1.18 (1.17 to 1.22) | 1.14 (1.14 to 1.15) | 1.17 (1.17 to 1.18) | 1.13 (1.11 to 1.13) | 2.82 | 2.57 | 5.41 | 4.83 | 7.54 | 6.26 | 14.06 | 8.24 | 0.43 | 168 | 180 | 292 | 279 | 339 | 413 | 483 | 443 | 70 | 45/45 |
| 4 | Gladius 0.3.0a | 1.989 | 1.68 (1.49 to 1.81) | 2.27 (2.16 to 2.35) | 2.15 (2.01 to 2.39) | 2.45 (2.04 to 2.75) | 1.32 (1.19 to 1.40) | 1.35 (1.21 to 1.36) | 2.00 (1.79 to 2.15) | 2.37 (2.20 to 2.38) | 2.88 (2.72 to 2.90) | 4.22 | 4.64 | 9.14 | 9.54 | 8.55 | 7.27 | 23.25 | 16.60 | 1.09 | 247 | 207 | 496 | 479 | 707 | 501 | 1299 | 1006 | 72 | 45/45 |
| 5 | OrcaSlicer 2.5.4 | 2.061 | 2.03 (1.80 to 2.16) | 1.92 (1.87 to 2.05) | 2.11 (2.00 to 2.15) | 2.09 (1.84 to 2.49) | 1.87 (1.74 to 1.89) | 2.12 (2.04 to 2.16) | 2.12 (1.98 to 2.16) | 2.23 (2.13 to 2.24) | 2.08 (2.05 to 2.16) | 5.09 | 4.00 | 9.50 | 8.62 | 12.49 | 11.35 | 24.51 | 15.63 | 0.78 | 736 | 677 | 1206 | 1183 | 1621 | 2149 | 2962 | 1958 | 177 | 45/45 |
| 6 | PancakeSlicer 0.5.15 | 2.243 | 2.28 (2.11 to 2.47) | 2.21 (2.07 to 2.24) | 2.20 (1.99 to 2.32) | 2.24 (1.88 to 2.26) | 2.03 (1.85 to 2.07) | 2.35 (2.19 to 2.41) | 2.28 (2.13 to 2.32) | 2.42 (2.26 to 2.44) | 2.21 (2.15 to 2.28) | 5.75 | 4.45 | 9.71 | 8.82 | 13.21 | 12.90 | 26.19 | 17.06 | 0.83 | 510 | 420 | 802 | 748 | 1204 | 1347 | 2170 | 1495 | 97 | 45/45 |
| 7 | Mica ff33da4 | 2.376 | 2.46 (2.21 to 2.55) | 2.21 (2.03 to 2.26) | 2.39 (2.25 to 2.46) | 2.40 (2.01 to 2.44) | 2.30 (2.11 to 2.31) | 2.30 (2.13 to 2.33) | 2.55 (2.39 to 2.62) | 2.55 (2.47 to 2.56) | 2.26 (2.22 to 2.28) | 6.14 | 4.35 | 10.46 | 9.40 | 15.10 | 12.29 | 29.39 | 17.91 | 0.85 | 426 | 371 | 661 | 645 | 832 | 826 | 1133 | 960 | 132 | 45/45 |
| 8 | Bambu Studio 02.09.02.65 | 2.567 | 2.62 (2.40 to 2.97) | 2.27 (2.04 to 2.32) | 2.48 (2.18 to 2.83) | 2.62 (2.22 to 2.71) | 2.30 (2.01 to 2.39) | 2.61 (2.25 to 2.67) | 2.66 (2.35 to 2.78) | 2.95 (2.73 to 2.96) | 2.66 (2.40 to 2.68) | 6.89 | 4.37 | 10.88 | 10.42 | 15.15 | 14.06 | 28.88 | 20.65 | 1.01 | 577 | 456 | 851 | 804 | 1255 | 1358 | 2228 | 1509 | 142 | 45/45 |
| 9 | CuraEngine 5.14.1 | 2.567 | 1.87 (1.62 to 1.96) | 1.65 (1.48 to 1.68) | 2.34 (2.08 to 2.43) | 2.79 (2.49 to 2.85) | 2.41 (2.12 to 2.49) | 2.22 (1.98 to 2.25) | 3.84 (3.46 to 4.12) | 6.30 (5.74 to 6.31) | 1.85 (1.68 to 1.87) | 4.43 | 3.16 | 10.25 | 11.68 | 15.84 | 11.99 | 42.58 | 44.13 | 0.71 | 225 | 199 | 389 | 398 | 481 | 516 | 834 | 627 | 64 | 45/45 |
| 10 | PrusaSlicer 2.9.8 | 2.610 | 2.65 (2.26 to 2.72) | 2.34 (2.10 to 2.38) | 2.53 (2.23 to 2.77) | 2.69 (2.36 to 2.74) | 2.46 (2.17 to 2.54) | 2.55 (2.23 to 2.57) | 2.64 (2.35 to 2.72) | 2.92 (2.69 to 2.95) | 2.76 (2.58 to 2.77) | 6.26 | 4.51 | 11.05 | 11.07 | 16.23 | 13.75 | 28.88 | 20.54 | 1.04 | 448 | 372 | 673 | 642 | 942 | 946 | 1791 | 1112 | 138 | 45/45 |
| 11 | SuperSlicer 2.5.59.13 | 2.965 | 3.52 (3.19 to 4.14) | 2.91 (2.56 to 3.17) | 3.22 (2.91 to 3.34) | 2.84 (2.34 to 2.90) | 2.79 (2.45 to 2.84) | 3.10 (2.79 to 3.22) | 3.06 (2.72 to 3.13) | 2.93 (2.66 to 2.97) | 2.44 (2.27 to 2.48) | 8.75 | 5.87 | 14.05 | 10.96 | 17.75 | 16.54 | 33.49 | 20.50 | 0.92 | 262 | 200 | 376 | 361 | 557 | 605 | 925 | 668 | 59 | 45/45 |

Plate 1 VM 2: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 1 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 15.6 GiB

Plate 1 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 1 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 1 VM 7: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 2 VM 1: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 2 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 15.6 GiB

Plate 2 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 2 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 2 VM 6: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 3 VM 1: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 3 VM 2: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 3 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 15.6 GiB

Plate 3 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 3 VM 6: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 4 VM 1: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 4 VM 2: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 4 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 4 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 4 VM 7: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 5 VM 1: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 5 VM 2: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 5 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 15.6 GiB

Plate 5 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 5 VM 7: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 6 VM 1: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 6 VM 2: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 6 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 15.6 GiB

Plate 6 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 6 VM 6: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 7 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 15.6 GiB

Plate 7 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 7 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 7 VM 6: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 7 VM 7: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 8 VM 1: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 8 VM 2: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 8 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 8 VM 6: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 8 VM 7: Intel(R) Xeon(R) 6973P-C, 4 cores, 15.6 GiB

Plate 9 VM 1: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 9 VM 2: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

Plate 9 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 15.6 GiB

Plate 9 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 15.6 GiB

Plate 9 VM 6: Intel(R) Xeon(R) 6975P-C, 4 cores, 15.3 GiB

## macOS arm64 (macos-15)

| # | Slicer | Geomean ratio | P1 ratio | P2 ratio | P3 ratio | P4 ratio | P5 ratio | P6 ratio | P7 ratio | P8 ratio | P9 ratio | P1 median s | P2 median s | P3 median s | P4 median s | P5 median s | P6 median s | P7 median s | P8 median s | P9 median s | P1 peak MiB | P2 peak MiB | P3 peak MiB | P4 peak MiB | P5 peak MiB | P6 peak MiB | P7 peak MiB | P8 peak MiB | P9 peak MiB | Valid |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | PancakeSlicer 0.6.1-dev | 0.972 | 0.89 (0.80 to 1.41) | 0.96 (0.59 to 1.11) | 0.94 (0.92 to 0.99) | 0.95 (0.89 to 0.98) | 0.90 (0.82 to 1.08) | 0.95 (0.84 to 1.02) | 1.01 (0.81 to 1.26) | 1.03 (1.02 to 1.14) | 1.11 (0.92 to 1.25) | 2.95 | 2.20 | 3.74 | 4.29 | 5.88 | 6.24 | 9.95 | 7.10 | 0.75 | 191 | 175 | 278 | 254 | 348 | 360 | 530 | 457 | 79 | 36/36 |
| 2 | PancakeSlicer 0.6.2-dev | 1.000 | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 2.66 | 2.43 | 3.87 | 4.57 | 6.74 | 7.00 | 9.75 | 6.72 | 0.62 | 258 | 238 | 408 | 392 | 534 | 614 | 798 | 680 | 92 | 36/36 |
| 3 | PancakeSlicer 0.6.2-dev (low-mem) | 1.128 | 1.25 (0.95 to 1.37) | 1.16 (1.09 to 1.20) | 1.33 (1.22 to 1.48) | 1.23 (1.05 to 1.37) | 1.16 (0.99 to 1.23) | 1.07 (1.01 to 1.30) | 1.05 (1.03 to 1.29) | 1.19 (1.10 to 1.23) | 0.81 (0.68 to 0.87) | 3.37 | 2.78 | 5.42 | 5.35 | 7.24 | 7.25 | 10.19 | 7.91 | 0.50 | 195 | 193 | 320 | 299 | 382 | 462 | 543 | 509 | 76 | 36/36 |
| 4 | OrcaSlicer 2.5.4 | 2.205 | 2.23 (2.14 to 2.69) | 2.09 (1.40 to 2.51) | 2.29 (2.17 to 2.57) | 2.27 (1.91 to 2.58) | 1.95 (1.75 to 2.03) | 2.12 (1.84 to 2.29) | 2.45 (2.26 to 2.57) | 2.61 (2.40 to 2.77) | 1.92 (1.84 to 2.36) | 5.89 | 4.82 | 8.87 | 9.88 | 12.61 | 13.79 | 23.36 | 17.34 | 1.33 | 877 | 820 | 1375 | 1143 | 1797 | 2355 | 2829 | 2495 | 154 | 36/36 |
| 5 | Mica ff33da4 | 2.386 | 2.37 (2.02 to 2.77) | 2.35 (1.50 to 2.53) | 2.71 (2.57 to 3.20) | 2.28 (2.11 to 2.62) | 2.41 (2.12 to 2.70) | 2.22 (2.04 to 2.88) | 2.78 (2.68 to 2.85) | 2.75 (2.43 to 3.78) | 1.79 (1.60 to 2.00) | 6.75 | 5.47 | 11.26 | 10.41 | 15.99 | 15.10 | 26.95 | 20.06 | 1.19 | 390 | 319 | 591 | 560 | 720 | 714 | 961 | 882 | 133 | 36/36 |
| 6 | PancakeSlicer 0.5.15 | 2.419 | 2.38 (2.05 to 3.05) | 2.24 (1.60 to 2.69) | 2.41 (2.32 to 2.69) | 2.60 (2.16 to 2.77) | 2.25 (2.21 to 2.42) | 2.32 (2.12 to 2.58) | 2.62 (2.32 to 3.11) | 2.81 (2.69 to 2.97) | 2.21 (2.09 to 2.61) | 6.43 | 5.31 | 8.98 | 11.07 | 15.04 | 15.36 | 26.02 | 19.16 | 1.51 | 565 | 457 | 844 | 790 | 1274 | 1412 | 2319 | 1569 | 102 | 36/36 |
| 7 | CuraEngine 5.14.1 | 2.743 | 1.88 (1.68 to 2.09) | 1.66 (1.15 to 2.23) | 2.96 (2.49 to 3.83) | 2.92 (2.28 to 3.31) | 2.88 (2.47 to 3.14) | 2.22 (1.81 to 2.67) | 4.91 (4.33 to 5.09) | 7.37 (6.27 to 10.11) | 1.41 (1.27 to 1.77) | 5.28 | 3.88 | 11.81 | 12.06 | 18.65 | 13.81 | 46.45 | 52.67 | 0.98 | 209 | 195 | 402 | 401 | 484 | 537 | 866 | 642 | 57 | 36/36 |
| 8 | Bambu Studio 02.09.02.65 | 2.851 | 3.17 (2.27 to 4.30) | 2.74 (1.93 to 3.29) | 2.86 (2.61 to 3.69) | 2.52 (1.91 to 3.44) | 2.60 (2.43 to 2.81) | 2.76 (2.29 to 2.84) | 3.23 (2.79 to 3.38) | 3.12 (3.05 to 3.40) | 2.76 (2.24 to 3.37) | 8.93 | 6.68 | 11.05 | 10.51 | 17.50 | 17.50 | 29.83 | 20.90 | 1.93 | 731 | 594 | 989 | 980 | 1425 | 1579 | 2410 | 1756 | 162 | 36/36 |
| 9 | PrusaSlicer 2.9.8 | 2.865 | 3.17 (2.95 to 3.57) | 2.67 (2.18 to 3.19) | 3.45 (3.17 to 3.75) | 3.05 (2.11 to 3.41) | 2.75 (2.53 to 2.93) | 2.57 (2.27 to 2.86) | 3.03 (2.69 to 3.96) | 3.20 (3.14 to 3.41) | 2.13 (1.90 to 2.53) | 8.81 | 7.00 | 13.40 | 12.38 | 17.40 | 16.13 | 31.93 | 21.57 | 1.44 | 521 | 460 | 732 | 718 | 1073 | 1084 | 1935 | 1217 | 111 | 36/36 |
| 10 | SuperSlicer 2.5.59.13 | 2.874 | 3.39 (3.05 to 4.17) | 3.09 (1.84 to 3.44) | 3.20 (3.07 to 3.25) | 2.96 (2.08 to 3.32) | 2.84 (2.47 to 3.02) | 2.64 (2.49 to 3.15) | 2.91 (2.72 to 3.19) | 2.88 (2.57 to 3.21) | 2.15 (1.78 to 2.55) | 9.54 | 6.46 | 12.21 | 11.10 | 18.27 | 17.61 | 27.34 | 19.03 | 1.39 | 399 | 254 | 475 | 460 | 778 | 784 | 1176 | 899 | 63 | 36/36 |
| 11 | MacSlice 6185076 | 5.081 | 6.17 (5.45 to 6.93) | 5.88 (4.20 to 6.24) | 5.16 (4.66 to 5.46) | 6.00 (4.56 to 6.35) | 5.66 (5.20 to 6.21) | 6.45 (5.15 to 7.41) | 6.18 (5.68 to 6.39) | 7.40 (6.67 to 10.91) | 1.21 (1.13 to 1.78) | 17.58 | 14.36 | 19.92 | 25.00 | 38.01 | 40.69 | 58.99 | 56.43 | 0.85 | 523 | 534 | 849 | 776 | 1222 | 1347 | 2101 | 1381 | 63 | 36/36 |

Plate 1 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 1 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 1 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 1 VM 5: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 2 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 2 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 2 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 2 VM 5: Apple M1 (Virtual), 3 cores, 7.0 GiB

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

Plate 5 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 5 VM 5: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 6 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 6 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 6 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 6 VM 5: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 7 VM 2: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 7 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 7 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 7 VM 5: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 8 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 8 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 8 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 8 VM 5: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 9 VM 1: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 9 VM 3: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 9 VM 4: Apple M1 (Virtual), 3 cores, 7.0 GiB

Plate 9 VM 5: Apple M1 (Virtual), 3 cores, 7.0 GiB

## Windows x64 (windows-latest)

| # | Slicer | Geomean ratio | P1 ratio | P2 ratio | P3 ratio | P4 ratio | P5 ratio | P6 ratio | P7 ratio | P8 ratio | P9 ratio | P1 median s | P2 median s | P3 median s | P4 median s | P5 median s | P6 median s | P7 median s | P8 median s | P9 median s | P1 peak MiB | P2 peak MiB | P3 peak MiB | P4 peak MiB | P5 peak MiB | P6 peak MiB | P7 peak MiB | P8 peak MiB | P9 peak MiB | Valid |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | PancakeSlicer 0.6.2-dev | 1.000 | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 1.00 (1.00 to 1.00) | 2.68 | 2.67 | 5.34 | 4.68 | 8.20 | 6.40 | 12.99 | 9.20 | 0.50 | 250 | 233 | 392 | 360 | 495 | 578 | 741 | 627 | 86 | 45/45 |
| 2 | PancakeSlicer 0.6.2-dev (low-mem) | 1.149 | 1.14 (1.12 to 1.33) | 1.16 (1.09 to 1.20) | 1.12 (1.08 to 1.14) | 1.15 (1.13 to 1.22) | 1.09 (0.77 to 1.29) | 1.25 (1.18 to 1.28) | 1.13 (1.12 to 1.15) | 1.18 (1.15 to 1.20) | 1.11 (1.09 to 1.21) | 3.07 | 2.91 | 6.10 | 5.54 | 8.57 | 7.97 | 14.80 | 10.67 | 0.56 | 172 | 184 | 293 | 277 | 350 | 424 | 502 | 466 | 72 | 45/45 |
| 3 | PancakeSlicer 0.6.1-dev | 1.263 | 1.37 (1.34 to 1.40) | 1.17 (0.98 to 1.18) | 1.20 (1.17 to 1.26) | 1.29 (1.25 to 1.31) | 1.11 (0.81 to 1.16) | 1.24 (1.23 to 1.24) | 1.26 (1.24 to 1.38) | 1.33 (1.23 to 1.48) | 1.41 (1.10 to 1.64) | 3.67 | 2.63 | 6.67 | 6.04 | 9.05 | 7.96 | 16.41 | 13.19 | 0.73 | 171 | 169 | 254 | 240 | 314 | 350 | 492 | 401 | 72 | 45/45 |
| 4 | OrcaSlicer 2.5.4 | 1.996 | 2.14 (2.08 to 2.60) | 1.84 (1.59 to 1.86) | 1.86 (1.81 to 1.97) | 2.05 (2.02 to 2.07) | 1.75 (1.27 to 2.07) | 2.08 (2.06 to 2.36) | 2.03 (2.01 to 2.14) | 2.19 (2.02 to 2.29) | 2.06 (1.59 to 2.10) | 5.57 | 4.25 | 9.92 | 9.71 | 14.17 | 13.18 | 26.09 | 20.36 | 1.03 | 637 | 506 | 955 | 941 | 1428 | 1893 | 2868 | 2123 | 112 | 45/45 |
| 5 | PancakeSlicer 0.5.15 | 2.284 | 2.44 (2.38 to 2.52) | 2.21 (1.96 to 2.29) | 2.09 (2.03 to 2.21) | 2.28 (2.27 to 2.32) | 1.98 (1.44 to 2.11) | 2.40 (2.30 to 2.63) | 2.31 (2.21 to 2.45) | 2.47 (2.28 to 3.02) | 2.44 (1.92 to 2.49) | 6.39 | 5.23 | 11.19 | 10.61 | 16.03 | 15.01 | 29.36 | 26.87 | 1.24 | 507 | 411 | 782 | 729 | 1183 | 1316 | 2135 | 1468 | 92 | 45/45 |
| 6 | Bambu Studio 02.09.02.65 | 2.630 | 2.78 (2.72 to 2.85) | 2.37 (2.08 to 2.41) | 2.46 (2.39 to 2.72) | 2.72 (2.66 to 2.85) | 2.32 (1.69 to 2.98) | 2.74 (2.69 to 3.11) | 2.71 (2.71 to 2.81) | 2.91 (2.76 to 3.14) | 2.72 (2.11 to 2.80) | 7.27 | 5.55 | 13.22 | 12.75 | 18.84 | 17.23 | 36.45 | 27.09 | 1.39 | 480 | 373 | 729 | 692 | 1127 | 1206 | 1995 | 1355 | 97 | 45/45 |
| 7 | PrusaSlicer 2.9.8 | 2.706 | 2.89 (2.83 to 3.03) | 2.49 (2.23 to 2.53) | 2.52 (2.40 to 2.72) | 2.77 (2.69 to 2.89) | 2.45 (1.75 to 3.00) | 2.75 (2.62 to 3.52) | 2.79 (2.73 to 2.91) | 3.05 (2.86 to 3.57) | 2.69 (2.10 to 2.83) | 7.60 | 5.95 | 13.49 | 13.28 | 19.49 | 17.60 | 35.55 | 30.81 | 1.41 | 382 | 345 | 563 | 555 | 995 | 982 | 1554 | 1104 | 91 | 45/45 |
| 8 | CuraEngine 5.14.1 | 2.942 | 2.43 (2.40 to 2.63) | 2.17 (1.85 to 2.22) | 2.59 (2.50 to 2.77) | 3.18 (3.09 to 3.30) | 2.65 (2.46 to 2.84) | 2.63 (2.55 to 2.97) | 4.34 (4.25 to 4.58) | 6.59 (6.22 to 7.41) | 1.91 (1.55 to 2.18) | 6.50 | 4.93 | 13.91 | 14.74 | 21.59 | 16.87 | 58.27 | 68.22 | 1.08 | 144 | 136 | 254 | 259 | 324 | 333 | 544 | 424 | 45 | 45/45 |
| 9 | SuperSlicer 2.5.59.13 | 3.655 | 4.87 (4.83 to 4.99) | 3.64 (3.09 to 3.76) | 3.84 (3.71 to 4.12) | 3.41 (3.35 to 3.44) | 3.21 (2.64 to 3.47) | 4.17 (4.05 to 5.29) | 3.90 (3.76 to 3.99) | 3.70 (3.38 to 4.50) | 2.60 (2.04 to 2.69) | 13.26 | 8.24 | 20.98 | 16.03 | 26.30 | 27.27 | 50.60 | 38.80 | 1.35 | 258 | 187 | 372 | 380 | 561 | 690 | 1084 | 766 | 52 | 45/45 |

Plate 1 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 1 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 1 VM 3: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 1 VM 4: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 1 VM 5: INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16.0 GiB

Plate 2 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 2 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 2 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 2 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 16.0 GiB

Plate 2 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 3: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 4: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 3 VM 5: INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16.0 GiB

Plate 4 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 4 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 4 VM 3: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 4 VM 4: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 4 VM 5: INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16.0 GiB

Plate 5 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 5 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 5 VM 3: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 5 VM 4: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 5 VM 5: INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16.0 GiB

Plate 6 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 3: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 4: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 6 VM 5: INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16.0 GiB

Plate 7 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 7 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 7 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 7 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 16.0 GiB

Plate 7 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 16.0 GiB

Plate 8 VM 1: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 8 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 8 VM 3: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 8 VM 4: AMD EPYC 7763 64-Core Processor, 4 cores, 16.0 GiB

Plate 8 VM 5: AMD EPYC 7763 64-Core Processor, 4 cores, 16.0 GiB

Plate 9 VM 1: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 9 VM 2: AMD EPYC 9V74 80-Core Processor, 4 cores, 16.0 GiB

Plate 9 VM 3: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 9 VM 4: AMD EPYC 9V45 96-Core Processor, 4 cores, 16.0 GiB

Plate 9 VM 5: INTEL(R) XEON(R) PLATINUM 8573C, 4 cores, 16.0 GiB

G-code hashes ubuntu-24.04 plate 1: {'PancakeSlicer 0.6.1-dev': ['949df8ff45aa4e29'], 'PancakeSlicer 0.5.15': ['949df8ff45aa4e29'], 'OrcaSlicer 2.5.4': ['d04b6cc0ffdfe5eb'], 'PrusaSlicer 2.9.8': ['a8e1db35a076557c'], 'Bambu Studio 02.09.02.65': ['b3be6722c1d117ad'], 'SuperSlicer 2.5.59.13': ['64db091c68ec8e41', '967c0e62c226da27', 'dcc65261ea4fa004', 'dd48319449ded05b', 'f7ccdbd332b1b37a'], 'CuraEngine 5.14.1': ['2312e46c5ffa5758', '2d0ca05ef01db73d', '9a74dcd9c03460be', 'a90c5d06864dbe71', 'e02910d359293d12'], 'Mica ff33da4': ['ab019eb625869707'], 'Gladius 0.3.0a': ['ed1f864f5c125437'], 'PancakeSlicer 0.6.2-dev': ['03a6f377b604e2b9'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['03a6f377b604e2b9']} 

G-code hashes ubuntu-24.04 plate 2: {'PancakeSlicer 0.6.2-dev': ['4fe1729e90d73238'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['4fe1729e90d73238'], 'PancakeSlicer 0.6.1-dev': ['382fd79ac796dd3e'], 'PancakeSlicer 0.5.15': ['382fd79ac796dd3e'], 'OrcaSlicer 2.5.4': ['019fb0642aeca425'], 'PrusaSlicer 2.9.8': ['c06e1e0e0202cdcb'], 'Bambu Studio 02.09.02.65': ['20ad9a22cd5b002c'], 'SuperSlicer 2.5.59.13': ['1ecfb209e87e67c1', '3644760209093b05', '6827c2e7fa6d86a3', '79bd6aebeb7290bb', 'eba2e0c2bd55a4a7'], 'CuraEngine 5.14.1': ['1297f267c2563993', '1b6efc618c1dfd73', '33b9c4d25df1a638', '4b3eab560a5e09ed', 'a8538db4cdf28e00'], 'Mica ff33da4': ['241d810cfe5549ba'], 'Gladius 0.3.0a': ['bc6a0150b2217e63']} 

G-code hashes ubuntu-24.04 plate 3: {'PancakeSlicer 0.5.15': ['99967bf4e6375419'], 'OrcaSlicer 2.5.4': ['553acabcd6008ab7'], 'PrusaSlicer 2.9.8': ['27457e525e24e92f'], 'Bambu Studio 02.09.02.65': ['6ddacb6a5c67bd87', '931318fb74b34067', 'a02ff12a74e90676', 'c6a2bfaa04f611cf', 'd9509f052a3391b4'], 'SuperSlicer 2.5.59.13': ['18562dc8bdf8c76d', '2e80408a3d6565fe', '8931e5857d49445c', '96ead82cf2477cd1', 'da4476caa61b1d48'], 'CuraEngine 5.14.1': ['1b34b9aea1d62f84', '20c98e5e20e75751', '389acf1340aa9798', 'c795dfcd486d1b16', 'f3c998558bc2c6b8'], 'Mica ff33da4': ['f99a4da7d60ba019'], 'Gladius 0.3.0a': ['7560267da7e534c3'], 'PancakeSlicer 0.6.2-dev': ['af9d728f0a562a47'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['af9d728f0a562a47'], 'PancakeSlicer 0.6.1-dev': ['99967bf4e6375419']} 

G-code hashes ubuntu-24.04 plate 4: {'Bambu Studio 02.09.02.65': ['06a1f8e67dad226d', '101e20a58759f14d', '863aa7b23fec38aa', 'adf47619b9c7c0f9', 'efb4d36c7c828106'], 'SuperSlicer 2.5.59.13': ['4efdcbf27a2bc847', '7abbfdffd83f4471', '9db3409184b9db6c', 'ae591033568b3ed9', 'd4b1ee7d9a7f757c'], 'CuraEngine 5.14.1': ['06de5cacb0b7e526', '1fa4aaf447afb354', '291422d197f969b9', '629c1f9943f9cb5a', 'e8513047f5596d27'], 'Mica ff33da4': ['7ff6ccd5b700add3'], 'Gladius 0.3.0a': ['685901f45992f482'], 'PancakeSlicer 0.6.2-dev': ['884dd910130893b8'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['884dd910130893b8'], 'PancakeSlicer 0.6.1-dev': ['a9054d4b8be64cae'], 'PancakeSlicer 0.5.15': ['a9054d4b8be64cae'], 'OrcaSlicer 2.5.4': ['562d04b33492f344'], 'PrusaSlicer 2.9.8': ['4bb61af82ea21080']} 

G-code hashes ubuntu-24.04 plate 5: {'Mica ff33da4': ['d9f8e814aab75968'], 'Gladius 0.3.0a': ['7f12787d6b89e39d'], 'PancakeSlicer 0.6.2-dev': ['cfc57688064565e5'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['cfc57688064565e5'], 'PancakeSlicer 0.6.1-dev': ['1ec120a47975cbfa'], 'PancakeSlicer 0.5.15': ['1ec120a47975cbfa'], 'OrcaSlicer 2.5.4': ['1d5fa0178a138136'], 'PrusaSlicer 2.9.8': ['19e4b92992e2247c'], 'Bambu Studio 02.09.02.65': ['36851283a3f4a515', '7f8e5235cc663987'], 'SuperSlicer 2.5.59.13': ['1ab9d838cff7ae31', '377ededae943f871', '7537bce1e3992f07', '7afe86308076a8cf', 'a161fddcd8d0ebc5'], 'CuraEngine 5.14.1': ['07bc35c43aa0dd3e', '1c4644253bc51917', '85a60618f10cd104', 'a4474d1d646e65cd', 'daec478dc5e983d8']} 

G-code hashes ubuntu-24.04 plate 6: {'PancakeSlicer 0.6.2-dev (low-mem)': ['29652df4729b36fc'], 'PancakeSlicer 0.6.1-dev': ['3466d059a06e03ec'], 'PancakeSlicer 0.5.15': ['3466d059a06e03ec'], 'OrcaSlicer 2.5.4': ['9393e011db663947'], 'PrusaSlicer 2.9.8': ['85f2279a39b7e62c'], 'Bambu Studio 02.09.02.65': ['c4aa07090c508d02'], 'SuperSlicer 2.5.59.13': ['221bf5f20d29c9be', '4b250ba3c9c9e4e8', '8b6db57707d51727', '8d15ed88b04ec897', 'b7dde8550298e91c'], 'CuraEngine 5.14.1': ['0cfd487b456e14b5', '13c2d5a6c0e0c0d2', '2add570791fe85f6', '8ac3a8bba8e91d1a', 'ba844e925d536f9e'], 'Mica ff33da4': ['3c797969c9c3e414'], 'Gladius 0.3.0a': ['1042bf38097df3ee'], 'PancakeSlicer 0.6.2-dev': ['29652df4729b36fc']} 

G-code hashes ubuntu-24.04 plate 7: {'PancakeSlicer 0.5.15': ['2d0d064d351f6757'], 'OrcaSlicer 2.5.4': ['6a498021b37d8876'], 'PrusaSlicer 2.9.8': ['986b111c21e9a8bc'], 'Bambu Studio 02.09.02.65': ['71f497ffe65ac3f6', '7468b9dc56914562', '74c609cdf8e9d884', 'ae7a0d2196a99710', 'da1f36ce53a6bdce'], 'SuperSlicer 2.5.59.13': ['0f13d2cfd2c9916d', '641929a8d0d5b728', '6843cdd8d3877f0f', '6de7ac9540c5cc38', 'e575ef7c1e6ad953'], 'CuraEngine 5.14.1': ['2864677ad04c0d14', '5568ce9f6446c47e', '922ef90f84e5d8dc', 'b3aa2b01e1b24e66', 'f8d4dc3c9544ef54'], 'Mica ff33da4': ['7dfb592c4775a18d'], 'Gladius 0.3.0a': ['005fa08c67d0433d'], 'PancakeSlicer 0.6.2-dev': ['10387c1dc17043cf'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['10387c1dc17043cf'], 'PancakeSlicer 0.6.1-dev': ['2d0d064d351f6757']} 

G-code hashes ubuntu-24.04 plate 8: {'SuperSlicer 2.5.59.13': ['0e6fc1fd160d3a04', '4ad49378cbd98c99', '7b41378f25242185', 'b9fe169175a0b427', 'fc280ee871e363f7'], 'CuraEngine 5.14.1': ['9fbe095b0558be20', 'a54d1a2fb9491570', 'bf668a7d6068baf3', 'c0001ae1e475a899', 'fc9e26b3b08f45ed'], 'Mica ff33da4': ['181e0c1ceab86466'], 'Gladius 0.3.0a': ['950a94382862c99b'], 'PancakeSlicer 0.6.2-dev': ['1bb18b86e221f6c4'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['1bb18b86e221f6c4'], 'PancakeSlicer 0.6.1-dev': ['71d62e6a06eb0945'], 'PancakeSlicer 0.5.15': ['71d62e6a06eb0945'], 'OrcaSlicer 2.5.4': ['a0b9865dc49ca2a8'], 'PrusaSlicer 2.9.8': ['ea2ca9a522149d94'], 'Bambu Studio 02.09.02.65': ['4201898623e126ee', '68a9075b1b09f094', '7e0490c886d72460', 'b37f75acfb1ab462', 'ce0465390608238c']} 

G-code hashes ubuntu-24.04 plate 9: {'Gladius 0.3.0a': ['589471e2d606f315'], 'PancakeSlicer 0.6.2-dev': ['413885eba0f4c11b'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['413885eba0f4c11b'], 'PancakeSlicer 0.6.1-dev': ['6fb76888ea537512'], 'PancakeSlicer 0.5.15': ['6fb76888ea537512'], 'OrcaSlicer 2.5.4': ['26afe94d17bfbd72'], 'PrusaSlicer 2.9.8': ['761542d88f8ee7e1'], 'Bambu Studio 02.09.02.65': ['7116e5aafa045406', 'b560dad82b52d056'], 'SuperSlicer 2.5.59.13': ['196a81043d1f8f83', '5f8601c96959678f', '6d0d5355f8a59dcf', 'b0605853d21d870a', 'eefda0048dd3b654'], 'CuraEngine 5.14.1': ['12e842eae7025a26', '6dfb09d163986828', 'c9e92fbe48aeb35d', 'd19bf6e1536b39e0', 'ddbc245c4721cdb7'], 'Mica ff33da4': ['b66081188966a170']} 

G-code hashes macos-15 plate 1: {'CuraEngine 5.14.1': ['3d5a11cdd9d1d945', '7f2678b413a837a7', '8735fda55eacfa17', '9835103da74ef32d'], 'Mica ff33da4': ['ab019eb625869707'], 'MacSlice 6185076': ['0f6bfa898d5a6bc9'], 'PancakeSlicer 0.6.2-dev': ['4916725789ded462'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['4916725789ded462'], 'PancakeSlicer 0.6.1-dev': ['9137ad7b96bda274'], 'PancakeSlicer 0.5.15': ['9137ad7b96bda274'], 'OrcaSlicer 2.5.4': ['d8b0743b868c9dff'], 'PrusaSlicer 2.9.8': ['75b1b65901a3a039'], 'Bambu Studio 02.09.02.65': ['67079c9bfb0c8617'], 'SuperSlicer 2.5.59.13': ['0c7fc6534d6c03e4', '9fc1f7f50e028a9e', 'aee4332c97dda39d', 'bfe52a0d1f99ece5']} 

G-code hashes macos-15 plate 2: {'PancakeSlicer 0.6.2-dev': ['bc8ff1e8f3408ee8'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['bc8ff1e8f3408ee8'], 'PancakeSlicer 0.6.1-dev': ['09640a54767dd07b'], 'PancakeSlicer 0.5.15': ['09640a54767dd07b'], 'OrcaSlicer 2.5.4': ['0d66b70e510ae49b'], 'PrusaSlicer 2.9.8': ['a4989436181358f4'], 'Bambu Studio 02.09.02.65': ['4d40623c0ea56e2b'], 'SuperSlicer 2.5.59.13': ['02eb3ce517cdcb92', 'a7910083a322dcab', 'aa7691307255d68d', 'c6803b85c66565be'], 'CuraEngine 5.14.1': ['09d380c4b5a66371', '57a0dbb5f7fe790e', 'a22745621e014a2d', 'be539d3a2b357df2'], 'Mica ff33da4': ['241d810cfe5549ba'], 'MacSlice 6185076': ['3435f621a10067a4']} 

G-code hashes macos-15 plate 3: {'PancakeSlicer 0.5.15': ['b1410e3793346c34'], 'OrcaSlicer 2.5.4': ['1b90ec7461d89223'], 'PrusaSlicer 2.9.8': ['0ce31715432ef333'], 'Bambu Studio 02.09.02.65': ['1cf9ae52192d341a', '3315e55f2231cf52', 'ecee2cc8c6f68fe4'], 'SuperSlicer 2.5.59.13': ['989f65fabdaf01e3', 'a4257529686dbca5', 'b9df5e7aeea64001', 'd92c3aa646e10184'], 'CuraEngine 5.14.1': ['53d64d89adc7dd45', '5a4e465b310d3cb0', '5f856fc6b5676703', '99fbadaee65f4be1'], 'Mica ff33da4': ['f99a4da7d60ba019'], 'MacSlice 6185076': ['37ae9c64adae682a'], 'PancakeSlicer 0.6.2-dev': ['eff6a8a9b336eab1'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['eff6a8a9b336eab1'], 'PancakeSlicer 0.6.1-dev': ['b1410e3793346c34']} 

G-code hashes macos-15 plate 4: {'Bambu Studio 02.09.02.65': ['4936237fe2140b59', '4f8cc5a9ef9cbc42', '5301910d3a9a72ce', '79f4a924a44eb566'], 'SuperSlicer 2.5.59.13': ['4c656660b2a03eaa', '4cf343d4b17a753e', '948f8d4ee87417e9', 'ae10d22fd80261a6'], 'CuraEngine 5.14.1': ['5cfda01cdcabe4ac', '6c986597b7053908', '6e36496613c365b6', '916aa0d54e4854cb'], 'Mica ff33da4': ['7ff6ccd5b700add3'], 'MacSlice 6185076': ['fa7a6f0faf349d40'], 'PancakeSlicer 0.6.2-dev': ['494fa28c64abf089'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['494fa28c64abf089'], 'PancakeSlicer 0.6.1-dev': ['c55256d93d0841dc'], 'PancakeSlicer 0.5.15': ['c55256d93d0841dc'], 'OrcaSlicer 2.5.4': ['0d0884af742ee0c1'], 'PrusaSlicer 2.9.8': ['7e7e6c4b6372a118']} 

G-code hashes macos-15 plate 5: {'Mica ff33da4': ['d9f8e814aab75968'], 'MacSlice 6185076': ['03bcf68b01de7683'], 'PancakeSlicer 0.6.2-dev': ['f70f192630057e56'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['f70f192630057e56'], 'PancakeSlicer 0.6.1-dev': ['07c5d6b38c72b178'], 'PancakeSlicer 0.5.15': ['07c5d6b38c72b178'], 'OrcaSlicer 2.5.4': ['8f43ecd34fb05d8b'], 'PrusaSlicer 2.9.8': ['c4a1ab1640738f93'], 'Bambu Studio 02.09.02.65': ['076d5b50aa9819bb', 'ed69f7b01ac0bb84'], 'SuperSlicer 2.5.59.13': ['6b0ed05f371115d0', '8341b0341f0797c1', '92ecbdb9ebecc4ad', 'b5f7b12c9e665d47'], 'CuraEngine 5.14.1': ['2f1eddb4120dbf80', '495c31d2e8f0dfb9', '8bbfffb607929c41', 'c16e669f94e0ce89']} 

G-code hashes macos-15 plate 6: {'PancakeSlicer 0.6.2-dev (low-mem)': ['4e10d5944b775c4f'], 'PancakeSlicer 0.6.1-dev': ['f6f469df19308090'], 'PancakeSlicer 0.5.15': ['f6f469df19308090'], 'OrcaSlicer 2.5.4': ['7bb60da0c4418f3d'], 'PrusaSlicer 2.9.8': ['d4952a4378fa5715'], 'Bambu Studio 02.09.02.65': ['4811f6528c1b69e3', '70fc124e4e6f4cde'], 'SuperSlicer 2.5.59.13': ['20c09984c4691bb4', '99ed8bae82aa37a2', 'b40cbbd0e85c162f', 'f44a265f2aefff91'], 'CuraEngine 5.14.1': ['612366d46391579b', '886d8e839ab75f62', 'c823be4d3e370c06', 'fd9e7434951d7c11'], 'Mica ff33da4': ['3c797969c9c3e414'], 'MacSlice 6185076': ['745bbb23f205cbb1'], 'PancakeSlicer 0.6.2-dev': ['4e10d5944b775c4f']} 

G-code hashes macos-15 plate 7: {'Mica ff33da4': ['7dfb592c4775a18d'], 'MacSlice 6185076': ['a32ba37f1736b78a'], 'PancakeSlicer 0.6.2-dev': ['228930c5b09d0840'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['228930c5b09d0840'], 'PancakeSlicer 0.6.1-dev': ['7aa0020e17459527'], 'PancakeSlicer 0.5.15': ['7aa0020e17459527'], 'OrcaSlicer 2.5.4': ['e137759634255472'], 'PrusaSlicer 2.9.8': ['2704d1156d651238'], 'Bambu Studio 02.09.02.65': ['77c7bfe6213a995f', '9e23ae120a8b7a97', 'ebd4edeefe383467'], 'SuperSlicer 2.5.59.13': ['2196a9ecedd07c41', '4969300d75204bd2', '76d506fbf913053c', 'd83ffa1f00d82475'], 'CuraEngine 5.14.1': ['7594c5b7771583d3', '84f8ac54fe10253e', '9c20ac18b94b53ef', 'be1488aeb258e60d']} 

G-code hashes macos-15 plate 8: {'SuperSlicer 2.5.59.13': ['107807c6a744d2b5', '5ff1a6d7180754f0', '7f9cd67a359549f2', 'dbfdd49646333ad4'], 'CuraEngine 5.14.1': ['3ebca6964f7e4956', 'bd809e1b319db364', 'c4c005dc5e4ed501', 'd803bc188f4b6063'], 'Mica ff33da4': ['181e0c1ceab86466'], 'MacSlice 6185076': ['5f7c46a90ec7ee21'], 'PancakeSlicer 0.6.2-dev': ['1f08678598d7de58'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['1f08678598d7de58'], 'PancakeSlicer 0.6.1-dev': ['b2c5ae5448a97586'], 'PancakeSlicer 0.5.15': ['b2c5ae5448a97586'], 'OrcaSlicer 2.5.4': ['bad3f46921d68f0a'], 'PrusaSlicer 2.9.8': ['36a93ec5e03e9ed3'], 'Bambu Studio 02.09.02.65': ['7a5e334230fdda4d', '878ea69ee5c0bc04', '8f02035719461ac7', 'e93be645de62e5f9']} 

G-code hashes macos-15 plate 9: {'MacSlice 6185076': ['90dc93db6affa954'], 'PancakeSlicer 0.6.2-dev': ['6fb3e4abd03ccb06'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['6fb3e4abd03ccb06'], 'PancakeSlicer 0.6.1-dev': ['b2764ee9907a1291'], 'PancakeSlicer 0.5.15': ['b2764ee9907a1291'], 'OrcaSlicer 2.5.4': ['36402367ccf17087'], 'PrusaSlicer 2.9.8': ['f54f43a5906cca3e'], 'Bambu Studio 02.09.02.65': ['12fefeb156c5a25d', 'dafb1fbe94af6622'], 'SuperSlicer 2.5.59.13': ['25de7aa4ae28023b', '54f9f96b72201e03', '648306f75619989f', '9555536cd8e638ea'], 'CuraEngine 5.14.1': ['16f0653d5f755019', '36401bbf20c49ffa', '468a9efe528af6c6', 'e34c650a80c37caf'], 'Mica ff33da4': ['b66081188966a170']} 

G-code hashes windows-latest plate 1: {'PrusaSlicer 2.9.8': ['c6ecb142fcd414c6'], 'Bambu Studio 02.09.02.65': ['13b00cce4c50bd38'], 'SuperSlicer 2.5.59.13': ['7ef2f0e2877589f1', '8842ad4d292406b0', 'b18e484f0f9e4f05', 'b5837ddab98a8756', 'eb05a03ee92d2ac8'], 'CuraEngine 5.14.1': ['2cae005a16b43915', '50507d8a9ecfd94b', '61b5c10279d16f9b', 'd9ce252d1cab7e58', 'faf585aed965b1a1'], 'PancakeSlicer 0.6.2-dev': ['46523f4554f028f2'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['46523f4554f028f2'], 'PancakeSlicer 0.6.1-dev': ['f9e748500c0d83f3'], 'PancakeSlicer 0.5.15': ['f9e748500c0d83f3'], 'OrcaSlicer 2.5.4': ['c83312fadb354363']} 

G-code hashes windows-latest plate 2: {'SuperSlicer 2.5.59.13': ['1546005426ec289e', '35432b7cf7d820e1', 'c009be5d16cca423', 'f540b3a1390144c2', 'f9d0db00ddb14bdd'], 'CuraEngine 5.14.1': ['8767ee6bd95c112d', '9c191d9cf596eb96', 'ddb5c0001ff784fd', 'e5679b2877470825', 'f02ee79b5496bb0a'], 'PancakeSlicer 0.6.2-dev': ['1348dde2c51cdcf0'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['1348dde2c51cdcf0'], 'PancakeSlicer 0.6.1-dev': ['22dc22b23c1ec32d'], 'PancakeSlicer 0.5.15': ['22dc22b23c1ec32d'], 'OrcaSlicer 2.5.4': ['fc906a680ac162a6'], 'PrusaSlicer 2.9.8': ['7d525c8ad502d7d5'], 'Bambu Studio 02.09.02.65': ['1ef692271bed18f8']} 

G-code hashes windows-latest plate 3: {'PancakeSlicer 0.6.2-dev': ['555cde69741978a9'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['555cde69741978a9'], 'PancakeSlicer 0.6.1-dev': ['d175bb58c2d584a2'], 'PancakeSlicer 0.5.15': ['d175bb58c2d584a2'], 'OrcaSlicer 2.5.4': ['68c417fe9ee492df'], 'PrusaSlicer 2.9.8': ['cc73ac3613281f49'], 'Bambu Studio 02.09.02.65': ['163f93a507b64a1f', '570d74bee1853aa9', '94c8427075721523', 'ac8e23acf3d06606', 'cdfb26ca9fa8da77'], 'SuperSlicer 2.5.59.13': ['3f919de3276a8317', '5c9c10e620d5231d', 'aed13eb463fb0519', 'b0f9e9808b673d41', 'b610e9a2a6aa0d94'], 'CuraEngine 5.14.1': ['2cc37b56eebd393e', '3878f92e220436cf', '67abc7f9a169639e', 'bf265c5cb9fc1851', 'cd22239a407011cd']} 

G-code hashes windows-latest plate 4: {'PancakeSlicer 0.6.1-dev': ['e056df55827eb96a'], 'PancakeSlicer 0.5.15': ['e056df55827eb96a'], 'OrcaSlicer 2.5.4': ['dedee853f9386555'], 'PrusaSlicer 2.9.8': ['486944db7e05217e'], 'Bambu Studio 02.09.02.65': ['2cbf2f1e51d5138a', '2e840493ccb61289', '32b00ed921db8b70', '4bc301936e156216', 'd90bfe7f2147b831'], 'SuperSlicer 2.5.59.13': ['0f449ccf239a798a', '37f2809fffec3232', '45856e2c3745a9e4', '5e3876060bb25af5', 'a358b5c65baae654'], 'CuraEngine 5.14.1': ['75e1f9ee53c13283', '918a7d7cafe3a95a', '91fc93f1d594277c', 'a3d14f92dd7f011d', 'c9e8e176bc2ac8ba'], 'PancakeSlicer 0.6.2-dev': ['3a972db29ec8dbbf'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['3a972db29ec8dbbf']} 

G-code hashes windows-latest plate 5: {'OrcaSlicer 2.5.4': ['ffd397eda3a582a9'], 'PrusaSlicer 2.9.8': ['40725a75efd206ad'], 'Bambu Studio 02.09.02.65': ['11bd079dfdd98055', '24acbced590114e1', 'c4e99a32848f5507', 'eae86f8343356056'], 'SuperSlicer 2.5.59.13': ['168cbf21f481c0e7', '503807da69219afd', 'b565ba3c8f52af5b', 'b7eeb94ede804776', 'f81d1cdd043803ba'], 'CuraEngine 5.14.1': ['2642c6bd5948dab7', '8c56b2bc2c34e10a', 'a65f3e6ed69b9981', 'd0b186511c0ca346', 'd2f545ad9dd699bc'], 'PancakeSlicer 0.6.2-dev': ['e8e308db1b02c565'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['e8e308db1b02c565'], 'PancakeSlicer 0.6.1-dev': ['94d1060b02c34dd1'], 'PancakeSlicer 0.5.15': ['94d1060b02c34dd1']} 

G-code hashes windows-latest plate 6: {'Bambu Studio 02.09.02.65': ['55ef30c40bdff89b', '5f1ac51e6b0f0cdd', 'c8ec989bcdc8cfcd'], 'SuperSlicer 2.5.59.13': ['02c1ff00d96993e9', '0fa33125fe24565c', '5a23d83ab44259cc', '88260d153085380e', 'abd6ed0f517728ea'], 'CuraEngine 5.14.1': ['50baa389fdef0546', '6cc9d046164b3cce', '6f830c3c07027e7e', '73b0d363911aefc8', 'cea7f79220da49ae'], 'PancakeSlicer 0.6.2-dev': ['3a9c25f9200c1660'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['3a9c25f9200c1660'], 'PancakeSlicer 0.6.1-dev': ['7c51757ebda67041'], 'PancakeSlicer 0.5.15': ['7c51757ebda67041'], 'OrcaSlicer 2.5.4': ['e649d9370eb34c9c'], 'PrusaSlicer 2.9.8': ['4a8ffce1104ff4eb']} 

G-code hashes windows-latest plate 7: {'CuraEngine 5.14.1': ['0d4313104425dcc7', 'd11759bc28aa7c69', 'd6df09f48f4cbda4', 'ef61621c58d5e460', 'f12846b2b16016ae'], 'PancakeSlicer 0.6.2-dev': ['935c2055d41ab820'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['935c2055d41ab820'], 'PancakeSlicer 0.6.1-dev': ['782f4186e11a5f4f'], 'PancakeSlicer 0.5.15': ['782f4186e11a5f4f'], 'OrcaSlicer 2.5.4': ['d077ee5870db6007'], 'PrusaSlicer 2.9.8': ['faeda8156ddd3856'], 'Bambu Studio 02.09.02.65': ['059c8917f64b5a48', '0aae85de05aab731', '6ab155598fcee31c', '72e72016111dc7f7', 'be5ca6994277cffa'], 'SuperSlicer 2.5.59.13': ['508e630c335cb351', '50f1fbba1197a9a3', '55d363b61566c5b9', '6a37df01ad00d7d0', '9dc0975ab6d35e6c']} 

G-code hashes windows-latest plate 8: {'PancakeSlicer 0.6.2-dev (low-mem)': ['8f7350171b6f2eca'], 'PancakeSlicer 0.6.1-dev': ['6ca9652b5a52eb3f'], 'PancakeSlicer 0.5.15': ['6ca9652b5a52eb3f'], 'OrcaSlicer 2.5.4': ['16002ff747603174'], 'PrusaSlicer 2.9.8': ['74ccd114731ef4d9'], 'Bambu Studio 02.09.02.65': ['0aa4760c75d076d1', '13810392aac3092f', '69e415b39ffa4f91', '73b89beb077cd9e9', '78de44412a6c81cd'], 'SuperSlicer 2.5.59.13': ['3d93b4d9491727fb', '3f7636a6a3c239a0', '942bc88b09c04278', '968572c4230c90b2', '99560035ec2d3da4'], 'CuraEngine 5.14.1': ['19cc6291c22d1745', '30fb8437056043b6', '8c3715cd92b184be', '8eac0f6531cacb33', 'b7c78ba029284846'], 'PancakeSlicer 0.6.2-dev': ['8f7350171b6f2eca']} 

G-code hashes windows-latest plate 9: {'PancakeSlicer 0.5.15': ['e331ca32f0e7e1fc'], 'OrcaSlicer 2.5.4': ['dd445a2cedba0b0b'], 'PrusaSlicer 2.9.8': ['9019a1e2b861e49e'], 'Bambu Studio 02.09.02.65': ['a88bafd40ff91485', 'f6b3d18851199ad5'], 'SuperSlicer 2.5.59.13': ['3c745ebfe72c6016', '815c0bfed19f033e', 'ad5737e2de3ef51c', 'b86550951ea1dc85', 'c4f1f760419db083'], 'CuraEngine 5.14.1': ['2b940d60d064fedb', '4279e93c85dc5745', 'baac7305c50fd64b', 'c5070b46613f3b32', 'e1015005ff88edb9'], 'PancakeSlicer 0.6.2-dev': ['4c817b59d3ae6179'], 'PancakeSlicer 0.6.2-dev (low-mem)': ['4c817b59d3ae6179'], 'PancakeSlicer 0.6.1-dev': ['e331ca32f0e7e1fc']} 

1296 of 1296 slices are valid and pass the parity check.

