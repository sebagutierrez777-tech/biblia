cd /home/claude/b3; for n in "$@"; do [ -f mov/$n.npz ] || OMP_NUM_THREADS=1 python3 mov.py $n 2>&1 | grep "OK\|BAD\|Error" ; done
