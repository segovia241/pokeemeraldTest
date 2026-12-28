// Written by tools/kuronia/overworld_sprites.py: the overworld's people in Tessera's Black 2 / White 2 style.

static const u32 sKuroniaPic_Artist[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/artist.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Artist[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/artist.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaArtist[] = {
    overworld_ascending_frames(sKuroniaPic_Artist, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaArtist = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_ARTIST,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaArtist,
};

static const u32 sKuroniaPic_BattleGirl[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/battle_girl.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_BattleGirl[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/battle_girl.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBattleGirl[] = {
    overworld_ascending_frames(sKuroniaPic_BattleGirl, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBattleGirl = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BATTLE_GIRL,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBattleGirl,
};

static const u32 sKuroniaPic_Beauty[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/beauty.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Beauty[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/beauty.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBeauty[] = {
    overworld_ascending_frames(sKuroniaPic_Beauty, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBeauty = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BEAUTY,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBeauty,
};

static const u32 sKuroniaPic_Birch[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/birch.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Birch[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/birch.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBirch[] = {
    overworld_ascending_frames(sKuroniaPic_Birch, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBirch = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BIRCH,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBirch,
};

static const u32 sKuroniaPic_BlackBelt[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/black_belt.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_BlackBelt[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/black_belt.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBlackBelt[] = {
    overworld_ascending_frames(sKuroniaPic_BlackBelt, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBlackBelt = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BLACK_BELT,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBlackBelt,
};

static const u32 sKuroniaPic_Boy1[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/boy_1.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Boy1[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/boy_1.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBoy1[] = {
    overworld_ascending_frames(sKuroniaPic_Boy1, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBoy1 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BOY_1,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBoy1,
};

static const u32 sKuroniaPic_Boy2[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/boy_2.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Boy2[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/boy_2.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBoy2[] = {
    overworld_ascending_frames(sKuroniaPic_Boy2, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBoy2 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BOY_2,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBoy2,
};

static const u32 sKuroniaPic_Boy3[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/boy_3.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Boy3[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/boy_3.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBoy3[] = {
    overworld_ascending_frames(sKuroniaPic_Boy3, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBoy3 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BOY_3,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBoy3,
};

static const u32 sKuroniaPic_BreederF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/breeder_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_BreederF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/breeder_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBreederF[] = {
    overworld_ascending_frames(sKuroniaPic_BreederF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBreederF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BREEDER_F,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBreederF,
};

static const u32 sKuroniaPic_BreederM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/breeder_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_BreederM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/breeder_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBreederM[] = {
    overworld_ascending_frames(sKuroniaPic_BreederM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBreederM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BREEDER_M,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBreederM,
};

static const u32 sKuroniaPic_BugCatcher[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/bug_catcher.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_BugCatcher[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/bug_catcher.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBugCatcher[] = {
    overworld_ascending_frames(sKuroniaPic_BugCatcher, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBugCatcher = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BUG_CATCHER,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaBugCatcher,
};

static const u32 sKuroniaPic_Camper[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/camper.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Camper[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/camper.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaCamper[] = {
    overworld_ascending_frames(sKuroniaPic_Camper, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaCamper = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_CAMPER,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaCamper,
};

static const u32 sKuroniaPic_ClerkF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/clerk_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_ClerkF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/clerk_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaClerkF[] = {
    overworld_ascending_frames(sKuroniaPic_ClerkF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaClerkF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_CLERK_F,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaClerkF,
};

static const u32 sKuroniaPic_Cook[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/cook.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Cook[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/cook.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaCook[] = {
    overworld_ascending_frames(sKuroniaPic_Cook, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaCook = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_COOK,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaCook,
};

static const u32 sKuroniaPic_CyclingTriathleteF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/cycling_triathlete_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_CyclingTriathleteF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/cycling_triathlete_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaCyclingTriathleteF[] = {
    overworld_ascending_frames(sKuroniaPic_CyclingTriathleteF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaCyclingTriathleteF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_CYCLING_TRIATHLETE_F,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_BIKE_TIRE,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaCyclingTriathleteF,
};

static const u32 sKuroniaPic_CyclingTriathleteM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/cycling_triathlete_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_CyclingTriathleteM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/cycling_triathlete_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaCyclingTriathleteM[] = {
    overworld_ascending_frames(sKuroniaPic_CyclingTriathleteM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaCyclingTriathleteM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_CYCLING_TRIATHLETE_M,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_BIKE_TIRE,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaCyclingTriathleteM,
};

static const u32 sKuroniaPic_DevonEmployee[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/devon_employee.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_DevonEmployee[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/devon_employee.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaDevonEmployee[] = {
    overworld_ascending_frames(sKuroniaPic_DevonEmployee, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaDevonEmployee = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_DEVON_EMPLOYEE,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaDevonEmployee,
};

static const u32 sKuroniaPic_ExpertF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/expert_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_ExpertF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/expert_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaExpertF[] = {
    overworld_ascending_frames(sKuroniaPic_ExpertF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaExpertF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_EXPERT_F,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaExpertF,
};

static const u32 sKuroniaPic_ExpertM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/expert_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_ExpertM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/expert_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaExpertM[] = {
    overworld_ascending_frames(sKuroniaPic_ExpertM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaExpertM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_EXPERT_M,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaExpertM,
};

static const u32 sKuroniaPic_FatMan[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/fat_man.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_FatMan[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/fat_man.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaFatMan[] = {
    overworld_ascending_frames(sKuroniaPic_FatMan, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaFatMan = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_FAT_MAN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaFatMan,
};

static const u32 sKuroniaPic_Fisherman[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/fisherman.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Fisherman[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/fisherman.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaFisherman[] = {
    overworld_ascending_frames(sKuroniaPic_Fisherman, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaFisherman = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_FISHERMAN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaFisherman,
};

static const u32 sKuroniaPic_GameboyKid[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/gameboy_kid.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_GameboyKid[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/gameboy_kid.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaGameboyKid[] = {
    overworld_ascending_frames(sKuroniaPic_GameboyKid, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaGameboyKid = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_GAMEBOY_KID,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaGameboyKid,
};

static const u32 sKuroniaPic_Gentleman[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/gentleman.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Gentleman[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/gentleman.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaGentleman[] = {
    overworld_ascending_frames(sKuroniaPic_Gentleman, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaGentleman = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_GENTLEMAN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaGentleman,
};

static const u32 sKuroniaPic_Girl1[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/girl_1.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Girl1[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/girl_1.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaGirl1[] = {
    overworld_ascending_frames(sKuroniaPic_Girl1, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaGirl1 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_GIRL_1,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaGirl1,
};

static const u32 sKuroniaPic_Girl2[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/girl_2.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Girl2[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/girl_2.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaGirl2[] = {
    overworld_ascending_frames(sKuroniaPic_Girl2, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaGirl2 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_GIRL_2,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaGirl2,
};

static const u32 sKuroniaPic_Girl3[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/girl_3.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Girl3[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/girl_3.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaGirl3[] = {
    overworld_ascending_frames(sKuroniaPic_Girl3, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaGirl3 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_GIRL_3,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaGirl3,
};

static const u32 sKuroniaPic_Guitarist[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/guitarist.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Guitarist[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/guitarist.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaGuitarist[] = {
    overworld_ascending_frames(sKuroniaPic_Guitarist, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaGuitarist = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_GUITARIST,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaGuitarist,
};

static const u32 sKuroniaPic_Hiker[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/hiker.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Hiker[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/hiker.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaHiker[] = {
    overworld_ascending_frames(sKuroniaPic_Hiker, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaHiker = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_HIKER,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaHiker,
};

static const u32 sKuroniaPic_Lass[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/lass.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Lass[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/lass.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaLass[] = {
    overworld_ascending_frames(sKuroniaPic_Lass, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaLass = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_LASS,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaLass,
};

static const u32 sKuroniaPic_LinkReceptionist[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/link_receptionist.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_LinkReceptionist[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/link_receptionist.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaLinkReceptionist[] = {
    overworld_ascending_frames(sKuroniaPic_LinkReceptionist, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaLinkReceptionist = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_LINK_RECEPTIONIST,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaLinkReceptionist,
};

static const u32 sKuroniaPic_LittleBoy[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/little_boy.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_LittleBoy[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/little_boy.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaLittleBoy[] = {
    overworld_ascending_frames(sKuroniaPic_LittleBoy, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaLittleBoy = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_LITTLE_BOY,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaLittleBoy,
};

static const u32 sKuroniaPic_LittleGirl[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/little_girl.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_LittleGirl[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/little_girl.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaLittleGirl[] = {
    overworld_ascending_frames(sKuroniaPic_LittleGirl, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaLittleGirl = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_LITTLE_GIRL,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaLittleGirl,
};

static const u32 sKuroniaPic_Man1[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/man_1.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Man1[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/man_1.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaMan1[] = {
    overworld_ascending_frames(sKuroniaPic_Man1, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaMan1 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MAN_1,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaMan1,
};

static const u32 sKuroniaPic_Man2[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/man_2.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Man2[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/man_2.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaMan2[] = {
    overworld_ascending_frames(sKuroniaPic_Man2, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaMan2 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MAN_2,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaMan2,
};

static const u32 sKuroniaPic_Man3[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/man_3.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Man3[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/man_3.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaMan3[] = {
    overworld_ascending_frames(sKuroniaPic_Man3, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaMan3 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MAN_3,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaMan3,
};

static const u32 sKuroniaPic_Man4[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/man_4.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Man4[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/man_4.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaMan4[] = {
    overworld_ascending_frames(sKuroniaPic_Man4, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaMan4 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MAN_4,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaMan4,
};

static const u32 sKuroniaPic_Man5[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/man_5.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Man5[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/man_5.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaMan5[] = {
    overworld_ascending_frames(sKuroniaPic_Man5, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaMan5 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MAN_5,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaMan5,
};

static const u32 sKuroniaPic_Maniac[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/maniac.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Maniac[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/maniac.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaManiac[] = {
    overworld_ascending_frames(sKuroniaPic_Maniac, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaManiac = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MANIAC,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaManiac,
};

static const u32 sKuroniaPic_MartEmployee[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/mart_employee.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_MartEmployee[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/mart_employee.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaMartEmployee[] = {
    overworld_ascending_frames(sKuroniaPic_MartEmployee, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaMartEmployee = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MART_EMPLOYEE,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaMartEmployee,
};

static const u32 sKuroniaPic_Mom[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/mom.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Mom[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/mom.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaMom[] = {
    overworld_ascending_frames(sKuroniaPic_Mom, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaMom = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MOM,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaMom,
};

static const u32 sKuroniaPic_MysteryGiftMan[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/mystery_gift_man.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_MysteryGiftMan[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/mystery_gift_man.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaMysteryGiftMan[] = {
    overworld_ascending_frames(sKuroniaPic_MysteryGiftMan, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaMysteryGiftMan = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_MYSTERY_GIFT_MAN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaMysteryGiftMan,
};

static const u32 sKuroniaPic_Nate[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/nate.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Nate[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/nate.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaNate[] = {
    overworld_ascending_frames(sKuroniaPic_Nate, 4, 4),
};

static const u32 sKuroniaPic_Nurse[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/nurse.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Nurse[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/nurse.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaNurse[] = {
    overworld_ascending_frames(sKuroniaPic_Nurse, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaNurse = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_NURSE,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Nurse,
    .images = sPicTable_KuroniaNurse,
};

static const u32 sKuroniaPic_OldMan[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/old_man.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_OldMan[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/old_man.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaOldMan[] = {
    overworld_ascending_frames(sKuroniaPic_OldMan, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaOldMan = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_OLD_MAN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaOldMan,
};

static const u32 sKuroniaPic_OldWoman[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/old_woman.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_OldWoman[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/old_woman.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaOldWoman[] = {
    overworld_ascending_frames(sKuroniaPic_OldWoman, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaOldWoman = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_OLD_WOMAN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaOldWoman,
};

static const u32 sKuroniaPic_ParasolLady[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/parasol_lady.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_ParasolLady[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/parasol_lady.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaParasolLady[] = {
    overworld_ascending_frames(sKuroniaPic_ParasolLady, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaParasolLady = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_PARASOL_LADY,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaParasolLady,
};

static const u32 sKuroniaPic_Picnicker[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/picnicker.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Picnicker[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/picnicker.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaPicnicker[] = {
    overworld_ascending_frames(sKuroniaPic_Picnicker, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaPicnicker = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_PICNICKER,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaPicnicker,
};

static const u32 sKuroniaPic_PokefanF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/pokefan_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_PokefanF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/pokefan_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaPokefanF[] = {
    overworld_ascending_frames(sKuroniaPic_PokefanF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaPokefanF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_POKEFAN_F,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaPokefanF,
};

static const u32 sKuroniaPic_PokefanM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/pokefan_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_PokefanM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/pokefan_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaPokefanM[] = {
    overworld_ascending_frames(sKuroniaPic_PokefanM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaPokefanM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_POKEFAN_M,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaPokefanM,
};

static const u32 sKuroniaPic_Policeman[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/policeman.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Policeman[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/policeman.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaPoliceman[] = {
    overworld_ascending_frames(sKuroniaPic_Policeman, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaPoliceman = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_POLICEMAN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaPoliceman,
};

static const u32 sKuroniaPic_PsychicF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/psychic_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_PsychicF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/psychic_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaPsychicF[] = {
    overworld_ascending_frames(sKuroniaPic_PsychicF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaPsychicF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_PSYCHIC_F,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaPsychicF,
};

static const u32 sKuroniaPic_PsychicM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/psychic_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_PsychicM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/psychic_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaPsychicM[] = {
    overworld_ascending_frames(sKuroniaPic_PsychicM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaPsychicM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_PSYCHIC_M,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaPsychicM,
};

static const u32 sKuroniaPic_Red[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/red.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Red[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/red.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaRed[] = {
    overworld_ascending_frames(sKuroniaPic_Red, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaRed = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_RED,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaRed,
};

static const u32 sKuroniaPic_RichBoy[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/rich_boy.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_RichBoy[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/rich_boy.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaRichBoy[] = {
    overworld_ascending_frames(sKuroniaPic_RichBoy, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaRichBoy = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_RICH_BOY,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaRichBoy,
};

static const u32 sKuroniaPic_RooftopSaleWoman[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/rooftop_sale_woman.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_RooftopSaleWoman[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/rooftop_sale_woman.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaRooftopSaleWoman[] = {
    overworld_ascending_frames(sKuroniaPic_RooftopSaleWoman, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaRooftopSaleWoman = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_ROOFTOP_SALE_WOMAN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaRooftopSaleWoman,
};

static const u32 sKuroniaPic_Rosa[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/rosa.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Rosa[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/rosa.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaRosa[] = {
    overworld_ascending_frames(sKuroniaPic_Rosa, 4, 4),
};

static const u32 sKuroniaPic_SchoolKidM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/school_kid_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_SchoolKidM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/school_kid_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaSchoolKidM[] = {
    overworld_ascending_frames(sKuroniaPic_SchoolKidM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaSchoolKidM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_SCHOOL_KID_M,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaSchoolKidM,
};

static const u32 sKuroniaPic_Scientist1[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/scientist_1.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Scientist1[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/scientist_1.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaScientist1[] = {
    overworld_ascending_frames(sKuroniaPic_Scientist1, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaScientist1 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_SCIENTIST_1,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaScientist1,
};

static const u32 sKuroniaPic_Scientist2[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/scientist_2.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Scientist2[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/scientist_2.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaScientist2[] = {
    overworld_ascending_frames(sKuroniaPic_Scientist2, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaScientist2 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_SCIENTIST_2,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaScientist2,
};

static const u32 sKuroniaPic_SwimmerF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/swimmer_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_SwimmerF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/swimmer_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaSwimmerF[] = {
    overworld_ascending_frames(sKuroniaPic_SwimmerF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaSwimmerF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_SWIMMER_F,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaSwimmerF,
};

static const u32 sKuroniaPic_SwimmerM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/swimmer_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_SwimmerM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/swimmer_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaSwimmerM[] = {
    overworld_ascending_frames(sKuroniaPic_SwimmerM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaSwimmerM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_SWIMMER_M,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaSwimmerM,
};

static const u32 sKuroniaPic_Teala[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/teala.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Teala[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/teala.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaTeala[] = {
    overworld_ascending_frames(sKuroniaPic_Teala, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaTeala = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_TEALA,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaTeala,
};

static const u32 sKuroniaPic_Twin[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/twin.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Twin[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/twin.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaTwin[] = {
    overworld_ascending_frames(sKuroniaPic_Twin, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaTwin = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_TWIN,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaTwin,
};

static const u32 sKuroniaPic_Woman1[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/woman_1.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Woman1[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/woman_1.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaWoman1[] = {
    overworld_ascending_frames(sKuroniaPic_Woman1, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaWoman1 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_1,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaWoman1,
};

static const u32 sKuroniaPic_Woman2[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/woman_2.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Woman2[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/woman_2.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaWoman2[] = {
    overworld_ascending_frames(sKuroniaPic_Woman2, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaWoman2 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_2,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaWoman2,
};

static const u32 sKuroniaPic_Woman3[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/woman_3.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Woman3[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/woman_3.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaWoman3[] = {
    overworld_ascending_frames(sKuroniaPic_Woman3, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaWoman3 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_3,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaWoman3,
};

static const u32 sKuroniaPic_Woman4[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/woman_4.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Woman4[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/woman_4.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaWoman4[] = {
    overworld_ascending_frames(sKuroniaPic_Woman4, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaWoman4 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_4,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaWoman4,
};

static const u32 sKuroniaPic_Woman5[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/woman_5.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Woman5[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/woman_5.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaWoman5[] = {
    overworld_ascending_frames(sKuroniaPic_Woman5, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaWoman5 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_5,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaWoman5,
};

static const u32 sKuroniaPic_Youngster[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/youngster.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Youngster[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/youngster.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaYoungster[] = {
    overworld_ascending_frames(sKuroniaPic_Youngster, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaYoungster = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_YOUNGSTER,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaYoungster,
};

const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaNate = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_NATE,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaNate,
};

const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaRosa = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_ROSA,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaRosa,
};

#define KURONIA_PEOPLE_PALETTES \
    {sKuroniaPal_Artist, OBJ_EVENT_PAL_TAG_KURONIA_ARTIST}, \
    {sKuroniaPal_BattleGirl, OBJ_EVENT_PAL_TAG_KURONIA_BATTLE_GIRL}, \
    {sKuroniaPal_Beauty, OBJ_EVENT_PAL_TAG_KURONIA_BEAUTY}, \
    {sKuroniaPal_Birch, OBJ_EVENT_PAL_TAG_KURONIA_BIRCH}, \
    {sKuroniaPal_BlackBelt, OBJ_EVENT_PAL_TAG_KURONIA_BLACK_BELT}, \
    {sKuroniaPal_Boy1, OBJ_EVENT_PAL_TAG_KURONIA_BOY_1}, \
    {sKuroniaPal_Boy2, OBJ_EVENT_PAL_TAG_KURONIA_BOY_2}, \
    {sKuroniaPal_Boy3, OBJ_EVENT_PAL_TAG_KURONIA_BOY_3}, \
    {sKuroniaPal_BreederF, OBJ_EVENT_PAL_TAG_KURONIA_BREEDER_F}, \
    {sKuroniaPal_BreederM, OBJ_EVENT_PAL_TAG_KURONIA_BREEDER_M}, \
    {sKuroniaPal_BugCatcher, OBJ_EVENT_PAL_TAG_KURONIA_BUG_CATCHER}, \
    {sKuroniaPal_Camper, OBJ_EVENT_PAL_TAG_KURONIA_CAMPER}, \
    {sKuroniaPal_ClerkF, OBJ_EVENT_PAL_TAG_KURONIA_CLERK_F}, \
    {sKuroniaPal_Cook, OBJ_EVENT_PAL_TAG_KURONIA_COOK}, \
    {sKuroniaPal_CyclingTriathleteF, OBJ_EVENT_PAL_TAG_KURONIA_CYCLING_TRIATHLETE_F}, \
    {sKuroniaPal_CyclingTriathleteM, OBJ_EVENT_PAL_TAG_KURONIA_CYCLING_TRIATHLETE_M}, \
    {sKuroniaPal_DevonEmployee, OBJ_EVENT_PAL_TAG_KURONIA_DEVON_EMPLOYEE}, \
    {sKuroniaPal_ExpertF, OBJ_EVENT_PAL_TAG_KURONIA_EXPERT_F}, \
    {sKuroniaPal_ExpertM, OBJ_EVENT_PAL_TAG_KURONIA_EXPERT_M}, \
    {sKuroniaPal_FatMan, OBJ_EVENT_PAL_TAG_KURONIA_FAT_MAN}, \
    {sKuroniaPal_Fisherman, OBJ_EVENT_PAL_TAG_KURONIA_FISHERMAN}, \
    {sKuroniaPal_GameboyKid, OBJ_EVENT_PAL_TAG_KURONIA_GAMEBOY_KID}, \
    {sKuroniaPal_Gentleman, OBJ_EVENT_PAL_TAG_KURONIA_GENTLEMAN}, \
    {sKuroniaPal_Girl1, OBJ_EVENT_PAL_TAG_KURONIA_GIRL_1}, \
    {sKuroniaPal_Girl2, OBJ_EVENT_PAL_TAG_KURONIA_GIRL_2}, \
    {sKuroniaPal_Girl3, OBJ_EVENT_PAL_TAG_KURONIA_GIRL_3}, \
    {sKuroniaPal_Guitarist, OBJ_EVENT_PAL_TAG_KURONIA_GUITARIST}, \
    {sKuroniaPal_Hiker, OBJ_EVENT_PAL_TAG_KURONIA_HIKER}, \
    {sKuroniaPal_Lass, OBJ_EVENT_PAL_TAG_KURONIA_LASS}, \
    {sKuroniaPal_LinkReceptionist, OBJ_EVENT_PAL_TAG_KURONIA_LINK_RECEPTIONIST}, \
    {sKuroniaPal_LittleBoy, OBJ_EVENT_PAL_TAG_KURONIA_LITTLE_BOY}, \
    {sKuroniaPal_LittleGirl, OBJ_EVENT_PAL_TAG_KURONIA_LITTLE_GIRL}, \
    {sKuroniaPal_Man1, OBJ_EVENT_PAL_TAG_KURONIA_MAN_1}, \
    {sKuroniaPal_Man2, OBJ_EVENT_PAL_TAG_KURONIA_MAN_2}, \
    {sKuroniaPal_Man3, OBJ_EVENT_PAL_TAG_KURONIA_MAN_3}, \
    {sKuroniaPal_Man4, OBJ_EVENT_PAL_TAG_KURONIA_MAN_4}, \
    {sKuroniaPal_Man5, OBJ_EVENT_PAL_TAG_KURONIA_MAN_5}, \
    {sKuroniaPal_Maniac, OBJ_EVENT_PAL_TAG_KURONIA_MANIAC}, \
    {sKuroniaPal_MartEmployee, OBJ_EVENT_PAL_TAG_KURONIA_MART_EMPLOYEE}, \
    {sKuroniaPal_Mom, OBJ_EVENT_PAL_TAG_KURONIA_MOM}, \
    {sKuroniaPal_MysteryGiftMan, OBJ_EVENT_PAL_TAG_KURONIA_MYSTERY_GIFT_MAN}, \
    {sKuroniaPal_Nate, OBJ_EVENT_PAL_TAG_KURONIA_NATE}, \
    {sKuroniaPal_Nurse, OBJ_EVENT_PAL_TAG_KURONIA_NURSE}, \
    {sKuroniaPal_OldMan, OBJ_EVENT_PAL_TAG_KURONIA_OLD_MAN}, \
    {sKuroniaPal_OldWoman, OBJ_EVENT_PAL_TAG_KURONIA_OLD_WOMAN}, \
    {sKuroniaPal_ParasolLady, OBJ_EVENT_PAL_TAG_KURONIA_PARASOL_LADY}, \
    {sKuroniaPal_Picnicker, OBJ_EVENT_PAL_TAG_KURONIA_PICNICKER}, \
    {sKuroniaPal_PokefanF, OBJ_EVENT_PAL_TAG_KURONIA_POKEFAN_F}, \
    {sKuroniaPal_PokefanM, OBJ_EVENT_PAL_TAG_KURONIA_POKEFAN_M}, \
    {sKuroniaPal_Policeman, OBJ_EVENT_PAL_TAG_KURONIA_POLICEMAN}, \
    {sKuroniaPal_PsychicF, OBJ_EVENT_PAL_TAG_KURONIA_PSYCHIC_F}, \
    {sKuroniaPal_PsychicM, OBJ_EVENT_PAL_TAG_KURONIA_PSYCHIC_M}, \
    {sKuroniaPal_Red, OBJ_EVENT_PAL_TAG_KURONIA_RED}, \
    {sKuroniaPal_RichBoy, OBJ_EVENT_PAL_TAG_KURONIA_RICH_BOY}, \
    {sKuroniaPal_RooftopSaleWoman, OBJ_EVENT_PAL_TAG_KURONIA_ROOFTOP_SALE_WOMAN}, \
    {sKuroniaPal_Rosa, OBJ_EVENT_PAL_TAG_KURONIA_ROSA}, \
    {sKuroniaPal_SchoolKidM, OBJ_EVENT_PAL_TAG_KURONIA_SCHOOL_KID_M}, \
    {sKuroniaPal_Scientist1, OBJ_EVENT_PAL_TAG_KURONIA_SCIENTIST_1}, \
    {sKuroniaPal_Scientist2, OBJ_EVENT_PAL_TAG_KURONIA_SCIENTIST_2}, \
    {sKuroniaPal_SwimmerF, OBJ_EVENT_PAL_TAG_KURONIA_SWIMMER_F}, \
    {sKuroniaPal_SwimmerM, OBJ_EVENT_PAL_TAG_KURONIA_SWIMMER_M}, \
    {sKuroniaPal_Teala, OBJ_EVENT_PAL_TAG_KURONIA_TEALA}, \
    {sKuroniaPal_Twin, OBJ_EVENT_PAL_TAG_KURONIA_TWIN}, \
    {sKuroniaPal_Woman1, OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_1}, \
    {sKuroniaPal_Woman2, OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_2}, \
    {sKuroniaPal_Woman3, OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_3}, \
    {sKuroniaPal_Woman4, OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_4}, \
    {sKuroniaPal_Woman5, OBJ_EVENT_PAL_TAG_KURONIA_WOMAN_5}, \
    {sKuroniaPal_Youngster, OBJ_EVENT_PAL_TAG_KURONIA_YOUNGSTER}, \

