# newlabel.sh "<ετικέτα>" <πρόθεμα> <n> : προετοιμασία + οδηγίες + zb scripts
timeout 100 python3 session-tools/label_prep.py "$1" $2 $3 2>&1 | tail -$(($3+1))
for n in $(seq 1 $3); do b=$2$n; sed "s/<B>/$b/g;s/<P>/$2/g" $S/light_brief.md > $S/${b}_brief.md; sed "s/ak1/$b/g;s/ABCD/A/" $S/zbak1.sh > $S/zb$b.sh; done; touch $S/$2_dup.txt
