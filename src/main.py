import math
import sys

import convolution as conv

T_MIN=-1
T_MAX=5
T_DELTA=0.005


def f(t: float) -> float:
    return 1.0 if 0.0 <= t <= 1.0 else 0.0

def g(t: float) -> float:
    return math.exp(-t) if t >= 0 else 0.0

def reference_function(t: float) -> float:
    return 1 - math.exp(-t) if 0 <= t <= 1 else ((math.exp(1) - 1) * math.exp(-t) if t > 1 else 0.0)

################################################################

def main() -> int:
    ts, y_convoluted = conv.convolute(f, g, t_min=T_MIN, t_max=T_MAX, interval=T_DELTA)
    y1 = [f(t) for t in ts]
    y2 = [g(t) for t in ts]
    ref_fn = [reference_function(t) for t in ts]

    conv.plot_functions(ts, y1, y2, ref_fn, y_convoluted)
    return 0

if __name__ == "__main__":
    sys.exit(main())