import argparse
from pathlib import Path

import corpus
import slicers


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["fetch", "run", "verify", "report", "chart"])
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
