# espera.sh NN : espera hasta 580 s a que la tanda tNN esté completa
cd /home/claude/b3; bash arriba.sh; for i in $(seq 1 57); do [ -z "$(bash pubt.sh $1 ver)" ] && { echo COMPLETA $1; break; }; sleep 9; done; tail -1 cola.log; bash pubt.sh $1 ver | wc -l; ls fin/*.falla fin/*.am 2>/dev/null
