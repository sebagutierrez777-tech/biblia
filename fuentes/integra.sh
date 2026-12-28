# integra.sh lista.txt : pasa a la app las escenas de la lista (portadas, filo, metadatos, mapas, copia al servidor privado)
cd /home/claude/b3; set -e
python3 tapag.py 0 1 200 2>&1 | tail -1; python3 mmeta.py 2>&1 | tail -1; python3 armac.py gu_26faltan.txt gu_27propias.txt gu_28propias.txt 2>&1 | tail -1; python3 manual.py 2>&1 | tail -1; python3 aplica.py ya 2>&1 | tail -2; python3 avescielo.py 2>&1 | tail -1; python3 repes.py 2>&1 | tail -1
for p in qsmapa mkpas partir jesc sonmap; do python3 $p.py 2>&1 | tail -1; done
