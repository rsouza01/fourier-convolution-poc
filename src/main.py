import argparse
import sys

import convolution as conv

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the application.")
    parser.add_argument(
        "--name",
        type=str,
        default="world",
        help="Optional name argument",
    )
    return parser.parse_args(argv)

def f1(x: float) -> float:
    return 1.0 if 0.0 <= x <= 1.0 else 0.0


def f2(x: float) -> float:
    return 1.0 if 0.5 <= x <= 1.5 else 0.0


def main() -> int:
    xs, y_prod = conv.multiply(f1, f2, x_min=-0.5, x_max=2.0, interval=0.05)
    y1 = [f1(x) for x in xs]
    y2 = [f2(x) for x in xs]

    conv.plot_functions(xs, y1, y2, y_prod)
    return 0

if __name__ == "__main__":
    sys.exit(main())