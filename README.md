# Voron 2.4 slicing benchmark

We sliced each of the 155 [Voron STL files](https://github.com/VoronDesign/Voron-2/tree/7b32e405f0719881cca782500c822e01e3b16bf2/STLs) once per trial, including optional parts. We didn't multiply quantities like `x4`.

*Note: I am affiliated with PancakeSlicer*

<img width="1920" height="2400" alt="file-9fcf25d46d8b48bd6d883b8727874771" src="https://github.com/user-attachments/assets/3a29a1ec-84eb-4838-8aa9-70530254d25e" />


## Method

- Ryzen 9 9950X, 16 cores, 32 threads, 60 GiB RAM, Bazzite 45.
- 0.4 mm nozzle, 0.2 mm planar layers, four walls, four top and bottom layers, 40% gyroid, no supports. Other defaults varied by slicer.
- Three trials on an idle machine. Each slicer got one untimed warmup per trial. We shuffled the files and rotated slicer order.
- One process at a time, with all cores available. We timed startup through G-code export for each file, summed the times per trial and took the median of the three totals.

We checked layer count, print height and extrusion after timing.

## Run it

Use `python3 summary.py` to summarize the included [results](results.csv). In the CSV, `new` is PancakeSlicer 0.6.0 and `old` is 0.5.15.

```sh
bash setup.sh
uv run run.py
uv run summary.py work/results.csv
```
