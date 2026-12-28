"""Black and White's people for the game's, from the sheet Noom sent (friendly_characters.png, ripped by Barubary).
Cells of 32x32; each person: rows back, front, left, right; standing and one or two steps. SITIO: game's id -> (column, row, columns, Spanish name)."""
import os; import numpy as np; from PIL import Image
A=os.path.dirname(os.path.abspath(__file__)); H=Image.open(A+'/friendly_characters.png').convert('RGB'); G=np.array(H)
SITIO={
'LITTLE_BOY':(3,0,2,'Niño'),'LITTLE_GIRL':(5,0,2,'Niña'),'TWIN':(20,0,2,'Gemelas'),'BOY_1':(7,0,2,'Chico 1'),'BOY_2':(28,0,3,'Chico 2'),'BOY_3':(30,9,2,'Mochilero'),'YOUNGSTER':(9,0,2,'Joven'),'SCHOOL_KID_M':(11,0,2,'Estudiante'),'RICH_BOY':(13,0,3,'Niño bien'),'BUG_CATCHER':(25,53,2,'Cazabichos'),
'GIRL_1':(16,0,2,'Chica 1'),'GIRL_2':(3,5,2,'Chica 2'),'GIRL_3':(10,53,2,'Chica 3'),'LASS':(18,0,2,'Chica joven'),'CAMPER':(2,9,2,'Campista'),'PICNICKER':(4,9,2,'Dominguera'),'GAMEBOY_KID':(16,13,2,'Niño de la consola'),
'WOMAN_1':(7,5,2,'Mujer 1'),'WOMAN_2':(22,0,3,'Dama'),'WOMAN_3':(13,5,2,'Mujer 3'),'WOMAN_4':(5,5,2,'Mujer 4'),'WOMAN_5':(23,5,2,'Entrenadora guay'),'BEAUTY':(10,13,3,'Belleza'),'POKEFAN_F':(15,5,2,'Pokéfan ella'),'EXPERT_F':(19,5,2,'Anciana'),'OLD_WOMAN':(22,9,3,'Señora mayor'),
'MAN_1':(11,5,2,'Hombre 1'),'MAN_2':(27,5,2,'Hombre 2'),'MAN_3':(21,5,2,'Entrenador guay'),'MAN_4':(25,0,3,'Hombre 4'),'MAN_5':(20,30,3,'Hombre 5'),'FAT_MAN':(0,5,3,'Gordito'),'POKEFAN_M':(9,5,2,'Pokéfan él'),'EXPERT_M':(17,5,2,'Anciano'),'OLD_MAN':(17,17,2,'Señor mayor'),'GENTLEMAN':(20,9,2,'Caballero'),
'BLACK_BELT':(25,9,3,'Karateka'),'PSYCHIC_M':(13,60,3,'Médium'),'MANIAC':(25,5,2,'Pokémaníaco'),'SWIMMER_M':(10,9,3,'Nadador'),'SWIMMER_F':(13,9,3,'Nadadora'),'CYCLING_TRIATHLETE_M':(6,9,2,'Ciclista él'),'CYCLING_TRIATHLETE_F':(8,9,2,'Ciclista ella'),'HIKER':(7,17,2,'Montañero'),'FISHERMAN':(5,17,2,'Pescador'),
'NURSE':(6,21,2,'Enfermera'),'MART_EMPLOYEE':(0,21,2,'Vendedor'),'KURONIA_CLERK_F':(2,21,2,'Vendedora'),'SCIENTIST_1':(26,17,2,'Científico'),'SCIENTIST_2':(28,17,3,'Científica'),'POLICEMAN':(22,17,2,'Policía'),'COOK':(11,17,2,'Cocinero'),'MYSTERY_GIFT_MAN':(19,17,3,'Repartidor'),'DEVON_EMPLOYEE':(7,13,3,'Empleado de Devon'),'TEALA':(14,21,3,'Recepcionista 1'),'LINK_RECEPTIONIST':(8,21,3,'Recepcionista 2'),'ROOFTOP_SALE_WOMAN':(18,9,2,'Camarera'),
# classes the game drew with somebody else's picture
'KURONIA_BATTLE_GIRL':(28,9,2,'Luchadora'),'KURONIA_PARASOL_LADY':(22,21,3,'Dama del parasol'),'KURONIA_GUITARIST':(18,13,3,'Guitarrista'),'KURONIA_BREEDER_M':(29,5,3,'Criador'),'KURONIA_BREEDER_F':(0,9,2,'Criadora'),'KURONIA_PSYCHIC_F':(16,60,2,'Médium ella')}
def celda(x,y):
    q=G[y*32:y*32+32,x*32:x*32+32]; return np.dstack([q,((q!=q[0,0]).any(-1)*255).astype(np.uint8)])
def cuadros(k):
    """the nine frames of the game's standard animation: down, up, left standing; down, up, left stepping twice each"""
    x,y,n,_=SITIO[k]; c=lambda col,f:celda(x+col,y+f)
    if n==3: return [c(0,1),c(0,0),c(0,2),c(1,1),c(2,1),c(1,0),c(2,0),c(1,2),c(2,2)]
    return [c(0,1),c(0,0),c(0,2),c(1,1),c(1,1)[:,::-1],c(1,0),c(1,0)[:,::-1],c(1,2),c(1,2)]
def todos(k): return cuadros(k)+([celda(6,25)] if k=='NURSE' else [])     # the nurse bows in a tenth frame
def colores(k): return {tuple(p[:3]) for f in todos(k) for p in f.reshape(-1,4) if p[3]}
if __name__=='__main__':
    for k in SITIO:
        n=len(colores(k)); 
        if n>15: print(k,'colores',n)
    print(len(SITIO))
