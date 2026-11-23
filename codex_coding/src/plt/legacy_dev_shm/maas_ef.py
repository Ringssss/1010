from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image
root=Path('/home/zhujianian/osdi')
frame=pd.read_csv(root/'MaaS_fleet_memory_usage.csv')
assert len(frame)==2016 and np.allclose(np.diff(frame.hour),1/12)
for f in Path('/dev/shm').glob('arial*.ttf'): font_manager.fontManager.addfont(f)
mpl.rcParams.update({'font.family':'Arial','font.size':9,'pdf.fonttype':42,'axes.linewidth':.7,'axes.axisbelow':True})
fig,axs=plt.subplots(1,2,figsize=(5.2,2.27),sharey=True)
fig.subplots_adjust(left=.15,right=.98,bottom=.23,top=.72,wspace=.17)
for ax,(title,col) in zip(axs,[('GPU memory (e)','gpu_memory_used_PiB'),('Host DRAM (f)','host_memory_used_PiB')]):
 v=frame[col];peak=v.max()
 ax.plot(frame.hour,v/peak,lw=.78,color='#FF8656')
 ax.set(xlim=(-2,170),ylim=(0,1.04),xticks=[0,84,168],yticks=[0,.5,1],yticklabels=['0.0','0.5','1.0'],xlabel='Time (hours)')
 ax.grid(True,ls=(0,(1.6,2.4)),lw=.55,color='#888888')
 ax.spines['top'].set_visible(False)
 ax.tick_params(length=2.5,pad=2)
 ax.set_title(title,fontsize=11,fontweight='bold',y=1.15,pad=0)
 ax.text(.5,1.035,f'Fleet peak {peak:.2f} PiB',transform=ax.transAxes,ha='center',va='bottom',fontsize=9)
axs[0].set_ylabel('Fleet usage / weekly peak')
out=root/'MaaS_fleet_memory_weekly_peaks'
for ext in ['png','pdf']:fig.savefig(out.with_suffix('.'+ext),dpi=600)
img=Image.open(out.with_suffix('.png')); print(img.size,img.info.get('dpi'));img.thumbnail((780,340));img.save('/dev/shm/maas_ef_preview.png')
