#ifndef GUARD_KURONIA_DIALOG_H
#define GUARD_KURONIA_DIALOG_H

void KuroniaDialog_Update(void);
void KuroniaDialog_VBlank(void);
void KuroniaDialog_UpdateOn(u32 bg, u32 tile, u32 palette, u32 row);
void KuroniaDialog_VBlankOn(u32 bg, u32 tile, u32 palette, u32 row);

#endif // GUARD_KURONIA_DIALOG_H
