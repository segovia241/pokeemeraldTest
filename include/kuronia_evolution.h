#ifndef GUARD_KURONIA_EVOLUTION_H
#define GUARD_KURONIA_EVOLUTION_H

// The evolution scene's room, after Omega Ruby and Alpha Sapphire's: a dark blue room, a round pad under the Pokemon, bars of light
// around it and flecks going up. The scene's own steps (src/evolution_scene.c) call these.

enum { KEVO_DIM, KEVO_FULL, KEVO_CALM, KEVO_PEAK };     // how lit the room is; the last, only as the top of the beat while the shape changes

void KuroniaEvo_Load(u32 set);              // the room, the map's message band under the texts, the sparkles in cyan
void KuroniaEvo_Set(u32 set);               // the room's colors at once, as what a fade of the screen ends at
void KuroniaEvo_Glow(u32 set);              // the room's colors little by little
void KuroniaEvo_Flecks(u32 level);          // the flecks that go up: 0 none, 1 a few and slow, 2 many and fast
u8 KuroniaEvo_Wrap(u8 preSprite, u8 postSprite);     // a task: stars, the Pokemon turns to light, the egg of light grows over it; data[8] stops it
u8 KuroniaEvo_Burst(u8 preSprite, u8 postSprite);    // a task: the light fills the screen, and the new Pokemon comes out of it
void KuroniaEvo_Update(void);               // every frame
void KuroniaEvo_VBlank(void);               // every vertical blank

#endif // GUARD_KURONIA_EVOLUTION_H
