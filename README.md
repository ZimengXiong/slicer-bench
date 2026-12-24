# Voron 2.4 slicing benchmark

We sliced each of the 155 [Voron STL files](https://github.com/VoronDesign/Voron-2/tree/7b32e405f0719881cca782500c822e01e3b16bf2/STLs) once per trial, including optional parts. We didn't multiply quantities like `x4`.

| Slicer | Median time for all 155 files |
| --- | ---: |
| CuraEngine 5.14.1 | 20.61 s |
| PancakeSlicer 0.6.0 | 35.29 s |
| PrusaSlicer 2.8.1 | 41.85 s |
| OrcaSlicer 2.5.4 | 44.28 s |
| Bambu Studio 02.09.02.65 | 49.34 s |
| PancakeSlicer 0.5.15 | 50.59 s |
| SuperSlicer 2.5.59.13 | 57.28 s |

## Method

- Ryzen 9 9950X, 16 cores, 32 threads, 60 GiB RAM, Bazzite 45.
- 0.4 mm nozzle, 0.2 mm planar layers, four walls, four top and bottom layers, 40% gyroid, no supports. Other defaults varied by slicer.
- Three trials on an idle machine. Each slicer got one untimed warmup per trial. We shuffled the files and rotated slicer order.
- One process at a time, with all cores available. We timed startup through G-code export for each file, summed the times per trial and took the median of the three totals.

We checked layer count, print height and extrusion after timing.

## Run it

Use `python3 summary.py` to summarize the included [results](results.csv). In the CSV, `new` is PancakeSlicer 0.6.0 and `old` is 0.5.15.

To repeat the benchmark on x86-64 Linux, install Python 3.10+, Git, curl, tar and unzip. Allow about 30 GB of free space. Close other workloads before running.

```sh
bash setup.sh
python3 run.py
python3 summary.py work/results.csv
```

The scripts recreate the original commands and run order. Downloads, G-code and new results stay in `work/`. Delete that folder when done.
