# pubchk.sh <batch> <tag>: δημοσίευση + έλεγχος σελίδων (quick, flex, mob)
cd /home/user/eisatopon-next/blog-tools
bash session-tools/pub.sh $1 $2 2>&1 | grep -v GONE | cut -c1-110; python3 session-tools/urls.py $1 | tail -1
(timeout 200 node session-tools/quick.js batches/$1/urls.json)& (timeout 200 node session-tools/flex.js batches/$1/urls.json)& timeout 200 node session-tools/mob.js batches/$1/urls.json; wait
