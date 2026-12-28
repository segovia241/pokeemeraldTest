set -e
export ESTACION=verano VERDE=3 SALTO=17 PIEDRA=C2
cd /tmp/rz; python3 saca3.py >/dev/null; python3 compila2.py | grep "tiles\|caben\|cueva\|medio"; python3 ver_5.py
cd /home/claude/pokeemeraldTest; python3 /tmp/rz/escribe2.py c4bfd5ef81 | tail -1; python3 /tmp/rz/escribe_p.py; python3 /tmp/rz/escribe_104.py; git apply /tmp/rz/mata2.patch; sed -i "s/optionsTextSpeed = OPTIONS_TEXT_SPEED_MID/optionsTextSpeed = OPTIONS_TEXT_SPEED_FAST/" src/new_game.c; python3 tools/kuronia/valle/world/write_center.py | tail -1; python3 tools/kuronia/eventos/eventos.py aplicar | grep -v bien || true; python3 tools/kuronia/bw_people/roles.py | tail -1; python3 tools/kuronia/valle/world/nature_palette.py | tail -1; make -j3 >/tmp/m/make.log 2>&1 || (tail -20 /tmp/m/make.log; exit 1)
