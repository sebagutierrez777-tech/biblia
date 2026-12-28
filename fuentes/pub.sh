# pub.sh NNN "mensaje"
cd /home/claude/b3
python3 /home/claude/b3/qsmapa.py && python3 /home/claude/b3/mkpas.py && python3 /home/claude/b3/partir.py && python3 /home/claude/b3/jesc.py && python3 /home/claude/b3/sonmap.py | tail -1 || exit 1
python3 /home/claude/b3/csp.py || exit 1
cd /home/claude/site; sed -i "s/biblia-shell-v[0-9]*/biblia-shell-v$1/" sw.js; for f in estudio/*.json; do python3 -m json.tool $f >/dev/null || { echo BAD $f; exit 1; }; done
git add -A && git commit -qm "v$1: $2

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01ARXXFB2p2QqkyGhXfj9V5J" && git pull -q --rebase origin main && git push -q origin main || { echo "NO SE PUBLICO: revisar main"; exit 1; }; git status -sb | head -1; git log --oneline | head -1; cp /home/claude/b3/*.py /home/claude/b3/*.sh /home/claude/b3/respaldo/
