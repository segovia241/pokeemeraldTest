// Made by tools/kuronia/battle_look/mega_bar.py: the Mega Evolution toggle's bar and the shape of a Mega Stone's icon.
#define MEGA_BAR_HEIGHT 14
#define MEGA_BAR_END 11
// the bar's colors, dark to light
static const u16 sMegaBarColors[5] = {RGB(4, 4, 4), RGB(12, 12, 12), RGB(18, 18, 18), RGB(29, 30, 31), RGB(29, 30, 31)};
static const u8 sMegaBarLeft[MEGA_BAR_HEIGHT][MEGA_BAR_END] =
{
    {0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1},
    {0, 0, 0, 0, 0, 1, 3, 3, 3, 3, 2},
    {0, 0, 0, 0, 1, 2, 2, 1, 1, 1, 2},
    {0, 0, 0, 1, 2, 2, 1, 5, 5, 3, 1},
    {0, 0, 1, 2, 2, 1, 5, 5, 3, 1, 1},
    {0, 1, 2, 2, 1, 5, 5, 3, 1, 1, 1},
    {1, 2, 2, 1, 5, 5, 3, 1, 1, 1, 1},
    {1, 2, 2, 1, 5, 5, 3, 1, 1, 1, 1},
    {0, 1, 2, 2, 1, 5, 5, 3, 1, 1, 1},
    {0, 0, 1, 2, 2, 1, 5, 5, 3, 1, 1},
    {0, 0, 0, 1, 2, 2, 1, 5, 5, 3, 1},
    {0, 0, 0, 0, 1, 2, 2, 1, 1, 1, 2},
    {0, 0, 0, 0, 0, 1, 3, 3, 3, 3, 2},
    {0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1},
};
static const u8 sMegaBarMiddle[MEGA_BAR_HEIGHT] = {0, 1, 3, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 0};
static const u8 sMegaBarRight[MEGA_BAR_HEIGHT][MEGA_BAR_END] =
{
    {1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0},
    {2, 3, 3, 3, 3, 1, 0, 0, 0, 0, 0},
    {2, 1, 1, 1, 2, 2, 1, 0, 0, 0, 0},
    {1, 3, 5, 5, 1, 2, 2, 1, 0, 0, 0},
    {1, 1, 3, 5, 5, 1, 2, 2, 1, 0, 0},
    {1, 1, 1, 3, 5, 5, 1, 2, 2, 1, 0},
    {1, 1, 1, 1, 3, 5, 5, 1, 2, 2, 1},
    {1, 1, 1, 1, 3, 5, 5, 1, 2, 2, 1},
    {1, 1, 1, 3, 5, 5, 1, 2, 2, 1, 0},
    {1, 1, 3, 5, 5, 1, 2, 2, 1, 0, 0},
    {1, 3, 5, 5, 1, 2, 2, 1, 0, 0, 0},
    {2, 1, 1, 1, 2, 2, 1, 0, 0, 0, 0},
    {2, 3, 3, 3, 3, 1, 0, 0, 0, 0, 0},
    {1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0},
};
// a Mega Stone's icon, 14x14: each row's pixels as bits (bit 0 the leftmost)
static const u16 sMegaStoneShape[14] = {0x01E0, 0x07F8, 0x0FFC, 0x1FFE, 0x1FFE, 0x3FFF, 0x3FFF, 0x3FFF, 0x3FFF, 0x1FFE, 0x1FFE, 0x0FFC, 0x07F8, 0x01E0};
