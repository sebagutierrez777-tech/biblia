# relanza trabajadores y servidores si no están vivos
cd /home/claude/b3; pgrep -f "bash rend.sh" >/dev/null || (setsid nohup bash rend.sh >> cola.log 2>&1 &)
pgrep -f "bash animq.sh" >/dev/null || (setsid nohup bash animq.sh >> cola.log 2>&1 &)
curl -s -o /dev/null -m 3 localhost:8861 || (cd /home/claude/site && setsid nohup python3 -m http.server 8861 >/dev/null 2>&1 &)
curl -s -o /dev/null -m 3 localhost:8862 || (cd /home/claude/b3/web && setsid nohup python3 -m http.server 8862 >/dev/null 2>&1 &)
sleep 1
