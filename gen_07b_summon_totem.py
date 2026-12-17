import os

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

def run():
    write_file(f"{BASE_JAVA}/blocks/BlockGrimScarecrow.java", f"""package com.withercraft.blocks;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.monster.EntityMob;
import net.minecraft.util.math.AxisAlignedBB;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.IBlockAccess;
import net.minecraft.world.World;
import java.util.Random;

public class BlockGrimScarecrow extends BlockBase {L}
    private static final AxisAlignedBB BOX = new AxisAlignedBB(0.375D, 0.0D, 0.375D, 0.625D, 1.5D, 0.625D);
    public BlockGrimScarecrow() {L}
        super("grim_scarecrow", Material.IRON, 10.0F, 6000000.0F, "pickaxe", 2);
        setTickRandomly(true);
    {G}
    @Override public AxisAlignedBB getBoundingBox(IBlockState s, IBlockAccess w, BlockPos p) {L} return BOX; {G}
    @Override public boolean isOpaqueCube(IBlockState s) {L} return false; {G}
    @Override public boolean isFullCube(IBlockState s) {L} return false; {G}
    @Override public void updateTick(World w, BlockPos pos, IBlockState s, Random r) {L}
        if (!w.isRemote) {L}
            for (EntityMob mob : w.getEntitiesWithinAABB(EntityMob.class, new AxisAlignedBB(pos).grow(24.0D))) {L}
                mob.getNavigator().tryMoveToXYZ(pos.getX() + 0.5D, pos.getY(), pos.getZ() + 0.5D, 1.15D);
            {G}
            w.scheduleUpdate(pos, this, 40);
        {G}
    {G}
    @Override public void onBlockAdded(World w, BlockPos pos, IBlockState s) {L} w.scheduleUpdate(pos, this, 20); {G}
{G}
""")

    write_file(f"{BASE_JAVA}/entity/BossSummonHandler.java", f"""package com.withercraft.entity;
import com.withercraft.WitherCraft;
import com.withercraft.init.ModBlocks;
import com.withercraft.init.ModItems;
import net.minecraft.block.Block;
import net.minecraft.entity.boss.EntityWither;
import net.minecraft.init.Blocks;
import net.minecraft.item.ItemStack;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import net.minecraftforge.event.world.BlockEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class BossSummonHandler {L}
    @SubscribeEvent
    public static void onPlaceSkull(BlockEvent.PlaceEvent e) {L}
        World w = e.getWorld();
        if (w.isRemote || e.getPlacedBlock().getBlock() != Blocks.SKULL) return;
        BlockPos p = e.getPos();
        Block body = w.getBlockState(p.down()).getBlock();
        int tier = body == ModBlocks.WITHER_ESSENCE_BLOCK ? 1 : (body == ModBlocks.WITHER_BLOCK ? 2 : (body == ModBlocks.IRON_OBSIDIAN ? 3 : 0));
        if (tier == 0) return;
        if (tier == 2 && !e.getPlayer().inventory.hasItemStack(new ItemStack(ModItems.BOSS1_STAR))) return;
        if (tier == 3 && !e.getPlayer().inventory.hasItemStack(new ItemStack(ModItems.BOSS2_STAR))) return;

        if (w.getBlockState(p.down(2)).getBlock() == body) {L}
            boolean xAxis = w.getBlockState(p.down().east()).getBlock() == body && w.getBlockState(p.down().west()).getBlock() == body
                    && w.getBlockState(p.east()).getBlock() == Blocks.SKULL && w.getBlockState(p.west()).getBlock() == Blocks.SKULL;
            boolean zAxis = w.getBlockState(p.down().north()).getBlock() == body && w.getBlockState(p.down().south()).getBlock() == body
                    && w.getBlockState(p.north()).getBlock() == Blocks.SKULL && w.getBlockState(p.south()).getBlock() == Blocks.SKULL;
            if (xAxis || zAxis) {L}
                w.setBlockToAir(p); w.setBlockToAir(p.down()); w.setBlockToAir(p.down(2));
                if (xAxis) {L}
                    w.setBlockToAir(p.east()); w.setBlockToAir(p.west());
                    w.setBlockToAir(p.down().east()); w.setBlockToAir(p.down().west());
                {G} else {L}
                    w.setBlockToAir(p.north()); w.setBlockToAir(p.south());
                    w.setBlockToAir(p.down().north()); w.setBlockToAir(p.down().south());
                {G}
                EntityWither boss = new EntityWither(w);
                boss.setLocationAndAngles(p.getX() + 0.5D, p.getY() - 1.5D, p.getZ() + 0.5D, 0.0F, 0.0F);
                boss.ignite();
                WitherBossHandler.setupBoss(boss, tier);
                w.spawnEntity(boss);
            {G}
        {G}
    {G}
{G}
""")

    # Обновляем ModBlocks.java с Трофеями и Тотемом Искажения Душ
    write_file(f"{BASE_JAVA}/init/ModBlocks.java", f"""package com.withercraft.init;
import com.withercraft.blocks.*;
import net.minecraft.block.Block;
import net.minecraft.block.material.Material;
import java.util.ArrayList;
import java.util.List;

public class ModBlocks {L}
    public static final List<Block> BLOCKS = new ArrayList<>();
    public static Block WITHER_ORE, NETHER_WITHER_ORE, WITHER_ESSENCE_BLOCK, WITHER_BLOCK, IRON_OBSIDIAN;
    public static Block ASH_STONE, WITHERED_DIRT, CHARRED_LOG, ASH_WART, WITHER_PORTAL, CURSE_OBELISK;
    public static Block TROPHY_BOSS1, TROPHY_BOSS2, TROPHY_BOSS3, GRIM_SCARECROW;
    public static void init() {L}
        WITHER_ORE = new BlockWitherOre("wither_ore", false);
        NETHER_WITHER_ORE = new BlockWitherOre("nether_wither_ore", true);
        WITHER_ESSENCE_BLOCK = new BlockBase("wither_essence_block", Material.ROCK, 5.0F, 30.0F, "pickaxe", 2);
        WITHER_BLOCK = new BlockBase("wither_block", Material.IRON, 8.0F, 60.0F, "pickaxe", 3);
        IRON_OBSIDIAN = new BlockBase("iron_obsidian", Material.ROCK, 35.0F, 6000000.0F, "pickaxe", 3);
        CURSE_OBELISK = new BlockCurseObelisk();
        TROPHY_BOSS1 = new BlockBossTrophy("trophy_boss1", 1.0F);
        TROPHY_BOSS2 = new BlockBossTrophy("trophy_boss2", 0.75F);
        TROPHY_BOSS3 = new BlockBossTrophy("trophy_boss3", 0.5F);
        GRIM_SCARECROW = new BlockGrimScarecrow();
    {G}
{G}
""")

    # 3D JSON модели для Трофеев и Тотема Искажения Душ
    for tr, tex in (("trophy_boss1", "wither_essence_block"), ("trophy_boss2", "wither_block"), ("trophy_boss3", "void_plate")):
        tpath = f"withercraft:blocks/{tex}" if tr != "trophy_boss3" else "withercraft:items/void_plate"
        write_file(f"{BASE_RES}/blockstates/{tr}.json", f"""{L} "variants": {L} "normal": {L} "model": "withercraft:{tr}" {G} {G} {G}""")
        write_file(f"{BASE_RES}/models/block/{tr}.json", f"""{L} "parent": "block/block", "textures": {L} "all": "{tpath}", "particle": "{tpath}" {G}, "elements": {B1} {L} "from": {B1}3,0,3{B2}, "to": {B1}13,10,13{B2}, "faces": {L} "down": {L}"texture":"#all"{G}, "up": {L}"texture":"#all"{G}, "north": {L}"texture":"#all"{G}, "south": {L}"texture":"#all"{G}, "west": {L}"texture":"#all"{G}, "east": {L}"texture":"#all"{G} {G} {G} {B2} {G}""")
        write_file(f"{BASE_RES}/models/item/{tr}.json", f"""{L} "parent": "withercraft:block/{tr}" {G}""")

    write_file(f"{BASE_RES}/blockstates/grim_scarecrow.json", f"""{L} "variants": {L} "normal": {L} "model": "withercraft:grim_scarecrow" {G} {G} {G}""")
    write_file(f"{BASE_RES}/models/block/grim_scarecrow.json", f"""{L} "parent": "block/block", "textures": {L} "pole": "withercraft:blocks/iron_obsidian", "head": "blocks/pumpkin_face_on", "particle": "withercraft:blocks/iron_obsidian" {G}, "elements": {B1}
      {L} "from": {B1}6.5,0,6.5{B2}, "to": {B1}9.5,16,9.5{B2}, "faces": {L} "down": {L}"texture":"#pole"{G}, "up": {L}"texture":"#pole"{G}, "north": {L}"texture":"#pole"{G}, "south": {L}"texture":"#pole"{G}, "west": {L}"texture":"#pole"{G}, "east": {L}"texture":"#pole"{G} {G} {G},
      {L} "from": {B1}3,16,3{B2}, "to": {B1}13,26,13{B2}, "faces": {L} "down": {L}"texture":"#head"{G}, "up": {L}"texture":"#head"{G}, "north": {L}"texture":"#head"{G}, "south": {L}"texture":"#head"{G}, "west": {L}"texture":"#head"{G}, "east": {L}"texture":"#head"{G} {G} {G}
    {B2} {G}""")
    write_file(f"{BASE_RES}/models/item/grim_scarecrow.json", f"""{L} "parent": "withercraft:block/grim_scarecrow" {G}""")
    write_file(f"{BASE_RES}/recipes/grim_scarecrow.json", f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} " J ", "WEW", " I " {B2}, "key": {L} "J": {L}"item":"minecraft:lit_pumpkin"{G}, "W": {L}"item":"withercraft:wither_essence_block"{G}, "E": {L}"item":"minecraft:ender_eye"{G}, "I": {L}"item":"minecraft:iron_block"{G} {G}, "result": {L}"item":"withercraft:grim_scarecrow","count":1{G} {G}""")
    print("gen_07b_summon_totem.py OK")

run()

