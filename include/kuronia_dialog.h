#ifndef GUARD_KURONIA_DIALOG_H
#define GUARD_KURONIA_DIALOG_H

void KuroniaDialog_Update(void);
void KuroniaDialog_VBlank(void);
void KuroniaDialog_UpdateOn(u32 bg, u32 tile, u32 palette);
void KuroniaDialog_VBlankOn(u32 bg, u32 tile, u32 palette);

#endif // GUARD_KURONIA_DIALOG_H
