# nube.sh: deja en la rama «nube» la app liviana (sin las escenas, que ya están en Cloudflare) para que Cloudflare Pages la publique
cd /home/claude/site || exit 1; export GIT_INDEX_FILE=/tmp/nube.idx; rm -f $GIT_INDEX_FILE
git read-tree HEAD && git rm -rq --cached img/esc .github 2>/dev/null
T=$(git write-tree); C=$(echo "App $(git log -1 --format=%s)" | git commit-tree $T); unset GIT_INDEX_FILE
[ "$1" = local ] && { rm -rf /tmp/nube; mkdir /tmp/nube; git archive $C | tar -x -C /tmp/nube; find /tmp/nube -type f | wc -l; du -sh /tmp/nube; exit; }
git push -qf origin $C:refs/heads/nube && echo "nube $C"
