#!/usr/bin/env bash
# MaaS-trace replay campaign (2026-11-21): 43 clusters x {peak, trough, surge} 6-hour periods of
# the Alibaba MaaS trace (maas_slices.py events --per-slice 16 --chunks 4), each with trace-aligned
# tenant pressure and one composite emergency; fluidpool_v2 vs Janus-style vs SGLang-style on the
# four nodes. Chunks run one after another, each with fresh daemons and a frozen source snapshot;
# after each chunk the merged tables over all finished chunks are rewritten.
#   run_maas_replay.sh <campaign_dir> <events_prefix>     (events_prefix_part{0..3}.json)
set -u
C=${1:?campaign dir}; E=${2:?events prefix}
REPO=/home/zhujianian/zhujianian/fluidckpt_zjn
P=$REPO/codex_coding/src/v0.1.23.3/task2/live_graph/pool
mkdir -p "$C"
LOG=$C/campaign.log
say() { echo "$(date +'%F %T') $*" | tee -a "$LOG"; }
for i in 0 1 2 3; do
  O=$C/part$i
  if grep -q "all done" "$O/progress.log" 2>/dev/null; then say "part$i already done"; continue; fi
  mkdir -p "$O/daemon_logs"
  NODED_ARGS="--arena-gib 48" bash "$P/pool_ctl.sh" start "$O/daemon_logs" > /dev/null
  timeout 300 bash -c "until [ \$(grep -l '\"serving\"' $O/daemon_logs/noded_node*.log 2>/dev/null | wc -l) -ge 4 ]; do sleep 3; done" \
    || { say "FAIL: daemons for part$i"; exit 1; }
  say "start part$i ($E""_part$i.json)"
  SYSTEMS="fluidpool_v2 janus sglang" bash "$P/run_maas3_frozen.sh" "$O" --events "$E""_part$i.json" --seed 1 \
    --warm-arenas 60 > "$O/driver.log" 2>&1
  say "done part$i: $(tail -1 $O/progress.log)"
  python3 -I "$P/merge_replay.py" "$C" > "$C/merge_stdout.log" 2>&1 && say "merged tables updated"
done
bash "$P/pool_ctl.sh" stop > /dev/null
say "campaign done"
