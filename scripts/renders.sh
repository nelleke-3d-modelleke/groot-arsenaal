#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "geheel 200,40 -.05 1700x1150" "recht 190,46 -.05 1900x1000" "poort 200,46 -.05 1500x1200" "wapen 218,46 0 1500x1200" "vensters 195,42 -.05 1500x1150" "dakkapel 200,42 -.1 1500x1150" "kopgevel 140,38 -.05 1600x1150" "hek 140,40 -.05 1600x1150" "westgevel 275,35 0 1500x1150" "plein 75,35 0 1600x1150" "poort_plein 75,40 0 1500x1200" "lucht 200,45 -.1 1700x1250" "dak 160,42 -.1 1600x1150" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-64} >/dev/null 2>&1 && echo $0'
