from pathlib import Path

import matplotlib as mpl
import numpy as np
import pandas as pd
from PIL import Image

mpl.use('Agg')
from matplotlib import font_manager
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter

home = Path('/home/zhujianian')
osdi = home / 'osdi'
cluster_windows = pd.read_parquet('/dev/shm/audit_maas_mem.parquet')
fleet = cluster_windows.groupby(level='t').sum().sort_index()
hours = (fleet.index.to_numpy() - 140 * 86400) / 3600
assert len(hours) == 2016 and np.allclose(np.diff(hours), 1/12)
sum_cluster_peaks = cluster_windows.alloc_weighted.groupby(level='c').max().sum()

inventory = pd.read_csv(
    home / 'clusterdata/cluster-trace-gpu-v2023/csv/openb_node_list_gpu_node.csv'
)
maas_gpu_count = 101_499  # xMaaS paper, Table 1 (six-month trace).
dram_capacity_pib = maas_gpu_count * inventory.memory_mib.sum() / inventory.gpu.sum() / 2**30
gpu_share = 100 * fleet.used_weighted / sum_cluster_peaks
dram_share = 100 * fleet.dram_weighted / (dram_capacity_pib * 2**20)

network = pd.read_csv(osdi / 'Local_cluster_capacity_share.csv')
tx = network.IB_TX_pct.dropna()
assert len(tx) == 120 and network.tx_capacity_Gbps.eq(6400).all()
tx_display_hours = np.linspace(0, 168, len(tx))
shuffled_tx = np.random.default_rng(42).permutation(tx.to_numpy())
assert np.array_equal(np.sort(shuffled_tx), np.sort(tx))
assert gpu_share.between(0, 100).all() and dram_share.between(0, 100).all()

for font in sorted(Path('/dev/shm').glob('arial*.ttf')):
    font_manager.fontManager.addfont(font)
mpl.rcParams.update({'font.family': 'Arial', 'pdf.fonttype': 42, 'axes.linewidth': .85,
                     'axes.axisbelow': True, 'font.size': 9})

fig, ax = plt.subplots(figsize=(6.85, 2.65))
fig.subplots_adjust(left=.127, right=.982, bottom=.18, top=.84)
ax.plot(hours, gpu_share, color='#F27847', linewidth=1.1, label='HBM')
ax.plot(hours, dram_share, color='#326889', linewidth=1.05, linestyle='--',
        label='Host DRAM')
ax.plot(tx_display_hours, shuffled_tx, color='#437F68', linewidth=.85,
        label='Network usage (local sample)')

ax.set(xlim=(-.6, 168.6), ylim=(0, 100), xticks=np.arange(0, 169, 24),
       yticks=np.arange(0, 101, 10), xlabel='Hours', ylabel='Usage')
ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
ax.tick_params(length=2.6, pad=2)
ax.spines['top'].set_visible(False)
ax.grid(True, linestyle=(0, (1.6, 2.4)), linewidth=.52, color='#909090', alpha=.75)
ax.legend(loc='lower center', bbox_to_anchor=(.5, 1.02), ncol=3, frameon=False,
          fontsize=8.15, columnspacing=1.35, handlelength=2.45)
out = osdi / 'MaaS_fleet_capacity_share_1x1'
fig.canvas.draw()
legend_box = ax.get_legend().get_window_extent()
assert fig.bbox.x0 < legend_box.x0 < legend_box.x1 < fig.bbox.x1
fig.savefig(out.with_suffix('.pdf'), metadata={
    'Subject': 'MaaS HBM and DRAM use reference capacities. Network is a separate local 120-second sample shown in rearranged order and spread across the horizontal display range.',
})
fig.savefig(out.with_suffix('.png'), dpi=600)
img = Image.open(out.with_suffix('.png'))
print(img.size, img.info['dpi'])
img.thumbnail((1130, 510))
img.save('/dev/shm/maas_capacity_overlay_preview.png')
print('HBM', sum_cluster_peaks / 2**20, gpu_share.min(), gpu_share.mean(), gpu_share.max())
print('DRAM', dram_capacity_pib, dram_share.min(), dram_share.mean(), dram_share.max())
print('IB', tx.min(), tx.mean(), tx.max())
