#ifndef GUARD_KURONIA_BATTLE_BG_H
#define GUARD_KURONIA_BATTLE_BG_H

#define KBG_PART_TILES    (1 << 0)
#define KBG_PART_MAP      (1 << 1)
#define KBG_PART_PALETTE  (1 << 2)
#define KBG_PART_ALL      (KBG_PART_TILES | KBG_PART_MAP | KBG_PART_PALETTE)

bool32 KuroniaBattleBg_Load(u32 environment, u32 parts);
void KuroniaBattleBg_FixEntry(u32 environment);

#endif // GUARD_KURONIA_BATTLE_BG_H
