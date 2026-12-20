#!/bin/bash
# usage: lxdl.sh <batch> : κατεβάζει τις εικόνες latexrender (όνομα = md5 του TeX) με curl
D=/tmp/claude-0/s/436192197584/$1i/lx
for r in 1 2 3 4 5 6; do while read k u; do h=$(basename $u .png); f=$D/${k}_$h.png; [ -s $f ] && continue; u2=$(echo "$u" | sed "s#://mathematica#://www.mathematica#;s#^http:#https:#"); curl -sL --max-time 30 -A 'eisatopon-image-research/1.0' -o $f "$u2"; file $f | grep -q PNG || rm -f $f; sleep 4; done < $D/list.txt; done
n=0; while read k u; do h=$(basename $u .png); [ -s $D/${k}_$h.png ] || n=$((n+1)); done < $D/list.txt; echo lx missing $n
