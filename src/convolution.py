from collections.abc import Callable
import math
import matplotlib.pyplot as plt

N_MARKERS = 50

def convolute(
    function_f: Callable[[float], float],
    function_g: Callable[[float], float],
    t_min: float,
    t_max: float,
    interval: float,
) -> tuple[list[float], list[float]]:
    if interval <= 0:
        raise ValueError("interval must be strictly positive")
    if t_max < t_min:
        raise ValueError("t_max must be greater than or equal to t_min")

    n_steps = math.floor((t_max - t_min) / interval) + 1

    t_range = [t_min + i * interval for i in range(n_steps)]
    
    ys = []
    for t in t_range:
        ys_convoluted = get_convolution_integral(
            function_f, 
            function_g, 
            t, 
            interval,
            t_range)
        ys.append(ys_convoluted)

    return t_range, ys

def get_convolution_integral(function_f: Callable[[float], float],
                            function_g: Callable[[float], float],
                            t: float,
                            interval: float,
                            tau_range: list[float]):
        convoluted = 0
        for tau in tau_range:
            convoluted += function_f(tau) * function_g(t - tau)*interval
        
        return convoluted

def plot_functions(
    xs: list[float],
    y1: list[float],
    y2: list[float],
    reference_function: list[float],
    y_prod: list[float],
) -> None:
    fig, axs = plt.subplots(
        4,
        sharex=True,
        sharey=False,
        gridspec_kw={"hspace": 0},
        layout="constrained"        
    )
    fig.suptitle("Convolution PoC")
    
    step = max(1, len(xs) // N_MARKERS)

    axs[0].plot(xs, y1)
    axs[0].set_ylabel("f(t)")

    axs[1].plot(xs, y2)
    axs[1].set_ylabel("g(t)")

    axs[2].plot(xs[::step], y_prod[::step], "r+")
    axs[2].plot(xs, reference_function, "g")
    axs[2].set_ylabel("(f * g)(t)")
    axs[2].set_xlabel("t")

    residual = [calc - ref for calc, ref in zip(y_prod, reference_function)]

    axs[3].plot(xs, residual, "b-")
    axs[3].axhline(0, color="k", linestyle="--", linewidth=0.8)
    axs[3].set_ylabel("Residual")
    axs[3].set_xlabel("t")
    axs[3].set_ylim(-0.005, 0.005)

    for ax in axs:
        ax.label_outer()

    axs[0].set_ylim(-0.5, 1.2)
    fig.savefig("plot.png", dpi=150, bbox_inches="tight")
    plt.close(fig)    
