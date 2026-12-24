import sys,json,numpy as np
sys.path[:0]=['/tmp/kt']
from PIL import Image
import ik
RP='/home/claude/pokeemeraldTest/'; LAY={l['name'].replace('_Layout',''):l for l in json.load(open(RP+'data/layouts/layouts.json'))['layouts'] if l.get('layout_version')=='frlg'}
def grid(n): l=LAY[n]; return np.fromfile(RP+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])&1023
SEC={1:['PalletTown'],2:['ViridianCity','Route2','Route22'],3:['PewterCity'],4:['CeruleanCity','Route5','Route25'],5:['LavenderTown','Route10'],6:['VermilionCity','Route11'],7:['CeladonCity','Route16','Route18'],8:['FuchsiaCity','Route15','SafariZone_Center'],9:['CinnabarIsland'],10:['IndigoPlateau_Exterior'],11:['SaffronCity_Connection'],58:['OneIsland','TwoIsland','ThreeIsland'],61:['SevenIsland','SixIsland','FourIsland'],38:[]}
if __name__=='__main__':
    for n,ms in SEC.items():
        B=ik.build(n); ik.atlas(B,640,1024,f'/tmp/m/ik_at{n}.png')
        for m in ms:
            g=grid(m); o=Image.new('RGB',(g.shape[1]*16,g.shape[0]*16),'#f0f')
            mal=0
            for y,x in np.ndindex(*g.shape):
                b=B.get(int(g[y,x])); mal+=b is None
                if b: o.paste(b,(x*16,y*16))
            o.save(f'/tmp/m/ik_{m}.png'); print(n,m,o.size,'faltan',mal)
