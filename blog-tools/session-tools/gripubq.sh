# gripubq.sh K…: δημοσιεύει πακέτα Γρίφων ένα ένα· περιμένει όποια δημοσίευση τρέχει ήδη (κλείδωμα) και κάνει commit
cd /home/user/eisatopon-next/blog-tools; export PYTHONPATH=.
exec 9>/tmp/claude-0/s/436192197584/scratchpad/q/pub.lock; flock 9
for k in "$@"; do bash session-tools/gripub.sh $k 2>&1 | cut -c1-230; done
