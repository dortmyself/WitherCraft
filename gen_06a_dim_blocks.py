import os
import zlib
import struct

BASE_JAVA = "src/main/java/com/withercraft"
BASE_RES = "src/main/resources/assets/withercraft"
L = "{"
G = "}"
B1 = "["
B2 = "]"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def make_png(path, w, h, grid):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        for x in range(w):
            r, g, b, a = grid[y][x]
            raw.extend([r, g, b, a])
    def chunk(tag, data):
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack("!IIBBBBB", w, h, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

def solid_tex(c1, c2, alpha=255):
    g = [[(0, 0, 0, 0) for _ in range(16)] for _ in range(16)]
    for y in range(16):
        for x in range(16):
            d = (((x * 29 + y * 47) & 7) - 3) * 3
            base = c2 if (x + y) % 5 == 0 else c1
            g[y][x] = (max(0, min(255, base[0] + d)), max(0, min(255, base[1] + d)), max(0, min(255, base[2] + d)), alpha)
    return g

def run():
    # 1. Armor model layer textures (so equipped armor renders properly on player)
    for mat, c in (("wither_bone", (70, 66, 78, 255)), ("wither_ingot", (45, 42, 62, 255)), ("void_overlord", (130, 55, 210, 255))):
        for layer in (1, 2):
            make_png(f"{BASE_RES}/textures/models/armor/{mat}_layer_{layer}.png", 64, 32, [[c for _ in range(64)] for _ in range(32)])

    # 2. Dimension Blocks + Portal + Flint & Steel + Curse Obelisk
    write_file(f"{BASE_JAVA}/blocks/BlockWitherPortal.java", f"""package com.withercraft.blocks;
import com.withercraft.WitherCraft;
import com.withercraft.config.WitherConfig;
import com.withercraft.init.ModBlocks;
import net.minecraft.block.BlockBreakable;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.Entity;
import net.minecraft.entity.player.EntityPlayerMP;
import net.minecraft.init.Blocks;
import net.minecraft.util.BlockRenderLayer;
import net.minecraft.util.math.AxisAlignedBB;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.IBlockAccess;
import net.minecraft.world.Teleporter;
import net.minecraft.world.World;
import net.minecraft.world.WorldServer;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;
import javax.annotation.Nullable;
import java.util.Random;

public class BlockWitherPortal extends BlockBreakable {L}
    public BlockWitherPortal() {L}
        super(Material.PORTAL, false);
        setUnlocalizedName(WitherCraft.MODID + ".wither_portal");
        setRegistryName("wither_portal");
        setBlockUnbreakable();
        setLightLevel(0.85F);
        ModBlocks.BLOCKS.add(this);
    {G}
    @Nullable @Override public AxisAlignedBB getCollisionBoundingBox(IBlockState s, IBlockAccess w, BlockPos p) {L} return NULL_AABB; {G}
    @Override public boolean isOpaqueCube(IBlockState s) {L} return false; {G}
    @Override public boolean isFullCube(IBlockState s) {L} return false; {G}
    @Override public int quantityDropped(Random r) {L} return 0; {G}
    @SideOnly(Side.CLIENT) @Override public BlockRenderLayer getBlockLayer() {L} return BlockRenderLayer.TRANSLUCENT; {G}

    @Override
    public void onEntityCollidedWithBlock(World w, BlockPos pos, IBlockState s, Entity e) {L}
        if (!w.isRemote && !e.isRiding() && !e.isBeingRidden() && e instanceof EntityPlayerMP) {L}
            EntityPlayerMP mp = (EntityPlayerMP) e;
            if (mp.timeUntilPortal > 0) {L} mp.timeUntilPortal = 10; return; {G}
            mp.timeUntilPortal = 100;
            int targetDim = mp.dimension == WitherConfig.witheredDimensionId ? 0 : WitherConfig.witheredDimensionId;
            WorldServer ws = mp.getServer().getWorld(targetDim);
            mp.getServer().getPlayerList().transferPlayerToDimension(mp, targetDim, new Teleporter(ws) {L}
                @Override public void placeInPortal(Entity ent, float yaw) {L}
                    BlockPos top = ws.getTopSolidOrLiquidBlock(new BlockPos(ent.posX, 80, ent.posZ));
                    for (int dx = -1; dx <= 1; dx++) for (int dz = -1; dz <= 1; dz++) ws.setBlockState(top.add(dx, -1, dz), ModBlocks.IRON_OBSIDIAN.getDefaultState());
                    ent.setLocationAndAngles(top.getX() + 0.5D, top.getY() + 1.0D, top.getZ() + 0.5D, yaw, ent.rotationPitch);
                {G}
            {G});
        {G}
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/items/ItemWitherFlint.java", f"""package com.withercraft.items;
import com.withercraft.init.ModBlocks;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.SoundEvents;
import net.minecraft.util.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;

public class ItemWitherFlint extends ItemBase {L}
    public ItemWitherFlint() {L} super("wither_flint_and_steel"); setMaxStackSize(1); setMaxDamage(64); {G}
    @Override
    public EnumActionResult onItemUse(EntityPlayer p, World w, BlockPos pos, EnumHand h, EnumFacing f, float x, float y, float z) {L}
        BlockPos target = pos.offset(f);
        if (w.getBlockState(pos).getBlock() == ModBlocks.IRON_OBSIDIAN && w.isAirBlock(target)) {L}
            if (!w.isRemote) {L}
                for (int dy = 0; dy < 3; dy++) {L}
                    if (w.isAirBlock(target.up(dy))) w.setBlockState(target.up(dy), ModBlocks.WITHER_PORTAL.getDefaultState());
                {G}
                w.playSound(null, target, SoundEvents.ITEM_FLINTANDSTEEL_USE, SoundCategory.BLOCKS, 1.0F, 0.8F);
                p.getHeldItem(h).damageItem(1, p);
            {G}
            return EnumActionResult.SUCCESS;
        {G}
        return EnumActionResult.PASS;
    {G}
{G}
""")

    for b, c1, c2, al in (
        ("ash_stone", (58, 55, 64), (40, 38, 45), 255),
        ("withered_dirt", (46, 38, 42), (32, 26, 30), 255),
        ("charred_log", (30, 26, 28), (165, 65, 25), 255),
        ("ash_wart", (95, 45, 115), (45, 25, 55), 255),
        ("wither_portal", (145, 55, 235), (85, 20, 155), 180)
    ):
        write_file(f"{BASE_RES}/blockstates/{b}.json", f"""{L} "variants": {L} "normal": {L} "model": "withercraft:{b}" {G} {G} {G}""")
        write_file(f"{BASE_RES}/models/block/{b}.json", f"""{L} "parent": "block/cube_all", "textures": {L} "all": "withercraft:blocks/{b}" {G} {G}""")
        if b != "wither_portal":
            write_file(f"{BASE_RES}/models/item/{b}.json", f"""{L} "parent": "withercraft:block/{b}" {G}""")
        make_png(f"{BASE_RES}/textures/blocks/{b}.png", 16, 16, solid_tex(c1, c2, al))

    write_file(f"{BASE_RES}/models/item/wither_flint_and_steel.json", f"""{L} "parent": "item/generated", "textures": {L} "layer0": "withercraft:items/wither_flint_and_steel" {G} {G}""")
    make_png(f"{BASE_RES}/textures/items/wither_flint_and_steel.png", 16, 16, solid_tex((155, 75, 235), (65, 65, 75), 255))
    write_file(f"{BASE_RES}/recipes/wither_flint_and_steel.json", f"""{L} "type": "minecraft:crafting_shapeless", "ingredients": {B1} {L} "item": "withercraft:wither_ingot" {G}, {L} "item": "minecraft:flint" {G} {B2}, "result": {L} "item": "withercraft:wither_flint_and_steel", "count": 1 {G} {G}""")
    print("gen_06a_dim_blocks.py OK")

run()

