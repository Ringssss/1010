from pathlib import Path
import time,json,sys,re,socket
root=Path('/sys/class')
cards=list(root.glob('drm/card[0-9]*/device/mem_info_vram_total'))
ports=[p for p in root.glob('infiniband/*/ports/*') if 'ACTIVE' in (p/'state').read_text()]
assert len(cards)==8 and len(ports)==4
def number(p): return int(p.read_text())
for i in range(121):
 target=float(sys.argv[1])+i
 time.sleep(max(0,target-time.time()))
 mem=dict(re.findall(r'^(MemTotal|MemAvailable):\s+(\d+)',Path('/proc/meminfo').read_text(),re.M))
 print(json.dumps([i,time.time(),socket.gethostname(),sum(number(p) for p in cards),sum(number(p.with_name('mem_info_vram_used')) for p in cards),int(mem['MemTotal'])*1024,int(mem['MemAvailable'])*1024,sum(float((p/'rate').read_text().split()[0]) for p in ports),sum(number(p/'counters/port_xmit_data')*4 for p in ports)]),flush=True)
