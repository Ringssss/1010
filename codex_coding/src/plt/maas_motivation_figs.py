"""Motivation figures from the Alibaba MaaS trace (cluster-trace-v2026-maas, ATC'26) and our testbed.

  python maas_motivation_figs.py            -> codex_coding/results/plt/motivation_*.{pdf,png,csv}

Figure A  motivation_capacity       one week, 5-min windows, fleet of 46 clusters:
    HBM in use  / sum over clusters of the cluster's week-peak *allocated* HBM.
        A cluster's HBM capacity >= its peak allocation, so this is an UPPER BOUND on HBM
        utilisation. "In use" = alloc * gpu_mem_util and includes pre-reserved KV-cache pools,
        another reason it overstates what is really needed.
    Host DRAM in use / (week-peak GPUs in use x DRAM per GPU of the Alibaba GPU cluster trace
        2023 inventory, 79.2 GiB/GPU). Capacity is an ESTIMATE (the MaaS trace has no node
        capacity); the week-peak GPU count keeps numerator and denominator on the same fleet.
    Network: ESTIMATED from the trace (maas_motivation/net_estimate.py -> net_estimate.csv), the
        most pessimistic scenario (high, 200 Gb/s per GPU): every instance birth loads its full
        bf16 weights over the network; every prefill GPU of a PD-disaggregated instance ships
        20k tok/s x 320 KiB of KV at 100% SM (scaled by its measured sm_util); every instance
        larger than one node saturates all its NICs whenever its SMs are busy. Capacity: NICs of
        the GPUs in use in the window. The trace has no network counters; this is an upper bound
        built from what it records. (The earlier local 120-s sample is not used: it was taken on our
        testbed during our own replay experiment, 2026-11-22 20:53.)

Figure B  motivation_panels         why the idle capacity is hard to use, and what it takes:
    (a) fragmentation: share of idle HBM bytes in per-instance holes no larger than x GiB,
        hole = alloc * (1 - gpu_mem_util) of one instance in one 5-min window
        (maas_motivation/frag_hist.json); markers at one 8B / 35B / GLM-5.3 model.
    (b) volatility: CDF over clusters and windows of |change of the cluster's idle HBM| in 5 min
        and in 1 h, relative to its level (maas_motivation/weekly.json).
    (c) paths: GB/s landing in ONE card on our testbed (pool_r03/relay_r01, measured, 8 s windows):
        a conventional load uses one ingress path; the other paths are idle.
Inputs are listed in INPUTS below; every number printed is also written to the CSVs.
"""
import json
from pathlib import Path

import matplotlib as mpl
import numpy as np
import pandas as pd

mpl.use("Agg")
from matplotlib import font_manager                              # noqa: E402
from matplotlib import pyplot as plt                             # noqa: E402
from matplotlib.ticker import PercentFormatter                   # noqa: E402

REPO = Path(__file__).resolve().parents[3]
RES = REPO / "codex_coding/results/v0.1.23.3/task2"
OUT = REPO / "codex_coding/results/plt"
INPUTS = {
    # per (5-min window t, cluster c): alloc_weighted, used_weighted (GiB), dram_weighted (GiB), gpu (GPUs)
    "cluster_windows": REPO / ".local_artifacts/audit_maas_mem.parquet",
    # Alibaba GPU cluster trace 2023, node inventory: memory_mib and gpu per node
    "inventory": Path("/home/zhujianian/clusterdata/cluster-trace-gpu-v2023/csv/openb_node_list_gpu_node.csv"),
    "frag": RES / "maas_motivation/frag_hist.json",              # frag_hist.py
    "weekly": RES / "maas_motivation/weekly.json",               # maas_motivation.py weekly
    "relay": RES / "live_graph/pool_r03/relay_r01/relay_node28_t1_pull.log",
    "net": RES / "maas_motivation/net_estimate.csv",             # net_estimate.py
    "net_col": "net_pct_high_200G",                              # most pessimistic scenario
}
# validated categorical slots (dataviz default palette, light): blue, orange, aqua
C_DRAM, C_HBM, C_THIRD = "#2a78d6", "#eb6834", "#1baf7a"
INK, MUTED, GRID = "#1f1f1e", "#6b6a64", "#b9b8b2"
MODELS = [("8B", 15.25), ("35B", 66.97), ("GLM-5.3", 703.7)]    # weight GiB of our catalog


def style():
    for f in sorted(Path("/dev/shm").glob("arial*.ttf")):
        font_manager.fontManager.addfont(f)
    have = {f.name for f in font_manager.fontManager.ttflist}
    mpl.rcParams.update({"font.family": "Arial" if "Arial" in have else "DejaVu Sans", "pdf.fonttype": 42,
                         "font.size": 8.5, "axes.linewidth": .8, "axes.axisbelow": True, "axes.edgecolor": INK,
                         "xtick.color": INK, "ytick.color": INK, "axes.labelcolor": INK, "text.color": INK})


def grid(ax, axis="both"):
    ax.grid(True, axis=axis, linestyle=(0, (1.6, 2.4)), linewidth=.5, color=GRID)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(length=2.5, pad=2)


def save(fig, name, meta):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf", metadata={"Subject": meta})
    fig.savefig(OUT / f"{name}.png", dpi=600)
    print(f"wrote {OUT / name}.{{pdf,png}}")


# ------------------------------------------------------------------ figure A
def capacity():
    cw = pd.read_parquet(INPUTS["cluster_windows"])
    fleet = cw.groupby(level="t").sum().sort_index()
    hours = (fleet.index.to_numpy() - fleet.index.min()) / 3600
    peak_alloc = cw.alloc_weighted.groupby(level="c").max().sum()          # GiB
    inv = pd.read_csv(INPUTS["inventory"])
    dram_per_gpu = inv.memory_mib.sum() / inv.gpu.sum() / 1024             # GiB per GPU
    peak_gpus = fleet.gpu.max()
    hbm = 100 * fleet.used_weighted / peak_alloc
    dram = 100 * fleet.dram_weighted / (peak_gpus * dram_per_gpu)
    assert hbm.between(0, 100).all() and dram.between(0, 100).all()
    net = pd.read_csv(INPUTS["net"])
    assert len(net) == len(hours) and np.allclose(net.hour.to_numpy(), hours)
    netp = net[INPUTS["net_col"]]

    fig, ax = plt.subplots(figsize=(6.85, 2.45))
    fig.subplots_adjust(left=.085, right=.985, bottom=.19, top=.86)
    ax.plot(hours, hbm, color=C_HBM, lw=1.1, label="HBM in use")
    ax.plot(hours, dram, color=C_DRAM, lw=1.1, ls=(0, (4, 1.6)), label="Host DRAM in use")
    ax.plot(hours, netp, color=C_THIRD, lw=1.6, ls=(0, (1, 1.2)), label="Network in use")
    for y, s, pos, fmt in ((hbm, "HBM", None, ".0f"), (dram, "DRAM", 21.5, ".0f"), (netp, "Network", 5.0, ".1f")):
        ax.text(168.8, float(y.iloc[-1]) if pos is None else pos, f"{s}\nmean {y.mean():{fmt}}%", color=INK,
                fontsize=7, va="center", ha="left")
    ax.set(xlim=(0, 168), ylim=(0, 100), xticks=np.arange(0, 169, 24), yticks=np.arange(0, 101, 20),
           xlabel="Hours (one week of the MaaS trace)", ylabel="Share of capacity in use")
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    grid(ax)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=3, frameon=False, fontsize=7.6, handlelength=2.6,
              columnspacing=1.2)
    fig.subplots_adjust(right=.915)
    save(fig, "motivation_capacity",
         "HBM: used / sum of per-cluster week-peak allocation (upper bound on utilisation). DRAM: used / "
         "(week-peak GPUs x 79.2 GiB/GPU from the 2023 Alibaba GPU trace inventory), an estimate. Network: "
         "upper-bound estimate from trace instance births, PD prefill activity and multi-node instances, "
         "200 Gb/s per GPU (net_estimate.py).")
    pd.DataFrame({"hour": hours, "hbm_pct_upper_bound": hbm.to_numpy(), "dram_pct_est": dram.to_numpy(),
                  "net_pct_upper_est": netp.to_numpy()}).to_csv(
        OUT / "motivation_capacity.csv", index=False)
    st = {"hbm_mean": hbm.mean(), "hbm_max": hbm.max(), "dram_mean": dram.mean(), "dram_max": dram.max(),
          "net_mean": netp.mean(), "net_max": netp.max(),
          "peak_alloc_PiB": peak_alloc / 2**20, "peak_gpus": peak_gpus, "dram_per_gpu_GiB": dram_per_gpu,
          "idle_hbm_PiB_mean": (peak_alloc - fleet.used_weighted).mean() / 2**20,
          "idle_dram_PiB_mean": (peak_gpus * dram_per_gpu - fleet.dram_weighted).mean() / 2**20}
    print(json.dumps({k: round(float(v), 3) for k, v in st.items()}))
    return st


# ------------------------------------------------------------------ figure B
def panels():
    mpl.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Arial",
                         "mathtext.it": "Arial:italic", "mathtext.bf": "Arial:bold",
                         "mathtext.cal": "Arial"})
    fr = json.load(open(INPUTS["frag"]))
    e = np.array(fr["edges_GiB"])
    b = np.array(fr["idle_GiB"])
    cum = np.cumsum(b) / b.sum()                                 # share of idle bytes in holes <= e[1:]
    x = e[1:]
    share_below = {m: float(np.interp(g, x, cum)) for m, g in MODELS}

    w = json.load(open(INPUTS["weekly"]))
    v5, v1 = w["cdf_cluster_rel_delta_5min"], w["cdf_cluster_rel_delta_1h"]

    relay = {}
    for line in open(INPUTS["relay"]):
        d = json.loads(line)
        if d.get("event") == "case":
            relay[d["case"]] = d["into_target_GBps"]
    configurations = ["Direct", "+ GPU\nrelays", "+ Host\nDRAM"]
    vals = np.array([relay["direct"], relay["full"], relay["full_h2d"]])
    highest_tested = vals.max()

    fig, axs = plt.subplots(1, 3, figsize=(6.85, 2.2), gridspec_kw={"width_ratios": [1, 1, 1]})
    fig.subplots_adjust(left=.078, right=.99, bottom=.25, top=.91, wspace=.42)

    ax = axs[0]
    ax.plot(x, 100 * cum, color=C_HBM, lw=2.1)
    for m, g in MODELS:
        share = 100 * share_below[m]
        ax.vlines(g, 0, share, color=C_HBM, lw=.65, ls=(0, (3, 2)))
    ax.text(MODELS[0][1] / 1.6, 18, "8B", fontsize=8.2, ha="right")
    for m, g, label_pos in (("35B", MODELS[1][1], (.045, .64)),
                            ("GLM-5.3", MODELS[2][1], (.045, .91))):
        share = 100 * share_below[m]
        ax.text(*label_pos, f"{m}\n({g:.0f} GiB, {share:.0f}%)", transform=ax.transAxes,
                fontsize=8.2, va="top", ha="left", linespacing=1.15, zorder=4)
    ax.set(xscale="log", xlim=(1, 2000), ylim=(0, 100), yticks=[0, 50, 100],
           xlabel="Idle HBM per instance (GiB)", ylabel="Cumulative idle HBM")
    ax.set_xticks([1, 10, 100, 1000], [r"$10^0$", r"$10^1$", r"$10^2$", r"$10^3$"])
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.set_title("(a)", fontsize=9.2, loc="center", fontweight="bold", pad=4)

    ax = axs[1]
    for v, lbl, ls in ((v5, "5 min", "-"), (v1, "1 h", (0, (4, 1.6)))):
        xx, F = np.array(v["x"]), np.array(v["F"])
        ok = xx > 0
        ax.plot(100 * xx[ok], 100 * F[ok], color=C_DRAM, lw=2.1, ls=ls, label=lbl)
    quantile_labels = []
    for v, q, label in ((v5, .5, "5 min median ≈ {value:.0f}%"),
                        (v5, .9, "5 min p90 {value:.0f}%"),
                        (v1, .9, "1 h p90 {value:.0f}%")):
        xx, F = np.array(v["x"]), np.array(v["F"])
        i = np.searchsorted(F, q)
        value = 100 * xx[i]
        level = 100 * F[i]
        ax.hlines(level, value / 1.38, value, color=INK, lw=.7, ls=(0, (2, 1.5)), zorder=3)
        ax.vlines(value, level - 8, level, color=INK, lw=.7, ls=(0, (2, 1.5)), zorder=3)
        quantile_labels.append(label.format(value=value))
    ax.text(.035, .94, "\n".join(quantile_labels), transform=ax.transAxes, fontsize=8.2,
            va="top", ha="left", linespacing=1.35)
    ax.set(xscale="log", xlim=(.1, 300), ylim=(0, 100), yticks=[0, 50, 100],
           xlabel="|Δ cluster idle HBM|\n(% of cluster's week mean)", ylabel="CDF of cluster windows")
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.set_xticks([.1, 1, 10, 100], ["0.1%", "1%", "10%", "100%"])
    ax.legend(frameon=False, fontsize=8.2, loc="lower right", handlelength=2, labelspacing=.25)
    ax.set_title("(b)", fontsize=9.2, loc="center", fontweight="bold", pad=4)

    ax = axs[2]
    ax.bar(np.arange(len(vals)), vals, width=.68, color=C_THIRD, edgecolor="#12845b", lw=.65,
           alpha=.82, zorder=2)
    ax.axhline(highest_tested, color="black", lw=.7, ls=(0, (3, 2)), zorder=3)
    ax.text(.02, .97, f"Testbed peak\n{highest_tested:.1f} GB/s", transform=ax.transAxes,
            fontsize=7.8, ha="left", va="top", linespacing=1.15)
    for i, v in enumerate(vals):
        label = f"{v:.0f}" if i == 0 else f"{v:.0f} ({v / vals[0]:.1f}×)"
        ax.text(i, v + 4, label, ha="center", va="bottom", fontsize=8.5, zorder=4)
    ax.set(xlim=(-.5, 2.64), ylim=(0, 275), xticks=np.arange(len(vals)), yticks=[0, 100, 200],
           ylabel="Ingress into one GPU (GB/s)")
    ax.set_xticklabels(configurations)
    ax.set_title("(c)", fontsize=9.2, loc="center", fontweight="bold", pad=4)
    for i, ax in enumerate(axs):
        ax.grid(True, axis="y" if i == 2 else "both", linestyle=(0, (3, 3)), linewidth=.45, color="#999999")
        ax.minorticks_off()
        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_color("black")
            spine.set_linewidth(.6)
        ax.tick_params(labelsize=8, length=2.3, width=.6, pad=2, colors="black")
        ax.xaxis.label.set_size(8.3)
        ax.yaxis.label.set_size(8.3)
    save(fig, "motivation_panels",
         "(a) MaaS trace week, per-instance idle HBM holes, byte-weighted. (b) MaaS trace week, per-cluster idle "
         "HBM change. (c) Hygon testbed node28, measured direct RDMA + xGMI relay into one card. "
         "Dashed line: peak among these measured configurations, 210.8 GB/s.")
    pd.DataFrame({"hole_GiB_upper": x, "share_idle_bytes_le": cum}).to_csv(OUT / "motivation_panel_a.csv", index=False)
    st = {f"idle_bytes_in_holes_smaller_than_{m}": round(s, 4) for m, s in share_below.items()}
    st.update({"cluster_idle_change_5min_p50": None, "relay": relay})
    for k, v in (("5min", v5), ("1h", v1)):
        xx, F = np.array(v["x"]), np.array(v["F"])
        st[f"cluster_idle_change_{k}_p50"] = float(xx[np.searchsorted(F, .5)])
        st[f"cluster_idle_change_{k}_p90"] = float(xx[np.searchsorted(F, .9)])
    print(json.dumps(st))
    return st


if __name__ == "__main__":
    style()
    a = capacity()
    b = panels()
    json.dump({"capacity": {k: float(v) for k, v in a.items()}, "panels": b},
              open(OUT / "motivation_numbers.json", "w"), indent=1)
