set -e; cd /tmp/kt/mg; python3 ruta104b.py | grep "aislada\|mal"; python3 r104.py | tail -1 | cut -c1-90; python3 /tmp/rz/comp104.py | grep "UM\|union\|media"
