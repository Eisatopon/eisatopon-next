# buildchk.sh <b> : χτίσιμο + έλεγχοι πριν τη δημοσίευση
b=$1; bash $S/zb$b.sh 2>&1 | grep -E 'Error|assert|built|DMG|ERR|HTTP|IMG' | cut -c1-220
[ -n "$NOEMB" ] || python3 session-tools/imgembed.py $b 2>&1 | tail -4 | cut -c1-200
grep -q 'IMGFIX={}' $S/_cfg_$b.py || bash $S/zb$b.sh 2>&1 | grep -E 'Error|assert|built'
for c in "post2.py $b" "coverdims.py $b 380" "extimg.py $b" "gifslim.py $b"; do f=${c%% *}; p=session-tools/$f; [ -f $p ] || p=$S/$f; echo "-- $f"; timeout 50 python3 $p ${c#* } 2>&1 | grep . | tail -5 | cut -c1-200; done
python3 $S/chkb.py $b | tail -12 | cut -c1-220
