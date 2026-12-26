import argparse
import os
import subprocess
from pathlib import Path

import corpus
import slicers


def main():
    parser = argparse.ArgumentParser(
        description="Benchmark text G-code export on a 350 mm bed. Use Python 3.10+, curl, a C++17 compiler and the chart dependencies in requirements.txt.",
        epilog="Run fetch --install, run, verify, report and chart in order. On headless Linux, run the measurement under xvfb-run -a. Use a new --out directory for each run. Verification exits 1 for parity differences or 2 for invalid slices. Both write the CSVs needed by report.",
    )
    parser.add_argument("action", choices=["fetch", "run", "verify", "report", "chart"])
    parser.add_argument(
        "--install",
        action="store_true",
        help="also download the nine slicer modes during fetch (requires bash, curl, archive tools, and Flatpak on Linux)",
    )
    parser.add_argument("--out", type=Path, default=Path("results"))
    parser.add_argument(
        "--cases", nargs="+", choices=corpus.CASES, default=list(corpus.CASES)
    )
    parser.add_argument(
        "--slicers", nargs="+", choices=slicers.VERSIONS, default=list(slicers.VERSIONS)
    )
    parser.add_argument("--trials", type=int, default=3)
    args = parser.parse_args()
    out = args.out.resolve()
    if args.action == "fetch":
        corpus.fetch(args.cases)
        if args.install:
            script = "windows.sh" if os.name == "nt" else "setup.sh"
            subprocess.run(["bash", script], cwd=corpus.ROOT, check=True)
    elif args.action == "run":
        import measure

        measure.run(out, args.cases, args.slicers, args.trials)
    elif args.action == "verify":
        import parity

        parity.verify(out)
    elif args.action == "report":
        import report

        report.generate(out)
    else:
        import charts

        charts.draw(out)


if __name__ == "__main__":
    main()
