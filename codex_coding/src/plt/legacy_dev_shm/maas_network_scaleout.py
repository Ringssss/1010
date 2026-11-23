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
cluster_peaks = cluster_windows.alloc_weighted.groupby(level='c').max()
sum_cluster_peaks = cluster_peaks.sum()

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
local_gpu_count = 32
sample_bytes_per_gib = 2**30
local_hbm_per_gpu = network.hbm_used_bytes.mean() / sample_bytes_per_gib / local_gpu_count
local_dram_per_gpu = (network.dram_bytes - network.dram_available_bytes).mean() / sample_bytes_per_gib / local_gpu_count
domain_weights = cluster_peaks.to_numpy() / sum_cluster_peaks

# Replicate network capacity and baseline traffic per GPU. Remote cluster
# weights use their observed allocation peaks as a capacity proxy.
rng = np.random.default_rng(42)
domain_samples = rng.choice(tx.to_numpy(), size=(len(hours), len(domain_weights)))
network_constant = domain_samples @ domain_weights
network_hbm = network_constant * fleet.used_weighted.to_numpy() / (maas_gpu_count * local_hbm_per_gpu)
network_dram = network_constant * fleet.dram_weighted.to_numpy() / (maas_gpu_count * local_dram_per_gpu)
assert np.all((network_hbm >= 0) & (network_hbm <= 100))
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
ax.plot(hours, network_hbm, color='#437F68', linewidth=.85,
        label='Network usage (scale-out)')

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
    'Subject': 'MaaS memory uses reference capacities. Network scale-out assumes the Janus replay link capacity per GPU, independent cluster variation, and traffic proportional to observed fleet HBM in use.',
})
fig.savefig(out.with_suffix('.png'), dpi=600)
img = Image.open(out.with_suffix('.png'))
print(img.size, img.info['dpi'])
img.thumbnail((1130, 510))
img.save('/dev/shm/maas_capacity_overlay_preview.png')
print('HBM', sum_cluster_peaks / 2**20, gpu_share.min(), gpu_share.mean(), gpu_share.max())
print('DRAM', dram_capacity_pib, dram_share.min(), dram_share.mean(), dram_share.max())
for label, series in (
    ('HBM', gpu_share), ('DRAM', dram_share), ('fixed per GPU', network_constant),
    ('HBM scaled', network_hbm), ('DRAM scaled', network_dram),
):
    p5, p95 = np.quantile(series, [.05, .95])
    print(f'{label}: mean {np.mean(series):.3f}, P5 {p5:.3f}, P95 {p95:.3f}, spread {p95-p5:.3f} pp, min/max {np.min(series):.3f}/{np.max(series):.3f}')
print('Reference capacity Pb/s', network.tx_capacity_Gbps.iloc[0] / local_gpu_count * maas_gpu_count / 1e6)
print('Effective independent clusters', 1 / np.sum(domain_weights**2))
pd.DataFrame({
    'hour': hours,
    'hbm_usage_pct_of_reference_capacity': gpu_share.to_numpy(),
    'dram_usage_pct_of_reference_capacity': dram_share.to_numpy(),
    'network_pct_constant_traffic_per_gpu': network_constant,
    'network_pct_traffic_proportional_to_hbm_in_use': network_hbm,
    'network_pct_traffic_proportional_to_dram_in_use': network_dram,
}).to_csv(out.with_suffix('.csv'), index=False)
