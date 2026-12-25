# esperag.sh 70,71 : baja de GitHub hasta que esas tandas estén completas (máx 9.5 min)
cd /home/claude/b3; for i in $(seq 1 9); do r=$(bash trae.sh | tail -1); [ -z "$(bash pubt.sh $1 ver)" ] && { echo COMPLETA; break; }; sleep 56; done; date +%H:%M; echo "$r"; bash pubt.sh $1 ver | wc -l; ls fin/*.falla fin/*.am 2>/dev/null
