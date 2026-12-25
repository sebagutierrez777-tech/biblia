# $1 video, $2 crop WxH+X+Y : 6 cuadros
rm -f /tmp/f_*.png; ffmpeg -y -loglevel error -i $1 -vf "select='not(mod(n\,16))',crop=$2,scale=iw*1.6:-1,tile=3x2" -vsync 0 -frames:v 1 /home/claude/b3/v.png
