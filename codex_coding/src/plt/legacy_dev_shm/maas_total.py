from pathlib import Path
import pandas as pd, numpy as np, pyarrow.parquet as pq
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image
H=Path('/home/zhujianian')
alloc=pd.read_parquet(next(H.glob('zhujianian/fluidckpt_zjn/.local_artifacts/_week_alloc.parquet'))).set_index('instance_id').alloc_per_gpu
result=np.zeros((2016,4))
cols=['time_s','instance_id','gpu_count','gpu_mem_util','mem_usage']
for f in sorted((H/'clusterdata/cluster-trace-v2026-maas/data/instance_week_5min').glob('*.parquet')):
 for b in pq.ParquetFile(f,read_dictionary=['instance_id']).iter_batches(batch_size=500000,columns=cols):
  ids=b.column(1)
  import pyarrow as pa
  if not pa.types.is_dictionary(ids.type):ids=ids.dictionary_encode()
  apg=alloc.reindex(ids.dictionary.to_pylist()).to_numpy()[ids.indices.to_numpy()]
  ts=(b.column(0).to_numpy(zero_copy_only=False)-140*86400)//300;g=b.column(2).to_numpy(zero_copy_only=False);v=b.column(3).to_numpy(zero_copy_only=False);m=b.column(4).to_numpy(zero_copy_only=False)
  ok=np.isfinite(apg)&(apg>0)&(g>0)&np.isfinite(v)&np.isfinite(m)&(m>=0)
  idx=ts[ok]
  for j,w in enumerate([apg[ok]*g[ok]*np.clip(v[ok],0,100)/100,m[ok],None]):
   result[:,j]+=np.bincount(idx,weights=w,minlength=2016)
  result[:,3]+=np.bincount(ts,minlength=2016)
 print(f.stem,flush=True)
assert (result[:,2]>0).all()
h,d=(result[:,:2]/1024**2).T;t=np.arange(2016)/12
base=H/'osdi/MaaS_fleet_memory_usage'
pd.DataFrame(dict(hour=t,gpu_memory_used_PiB=h,host_memory_used_PiB=d,matched_rows=result[:,2].astype(int),total_rows=result[:,3].astype(int))).to_csv(base.with_suffix('.csv'),index=False)
for f in Path('/dev/shm').glob('arial*.ttf'):font_manager.fontManager.addfont(f)
mpl.rcParams.update({'font.family':'Arial','pdf.fonttype':42,'font.size':10,'axes.linewidth':.75})
fig,ax=plt.subplots(figsize=(7.2,2.75));fig.subplots_adjust(left=.105,right=.985,bottom=.20,top=.84)
ax.plot(t,h,color='#296993',lw=1.1,label='GPU memory (estimated)')
ax.plot(t,d,color='#B96029',ls='--',lw=1.15,label='Host DRAM')
ax.set(xlim=(0,168),xticks=np.arange(0,169,24),ylim=(0,max(h.max(),d.max())*1.08),xlabel='Hours from start of trace week',ylabel='Fleet memory in use (PiB)')
ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',lw=.5,color='#D5DADE');ax.set_axisbelow(True)
ax.legend(loc='lower center',bbox_to_anchor=(.5,1),ncol=2,frameon=False)
for ext in ['pdf','png']:fig.savefig(base.with_suffix('.'+ext),dpi=600)
print('matched',result[:,2].sum()/result[:,3].sum(),'min/mean/max',[(v.min(),v.mean(),v.max()) for v in [h,d]],Image.open(base.with_suffix('.png')).size,flush=True)
