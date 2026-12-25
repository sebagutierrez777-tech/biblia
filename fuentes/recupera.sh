# recupera.sh clave modo: vuelve a sacar de GitHub el video original de una escena
cd /tmp/taller; for r in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep salida-r | sort -t r -k3 -V -r); do git cat-file -e $r:$1-$2.mp4 2>/dev/null && { git show $r:$1-$2.mp4 > /home/claude/b3/web/img/esc/$1-$2.mp4; rm -f /home/claude/b3/fin/$1.$2.l; echo "$1-$2 de $r"; break; }; done
