import subprocess, time, os, sys
env = dict(os.environ, SDL_AUDIODRIVER='dummy')
def shot(n): subprocess.run(['import', '-window', 'root', 'm4/' + n + '.png'])
def key(k, hold=0.2, after=0.33):
    subprocess.run(['xdotool', 'keydown', k]); time.sleep(hold); subprocess.run(['xdotool', 'keyup', k]); time.sleep(after)
subprocess.Popen(['/usr/games/mgba', '-3', 'exp.gba'], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(float(sys.argv[2]) if len(sys.argv) > 2 else 10)
names = {'U': 'Up', 'D': 'Down', 'L': 'Left', 'R': 'Right'}
n = 0
for tok in sys.argv[1].split(','):
    if tok in names: key(names[tok], 0.28, 0.35)
    elif tok == 'A': key('x'); time.sleep(0.8)
    elif tok == 'B': key('z'); time.sleep(0.8)
    elif tok == 'S': key('Return'); time.sleep(0.8)
    elif tok == 'T': key('a'); time.sleep(1.0)
    elif tok.startswith('w'): time.sleep(float(tok[1:]))
    elif tok == 'K': key('Return'); time.sleep(0.8)
    elif tok == 'E': key('BackSpace'); time.sleep(0.8)
    elif tok == 'd': key('Down', 0.03, 0.0)
    elif tok == '!': shot('u%02d' % n); n += 1
