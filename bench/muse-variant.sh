#!/bin/bash
L=$1; P=$2; MF=$3; shift 3
O=$(realpath ${OUT:-$PWD}); B=$(cd "$(dirname "$0")" && pwd)
cd /root/dev/ninfer
N=$(ls -d bin/ninfer-linux*/ | head -1)
CUDA_DEVICE_ORDER=PCI_BUS_ID $N/ninfer-serve models/$MF --model-id muse-glimmer --host 127.0.0.1 --port $P --max-context ${CTX:-262144} --structured-output "$@" > $O/$L.log 2>&1 &
S=$!
stop(){ kill $S 2>/dev/null; for i in $(seq 40); do kill -0 $S 2>/dev/null || return 0; sleep 1; done; echo "SERVER_STUCK $S" | tee -a $O/$L.txt; exit 3; }
ok=0
for i in $(seq 1 150); do curl -sf -m 2 http://127.0.0.1:$P/v1/models >/dev/null && { ok=1; break; }; kill -0 $S 2>/dev/null || break; sleep 2; done
R=$O/$L.txt
echo "## $L | $*" > $R
if [ $ok = 0 ]; then echo "START FAIL" >> $R; tail -5 $O/$L.log >> $R; cat $R; stop; exit 1; fi
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | tr "\n" ";" >> $R; echo >> $R
grep -E "WARN|ERROR|prompt chunks|tensor parallel over|drafter, up to|cubla|lossy|route" $O/$L.log | cut -c1-420 >> $R
idle(){ echo "idle $1" >> $R; for i in $(seq 33); do echo "$((i*10))s $(nvidia-smi --query-gpu=index,pstate,power.draw,clocks.sm,clocks.mem --format=csv,noheader | tr '\n' ';')" >> $R; sleep 10; done; }
export U=http://127.0.0.1:$P/v1/chat/completions M=muse-glimmer
[ -n "$IDLE" ] && idle start
for i in ${REP-1 2}; do python3 $B/dec.py 2>&1 | tr "\n" " " >> $R; echo >> $R; done
if [ "${PF:-1}" = 1 ]; then nvidia-smi dmon -s tu -d 1 -o T > $O/$L-dmon.txt & DM=$!; python3 $B/pf.py >> $R 2>&1; kill $DM
for g in 0 1; do awk -v g=$g '$2==g{if($3+0>m)m=$3+0; s+=$3; u+=$5; n++} END{if(n)print "gpu"g" rx max",m,"avg",int(s/n),"MB/s, sm util avg",int(u/n)}' $O/$L-dmon.txt >> $R; done; fi
[ "${LONG:-1}" = 1 ] && python3 $B/ctx.py >> $R 2>&1
[ -n "$IDLE" ] && idle after
grep -E " (WARN|ERROR) " $O/$L.log | sort | uniq -c | head -5 | cut -c1-300 >> $R
stop
cat $R
