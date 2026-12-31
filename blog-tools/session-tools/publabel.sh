# publabel.sh <b> <p> [επιπλέον ids προς διαγραφή…] : divfix, golive, διαγραφή διπλοτύπων/νεκρών, έλεγχος σελίδων
b=$1; p=$2; shift 2
python3 session-tools/divfix.py $b; bash session-tools/golive.sh $b | tee $S/gl_$b.txt; grep -q "bad \[\]" $S/gl_$b.txt || { echo "ΔΕΝ ΔΗΜΟΣΙΕΥΤΗΚΕ (token;)"; exit 1; }
python3 session-tools/dupdel.py ${p}_dup.txt $p > $S/d_$p.txt
for x in "$@"; do echo $x >> $S/d_$p.txt; python3 - $p $x <<'P'
import json,sys,os
f=f'batches/misc/{sys.argv[1]}_dels.json';d=json.load(open(f)) if os.path.exists(f) else []
d.append(sys.argv[2]);json.dump(d,open(f,'w'))
P
done
echo "προς διαγραφή $(wc -w < $S/d_$p.txt)"; [ -s $S/d_$p.txt ] && xargs -P3 -n4 python3 session-tools/delbk.py < $S/d_$p.txt 2>&1 | grep -c TRASHED
timeout 400 bash session-tools/pages.sh $b | cut -c1-230
