# delq.sh "μήνυμα" id…: διαγράφει διπλές (με αντίγραφο) αφού τελειώσουν οι δημοσιεύσεις στην ουρά, και κάνει commit
cd /home/user/eisatopon-next/blog-tools; export PYTHONPATH=.; m=$1; shift
exec 9>/tmp/claude-0/s/436192197584/scratchpad/q/pub.lock; flock 9
python3 session-tools/delbk.py "$@" | awk '{print $2}' | sort | uniq -c
cp /tmp/claude-0/s/436192197584/scratchpad/audit/gri/images_todo*.txt session-tools/gri/
git add -A ..; git commit -qm "$m

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016yABAeVC7rMmNGbhoaupju"; git push -q origin claude/charming-fermi-71ki57 2>&1 | grep -v remote; git status -sb | head -2
