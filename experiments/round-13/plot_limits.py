"""Plot three resource limits from Note 26. The first two panels read the saved checks."""
from io import StringIO
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from arrow_horizon import V, deterministic, FAST, line, online, oracle

HERE = Path(__file__).parent
INK = "#143442"
SLATE = "#455F6D"
TEAL = "#00796E"
RED = "#BD4B1D"
BLUE = "#335EAB"


def block(name, header, end):
    text = (HERE / f"arrow-{name}-output.txt").read_text()
    table = text.split(header+"\n")[1].split(end)[0]
    return np.loadtxt(StringIO(table)).T


def setup(axis, x, y, xlabels, ylabels):
    axis.set_xticks(x, xlabels)
    axis.set_yticks(y, ylabels)
    axis.tick_params(axis="both", pad=5, length=0, colors=SLATE)
    axis.minorticks_off()
    axis.grid(axis="y", color="#DFE7E8", linewidth=.8)
    axis.set_axisbelow(True)


def main():
    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":10,
                         "svg.fonttype":"none", "svg.hashsalt":"note26limits",
                         "axes.spines.top":False, "axes.spines.right":False,
                         "axes.spines.left":False, "axes.edgecolor":"#9AADB4",
                         "axes.labelcolor":SLATE, "axes.labelpad":10})
    fig = plt.figure(figsize=(14, 5.9), facecolor="white")
    fig.text(.044, .912, "What limits an observer of time?", size=21, weight="bold", color=INK)
    fig.text(.045, .855, "The observer must distinguish forward, neutral and reverse with at least 95% reliability in each case.",
             size=12, color=SLATE)
    axes = []
    for x, label, title, caption in [
        (.063, "A", "A hidden state can fool the test", "False reports on two reversible sources"),
        (.384, "B", "Erasing one verdict", "Excess work above the slow reset limit"),
        (.705, "C", "A shrinking supply of signals", "Worst-case probability of a correct verdict")]:
        ax = fig.add_axes([x, .31, .257, .363])
        axes.append(ax)
        ax.set_xscale("log")
        fig.text(x-.015, .754, label, size=12, weight="bold", color=TEAL)
        fig.text(x+.005, .754, title, size=11.7, weight="bold", color=INK)
        fig.text(x-.015, .706, caption, size=10, color=SLATE)
    a, b, c = axes
    flip, _, markov, hidden, _ = block("correlations", "flip_rate    lag_one       Markov_false   hidden_false  hidden_mean", "Singh")
    a.plot(1/flip, hidden, color=RED, marker="o", markersize=5, lw=2, label="Hidden state")
    a.plot(1/flip, markov, color=TEAL, marker="s", markersize=4, lw=2, label="Visible state")
    a.set_xlim(1.5, 1.35e6)
    a.set_xlabel("Mean duration of a hidden state (steps)")
    a.legend(loc="center right", bbox_to_anchor=(1,.44), labelcolor=INK, frameon=False, fontsize=9.6)
    stages, exact, mc, se, _, excess = block("energy", "stages   exact_W   MC_W     MC_SE    residual   excess_KL", "Jun")
    b.set_yscale("log")
    b.plot(stages, excess, lw=2, color=TEAL, label="Expected excess")
    b.errorbar(stages, mc-(exact-excess), yerr=1.96*se, fmt="o", color=RED, ms=5, capsize=3,
               label="Simulation ± 1.96 SE")
    b.set_xlim(.7, 1500)
    b.set_ylim(.0005, 8.)
    setup(b, [1,4,16,64,256,1024], [1e-3,.01,.1,1,5], ["1","4","16","64","256","1,024"],
          ["0.001","0.01","0.1","1","5"])
    b.legend(loc="upper right", labelcolor=INK, frameon=False, fontsize=9)
    b.set_xlabel("Number of thermalisation stages")
    grid = np.geomspace(.3, 300, 90)
    c.plot(grid, [oracle(x, V)[0] for x in grid], color=TEAL, lw=2.2, label="All data")
    grid = np.geomspace(.3, 2e4, 140)
    for name, rule, color in [("Five bits", deterministic(True), BLUE), ("Four bits", line(*FAST), RED)]:
        c.plot(grid, [online(x, rule) for x in grid], lw=2, color=color, label=name)
    c.axhline(.95, color=SLATE, ls="--", lw=.9, zorder=1)
    c.legend(loc="center left", bbox_to_anchor=(0, .228), frameon=False, fontsize=9, labelcolor=INK)
    c.set_xlim(.3, 2.2e4)
    c.set_xlabel("Expected remaining event count")
    for ax, ticks, ticklabels in [
        (a, [2,100,1e4,1e6], ["2","100","10,000","1 million"]),
        (c, [1,10,100,1000,1e4], ["1","10","100","1,000","10,000"])]:
        setup(ax, ticks, np.linspace(0, 1, 5), ticklabels, ["0%","25%","50%","75%","100%"])
        ax.set_ylim(-.023, 1.04)
    for x, caption in [
        (.048, "The two sources agree on the law of\nconsecutive pairs. The same six-bit\nobserver sees both."),
        (.369, "Work in units of kBT. The three-state\nregister retains a 0.1% reset error.\n100,000 trials per point."),
        (.69, "The two fixed rules must stop on their\nown. The full-record test knows\nwhen the data end. Directional odds are 3 to 1.")]:
        fig.text(x, .155, caption, fontsize=10, va="top", color=SLATE, linespacing=1.32)
    svg = StringIO()
    fig.savefig(svg, format="svg", metadata={"Date":None})
    lines = (row.rstrip() for row in svg.getvalue().splitlines())
    (HERE/"arrow-limits.svg").write_text("\n".join(lines)+"\n", encoding="utf-8")
    plt.close(fig)


if __name__ == "__main__":
    main()
