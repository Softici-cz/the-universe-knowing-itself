"""Diagnostic charts for the Czech report. Actual CAMB evaluations only."""

from layout import *
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle


def axis(ax, grid="y"):
    ax.spines[["right", "top"]].set_visible(False)
    for k in ["left", "bottom"]:
        ax.spines[k].set_color(gray)
    ax.tick_params(length=0, pad=5, labelsize=9.6)
    ax.grid(axis=grid, color=gray, lw=0.6)
    ax.set_axisbelow(True)


def save(fig, name):
    out = Path("tmp/pdf")
    out.mkdir(exist_ok=True, parents=True)
    fig.savefig(out / (name + ".png"), dpi=180, facecolor="white")
    plt.close(fig)


def chart(df, P):
    d = df.loc[(df.model == "v") & (df.weight > 1e-8)].sort_values("weight")
    fig, ax = plt.subplots(figsize=(8, 4.0))
    fig.subplots_adjust(left=0.115, right=0.974, bottom=0.158, top=0.858)
    axis(ax, "both")
    ax.set_xlim(66.9, 74.9)
    ax.set_ylim(0.765, 0.865)
    ax.set_xticks(np.arange(67, 75))
    ax.set_yticks([0.77, 0.79, 0.81, 0.83, 0.85])
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: fmt(x, 2)))
    ax.add_patch(
        Rectangle(
            (72.69, 0.778), 1.62, 0.024, fc="#F9E7D7", ec=red, linewidth=0.9, zorder=1
        )
    )
    ax.scatter(
        d.h0,
        d.S8,
        s=5 + 75 * (d.weight / d.weight.max()) ** 0.65,
        alpha=0.45,
        color=green,
        lw=0,
    )
    ax.scatter([73.5], [0.79], marker="+", s=170, color=red, lw=2.2, zorder=4)
    for k, icon, col in [
        ("l_free", "D", slate),
        ("v_free", "*", navy),
        ("v_high", "^", red),
        ("v_box", "o", red),
    ]:
        if k not in P.index:
            continue
        row = P.loc[k]
        ax.scatter(
            row.h0,
            row.S8,
            marker=icon,
            s=220 if icon == "*" else 85,
            edgecolor="white",
            linewidth=1,
            zorder=5,
            c=col,
        )
    ax.annotate(
        "přesný cíl", (73.5, 0.79), (73.5, 0.7805), ha="center", color=red, fontsize=9.6
    )
    ax.annotate(
        "při pevném H₀",
        (P.loc["v_high"].h0, P.loc["v_high"].S8),
        xytext=(0, 12),
        textcoords="offset points",
        ha="center",
        color=red,
        fontsize=9.6,
    )
    ax.set_xlabel("H₀  [km/s/Mpc]", fontsize=10.4, labelpad=6)
    ax.set_ylabel("S₈", fontsize=11, rotation=0, labelpad=12)
    labs = [
        ("o", green, "vážené vzorky"),
        ("D", slate, "ΛCDM"),
        ("*", navy, "volný fit X"),
        ("o", red, "fit v pásmu"),
    ]
    fig.legend(
        handles=[
            Line2D(
                [],
                [],
                marker=m,
                ls="",
                mfc=c,
                mec=c,
                markersize=7 + (m == "*") * 4,
                label=t,
            )
            for m, c, t in labs
        ],
        loc="upper center",
        bbox_to_anchor=(0.516, 1.008),
        ncol=4,
        frameon=False,
        fontsize=9.6,
        columnspacing=1.6,
        handletextpad=0.45,
    )
    save(fig, "joint")


def history(P):
    fig, axes = plt.subplots(1, 2, figsize=(8, 2.95))
    fig.subplots_adjust(left=0.079, right=0.99, top=0.88, bottom=0.30, wspace=0.31)
    z = np.geomspace(120, 1.5e5, 350)[::-1]
    a = 1 / (z + 1)
    for ax in axes:
        axis(ax)
        ax.set_xscale("log")
        ax.set_xlim(150000, 120)
        ax.set_xticks([1.0e5, 1.0e4, 1.0e3, 150], ["100 000", "10 000", "1 000", "150"])
        ax.axvline(1090, c=slate, ls=":", lw=1)
        ax.set_xlabel("rudý posuv z", fontsize=9.2)
        ax.tick_params(labelsize=8.6)
    for k, col, lab, ls in [
        ("v_free", green, "volný fit", "--"),
        ("v_high", navy, "vysoké H₀", "-."),
        ("v_pair", red, "přesná dvojice", "-"),
    ]:
        x = P.loc[k]
        ac = 1 / (1 + x.zc)
        y = x.cs2 + (x.s2 - x.cs2) / (1 + (x.ratio * ac / a) ** x.m)
        axes[0].plot(z, np.sqrt(y), c=col, lw=1.95, label=lab, ls=ls)
        # Exact fractions calculated in traces.py with the solver's neutrino treatment
        a1 = pd.read_csv("histories.csv")
        axes[1].plot(a1.z, 100 * a1[k], c=col, lw=1.95, ls=ls)
    axes[0].set_ylim(0, 1.015)
    axes[0].yaxis.set_major_formatter(FuncFormatter(lambda x, pos: fmt(x, 1)))
    axes[1].set_ylim(bottom=0)
    axes[0].set_title("Rychlost zvuku v X  /  c", fontsize=10.6, loc="left", pad=8)
    axes[1].set_title(
        "Podíl X na celkové hustotě  [%]", fontsize=10.6, loc="left", pad=8
    )
    fig.legend(
        loc="lower center",
        bbox_to_anchor=(0.52, -0.003),
        ncol=3,
        frameon=False,
        fontsize=9.8,
    )
    save(fig, "evolution")


def eta(df):
    d = df.loc[df.model == "v"].copy()
    fig, axes = plt.subplots(1, 2, figsize=(8, 2.4))
    fig.subplots_adjust(left=0.084, right=0.975, bottom=0.185, top=0.816, wspace=0.34)
    for ax, key, title, col, limits in zip(
        axes,
        ["fmax", "delta"],
        ["Maximum podílu X  [%]", "Změna čtverce rychlosti  s₂ − s₁"],
        [green, navy],
        [(0, 18), (-1, 1)],
    ):
        axis(ax)
        u = d[key].values.copy()
        if key == "fmax":
            u *= 100
        edges = np.linspace(*limits, 13)
        p = np.histogram(u, edges, weights=d.weight)[0]
        if key == "fmax":
            prior = np.ones_like(p) / len(p)
        else:
            prior = np.diff(edges - 0.5 * edges * abs(edges))
        ax.bar(
            (edges[:-1] + edges[1:]) / 2,
            p * 100,
            width=0.89 * np.diff(edges),
            color=col,
        )
        ax.stairs(100 * prior, edges, ls="--", lw=1.5, color=red, baseline=None)
        ax.set_ylim(bottom=0)
        ax.set_xlim(limits)
        ax.set_xticks(np.arange(0, 19, 3) if key == "fmax" else [-1, -0.5, 0, 0.5, 1])
        if key != "fmax":
            ax.xaxis.set_major_formatter(FuncFormatter(lambda x, pos: fmt(x, 1)))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: fmt(x, 0) + " %"))
        ax.tick_params(labelsize=8.8)
        ax.set_title(title, fontsize=10.4, loc="left", pad=9)
    save(fig, "prior")


if __name__ == "__main__":
    P = pd.read_csv("profiles.csv").set_index("model")
    df = pd.read_csv("draws.csv.gz")
    chart(df, P)
    history(P)
    eta(df)
