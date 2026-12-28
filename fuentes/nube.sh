# nube.sh: deja en la rama «nube» la app liviana (sin las escenas, que ya están en Cloudflare) para que Cloudflare Pages la publique
cd /home/claude/site || exit 1; export GIT_INDEX_FILE=/tmp/nube.idx; rm -f $GIT_INDEX_FILE
git read-tree HEAD && git rm -rq --cached img/esc .github 2>/dev/null
printf "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Content-Security-Policy: frame-ancestors 'self'; object-src 'none'; base-uri 'none'\n  X-Frame-Options: SAMEORIGIN\n  Strict-Transport-Security: max-age=31536000\n  Permissions-Policy: camera=(), geolocation=(), payment=(), usb=()\n/img/*\n  Cache-Control: public, max-age=86400\n/data/*\n  Cache-Control: public, max-age=3600\n" > /tmp/_headers
git update-index --add --cacheinfo 100644,$(git hash-object -w /tmp/_headers),_headers
T=$(git write-tree); C=$(echo "App $(git log -1 --format=%s)" | git commit-tree $T); unset GIT_INDEX_FILE
[ "$1" = local ] && { rm -rf /tmp/nube; mkdir /tmp/nube; git archive $C | tar -x -C /tmp/nube; find /tmp/nube -type f | wc -l; du -sh /tmp/nube; exit; }
git push -qf origin $C:refs/heads/nube && echo "nube $C"
