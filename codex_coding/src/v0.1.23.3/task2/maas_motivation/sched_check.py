import hashlib, json, sys, time
sys.path.insert(0, "/home/zhujianian/zhujianian/fluidckpt_zjn/codex_coding/src/v0.1.23.3/task2/live_graph/pool")
import maas3_run as M
M.apply_catalog("big")
kinds = list(M.KIND_W)
for i in range(4):
    t = json.load(open(f"/home/zhujianian/zhujianian/fluidckpt_zjn/codex_coding/results/v0.1.23.3/task2/maas_replay/events16_part{i}.json"))
    t0 = time.time()
    s = M.make_trace_schedule(t["segments"], 1, 2.0, 40, kinds, ["node28", "node29", "node30"], 56, 8)
    print(i, len(s), "events", round(time.time() - t0, 2), "s sha", hashlib.sha256(json.dumps(s, sort_keys=True).encode()).hexdigest()[:12])
