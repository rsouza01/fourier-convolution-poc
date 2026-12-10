from collections.abc import Callable
import math
import matplotlib.pyplot as plt

def multiply(
    function1: Callable[[float], float],
    function2: Callable[[float], float],
    x_min: float,
    x_max: float,
    interval: float,
) -> tuple[list[float], list[float]]:
    if interval <= 0:
        raise ValueError("interval must be strictly positive")
    if x_max < x_min:
        raise ValueError("x_max must be greater than or equal to x_min")

    n_steps = math.floor((x_max - x_min) / interval) + 1
    xs = [x_min + i * interval for i in range(n_steps)]
    ys = [function1(x) * function2(x) for x in xs]

    return xs, ys

def plot_functions(
    xs: list[float],
    y1: list[float],
    y2: list[float],
    y_prod: list[float],
) -> None:
    fig, axs = plt.subplots(
        3,
        sharex=True,
        sharey=True,
        gridspec_kw={"hspace": 0},
    )
    fig.suptitle("Functions and Pointwise Product")

    axs[0].plot(xs, y1)
    axs[0].set_ylabel("f1(x)")

    axs[1].plot(xs, y2)
    axs[1].set_ylabel("f2(x)")

    axs[2].plot(xs, y_prod, "r")
    axs[2].set_ylabel("f1 * f2")
    axs[2].set_xlabel("x")

    # Hide x-tick labels on upper plots so panels stack flush
    for ax in axs:
        ax.label_outer()

    axs[0].set_ylim(-0.2, 1.2)
    fig.savefig("plot.png", dpi=150, bbox_inches="tight")
    plt.close(fig)    
    
    # plt.show()    