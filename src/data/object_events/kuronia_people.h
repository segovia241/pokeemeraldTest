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

static const u32 sKuroniaPic_BackpackerF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/backpacker_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_BackpackerF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/backpacker_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBackpackerF[] = {
    overworld_ascending_frames(sKuroniaPic_BackpackerF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBackpackerF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BACKPACKER_F,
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
    .images = sPicTable_KuroniaBackpackerF,
};

static const u32 sKuroniaPic_BackpackerM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/backpacker_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_BackpackerM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/backpacker_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBackpackerM[] = {
    overworld_ascending_frames(sKuroniaPic_BackpackerM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBackpackerM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BACKPACKER_M,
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
    .images = sPicTable_KuroniaBackpackerM,
};

static const u32 sKuroniaPic_Baker[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/baker.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Baker[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/baker.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBaker[] = {
    overworld_ascending_frames(sKuroniaPic_Baker, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBaker = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BAKER,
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
    .images = sPicTable_KuroniaBaker,
};

static const u32 sKuroniaPic_Bianca[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/bianca.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Bianca[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/bianca.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaBianca[] = {
    overworld_ascending_frames(sKuroniaPic_Bianca, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaBianca = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_BIANCA,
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
    .images = sPicTable_KuroniaBianca,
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

static const u32 sKuroniaPic_ClerkM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/clerk_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_ClerkM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/clerk_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaClerkM[] = {
    overworld_ascending_frames(sKuroniaPic_ClerkM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaClerkM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_CLERK_M,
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
    .images = sPicTable_KuroniaClerkM,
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

static const u32 sKuroniaPic_Janitor[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/janitor.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Janitor[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/janitor.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaJanitor[] = {
    overworld_ascending_frames(sKuroniaPic_Janitor, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaJanitor = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_JANITOR,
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
    .images = sPicTable_KuroniaJanitor,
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
    .anims = sAnimTable_Standard,
    .images = sPicTable_KuroniaNurse,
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

static const u32 sKuroniaPic_PreschoolerF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/preschooler_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_PreschoolerF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/preschooler_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaPreschoolerF[] = {
    overworld_ascending_frames(sKuroniaPic_PreschoolerF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaPreschoolerF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_PRESCHOOLER_F,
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
    .images = sPicTable_KuroniaPreschoolerF,
};

static const u32 sKuroniaPic_PreschoolerM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/preschooler_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_PreschoolerM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/preschooler_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaPreschoolerM[] = {
    overworld_ascending_frames(sKuroniaPic_PreschoolerM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaPreschoolerM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_PRESCHOOLER_M,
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
    .images = sPicTable_KuroniaPreschoolerM,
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

static const u32 sKuroniaPic_Rival[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/rival.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Rival[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/rival.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaRival[] = {
    overworld_ascending_frames(sKuroniaPic_Rival, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaRival = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_RIVAL,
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
    .images = sPicTable_KuroniaRival,
};

static const u32 sKuroniaPic_Rosa[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/rosa.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Rosa[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/rosa.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaRosa[] = {
    overworld_ascending_frames(sKuroniaPic_Rosa, 4, 4),
};

static const u32 sKuroniaPic_SchoolKidF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/school_kid_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_SchoolKidF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/school_kid_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaSchoolKidF[] = {
    overworld_ascending_frames(sKuroniaPic_SchoolKidF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaSchoolKidF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_SCHOOL_KID_F,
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
    .images = sPicTable_KuroniaSchoolKidF,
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

static const u32 sKuroniaPic_ScientistM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/scientist_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_ScientistM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/scientist_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaScientistM[] = {
    overworld_ascending_frames(sKuroniaPic_ScientistM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaScientistM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_SCIENTIST_M,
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
    .images = sPicTable_KuroniaScientistM,
};

static const u32 sKuroniaPic_VeteranF[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/veteran_f.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_VeteranF[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/veteran_f.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaVeteranF[] = {
    overworld_ascending_frames(sKuroniaPic_VeteranF, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaVeteranF = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_VETERAN_F,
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
    .images = sPicTable_KuroniaVeteranF,
};

static const u32 sKuroniaPic_VeteranM[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/veteran_m.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_VeteranM[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/veteran_m.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaVeteranM[] = {
    overworld_ascending_frames(sKuroniaPic_VeteranM, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaVeteranM = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_VETERAN_M,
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
    .images = sPicTable_KuroniaVeteranM,
};

static const u32 sKuroniaPic_Waitress[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/waitress.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Waitress[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/waitress.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaWaitress[] = {
    overworld_ascending_frames(sKuroniaPic_Waitress, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaWaitress = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_WAITRESS,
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
    .images = sPicTable_KuroniaWaitress,
};

static const u32 sKuroniaPic_Worker26[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/worker_26.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Worker26[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/worker_26.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaWorker26[] = {
    overworld_ascending_frames(sKuroniaPic_Worker26, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaWorker26 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_WORKER_26,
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
    .images = sPicTable_KuroniaWorker26,
};

static const u32 sKuroniaPic_Worker44[] = INCGFX_U32("graphics/object_events/pics/people/kuronia/worker_44.png", ".4bpp", "-mwidth 4 -mheight 4");
static const u16 sKuroniaPal_Worker44[] = INCGFX_U16("graphics/object_events/pics/people/kuronia/worker_44.png", ".gbapal");
static const struct SpriteFrameImage sPicTable_KuroniaWorker44[] = {
    overworld_ascending_frames(sKuroniaPic_Worker44, 4, 4),
};
const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KuroniaWorker44 = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_KURONIA_WORKER_44,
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
    .images = sPicTable_KuroniaWorker44,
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
    {sKuroniaPal_BackpackerF, OBJ_EVENT_PAL_TAG_KURONIA_BACKPACKER_F}, \
    {sKuroniaPal_BackpackerM, OBJ_EVENT_PAL_TAG_KURONIA_BACKPACKER_M}, \
    {sKuroniaPal_Baker, OBJ_EVENT_PAL_TAG_KURONIA_BAKER}, \
    {sKuroniaPal_Bianca, OBJ_EVENT_PAL_TAG_KURONIA_BIANCA}, \
    {sKuroniaPal_Birch, OBJ_EVENT_PAL_TAG_KURONIA_BIRCH}, \
    {sKuroniaPal_ClerkF, OBJ_EVENT_PAL_TAG_KURONIA_CLERK_F}, \
    {sKuroniaPal_ClerkM, OBJ_EVENT_PAL_TAG_KURONIA_CLERK_M}, \
    {sKuroniaPal_Fisherman, OBJ_EVENT_PAL_TAG_KURONIA_FISHERMAN}, \
    {sKuroniaPal_Gentleman, OBJ_EVENT_PAL_TAG_KURONIA_GENTLEMAN}, \
    {sKuroniaPal_Hiker, OBJ_EVENT_PAL_TAG_KURONIA_HIKER}, \
    {sKuroniaPal_Janitor, OBJ_EVENT_PAL_TAG_KURONIA_JANITOR}, \
    {sKuroniaPal_Lass, OBJ_EVENT_PAL_TAG_KURONIA_LASS}, \
    {sKuroniaPal_Mom, OBJ_EVENT_PAL_TAG_KURONIA_MOM}, \
    {sKuroniaPal_Nate, OBJ_EVENT_PAL_TAG_KURONIA_NATE}, \
    {sKuroniaPal_Nurse, OBJ_EVENT_PAL_TAG_KURONIA_NURSE}, \
    {sKuroniaPal_PokefanF, OBJ_EVENT_PAL_TAG_KURONIA_POKEFAN_F}, \
    {sKuroniaPal_PokefanM, OBJ_EVENT_PAL_TAG_KURONIA_POKEFAN_M}, \
    {sKuroniaPal_Policeman, OBJ_EVENT_PAL_TAG_KURONIA_POLICEMAN}, \
    {sKuroniaPal_PreschoolerF, OBJ_EVENT_PAL_TAG_KURONIA_PRESCHOOLER_F}, \
    {sKuroniaPal_PreschoolerM, OBJ_EVENT_PAL_TAG_KURONIA_PRESCHOOLER_M}, \
    {sKuroniaPal_Red, OBJ_EVENT_PAL_TAG_KURONIA_RED}, \
    {sKuroniaPal_Rival, OBJ_EVENT_PAL_TAG_KURONIA_RIVAL}, \
    {sKuroniaPal_Rosa, OBJ_EVENT_PAL_TAG_KURONIA_ROSA}, \
    {sKuroniaPal_SchoolKidF, OBJ_EVENT_PAL_TAG_KURONIA_SCHOOL_KID_F}, \
    {sKuroniaPal_SchoolKidM, OBJ_EVENT_PAL_TAG_KURONIA_SCHOOL_KID_M}, \
    {sKuroniaPal_ScientistM, OBJ_EVENT_PAL_TAG_KURONIA_SCIENTIST_M}, \
    {sKuroniaPal_VeteranF, OBJ_EVENT_PAL_TAG_KURONIA_VETERAN_F}, \
    {sKuroniaPal_VeteranM, OBJ_EVENT_PAL_TAG_KURONIA_VETERAN_M}, \
    {sKuroniaPal_Waitress, OBJ_EVENT_PAL_TAG_KURONIA_WAITRESS}, \
    {sKuroniaPal_Worker26, OBJ_EVENT_PAL_TAG_KURONIA_WORKER_26}, \
    {sKuroniaPal_Worker44, OBJ_EVENT_PAL_TAG_KURONIA_WORKER_44}, \
    {sKuroniaPal_Youngster, OBJ_EVENT_PAL_TAG_KURONIA_YOUNGSTER}, \

