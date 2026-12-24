// emu.c : mGBA without window, sound or waiting, for probar.py.  gcc -O2 -shared -fPIC emu.c -o /tmp/kuronia_emu.so -lmgba
#include <mgba/flags.h>
#include <mgba/core/core.h>
#include <mgba/core/config.h>
#include <mgba/core/log.h>
#include <mgba-util/vfs.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
static struct mCore *c; static color_t *px; static uint8_t sav[1 << 18]; static size_t savn;
static void quiet(struct mLogger *l, int a, enum mLogLevel b, const char *f, va_list v) {}
static struct mLogger lg = {.log = quiet};
int emu_open(const char *rom) {
    mLogSetDefaultLogger(&lg); c = mCoreCreate(mPLATFORM_GBA); if (!c || !c->init(c)) return 1;
    mCoreInitConfig(c, NULL); px = calloc(256 * 224, sizeof *px); c->setVideoBuffer(c, px, 240);
    struct VFile *v = VFileOpen(rom, O_RDONLY); return !v || !c->loadROM(c, v);
}
int emu_save(const void *d, int n) { memcpy(sav, d, n); savn = n; int ok = c->loadSave(c, VFileFromMemory(sav, savn)); c->reset(c); return ok; }
void emu_hour(int h) { c->rtc.override = RTC_FAKE_EPOCH; c->rtc.value = (1798000000LL / 86400 * 86400 + h * 3600LL) * 1000; }
void emu_minute(int m) { c->rtc.override = RTC_FAKE_EPOCH; c->rtc.value = (1798000000LL / 86400 * 86400 + m * 60LL) * 1000; }
void emu_run(int keys, int n) { c->setKeys(c, keys); while (n--) c->runFrame(c); }
unsigned emu_r8(unsigned a) { return c->busRead8(c, a); }
unsigned emu_r16(unsigned a) { return c->busRead16(c, a); }
unsigned emu_r32(unsigned a) { return c->busRead32(c, a); }
void emu_w8(unsigned a, unsigned v) { c->busWrite8(c, a, v); }
void emu_w16(unsigned a, unsigned v) { c->busWrite16(c, a, v); }
void emu_pixels(void *o) { memcpy(o, px, 240 * 160 * sizeof *px); }
int emu_bpp(void) { return sizeof(color_t); }
