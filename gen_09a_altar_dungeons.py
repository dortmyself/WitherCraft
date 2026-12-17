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
    write_file(f"{BASE_JAVA}/blocks/BlockTransmutationAltar.java", f"""package com.withercraft.blocks;
import com.withercraft.init.ModBlocks;
import com.withercraft.init.ModItems;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.item.EntityItem;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.Items;
import net.minecraft.init.SoundEvents;
import net.minecraft.item.ItemMonsterPlacer;
import net.minecraft.item.ItemStack;
import net.minecraft.util.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.text.TextComponentString;
import net.minecraft.world.World;

public class BlockTransmutationAltar extends BlockBase {L}
    public BlockTransmutationAltar() {L} super("altar_core", Material.IRON, 12.0F, 6000000.0F, "pickaxe", 3); {G}

    private boolean isAltarValid(World w, BlockPos p) {L}
        for (int dx = -2; dx <= 2; dx++) for (int dz = -2; dz <= 2; dz++) {L}
            if (w.getBlockState(p.add(dx, -1, dz)).getBlock() != ModBlocks.IRON_OBSIDIAN) return false;
        {G}
        return w.getBlockState(p.add(-2, 0, -2)).getBlock() == ModBlocks.WITHER_BLOCK
            && w.getBlockState(p.add(2, 0, -2)).getBlock() == ModBlocks.WITHER_BLOCK
            && w.getBlockState(p.add(-2, 0, 2)).getBlock() == ModBlocks.WITHER_BLOCK
            && w.getBlockState(p.add(2, 0, 2)).getBlock() == ModBlocks.WITHER_BLOCK;
    {G}

    @Override
    public boolean onBlockActivated(World w, BlockPos p, IBlockState s, EntityPlayer pl, EnumHand h, EnumFacing f, float x, float y, float z) {L}
        if (w.isRemote) return true;
        if (!isAltarValid(w, p)) {L}
            pl.sendStatusMessage(new TextComponentString("Нужна платформа 5x5 из Железного Обсидиана и 4 Блока Иссушения по углам!"), true);
            return true;
        {G}
        ItemStack held = pl.getHeldItem(h);
        if (held.getItem() == ModItems.WITHER_ESSENCE && held.getCount() >= 8) {L}
            if (!pl.capabilities.isCreativeMode) held.shrink(8);
            ItemStack egg = new ItemStack(Items.SPAWN_EGG);
            ItemMonsterPlacer.applyEntityIdToItemStack(egg, new ResourceLocation("minecraft:wither_skeleton"));
            w.spawnEntity(new EntityItem(w, p.getX() + 0.5D, p.getY() + 1.2D, p.getZ() + 0.5D, egg));
            w.playSound(null, p, SoundEvents.BLOCK_ENCHANTMENT_TABLE_USE, SoundCategory.BLOCKS, 1.0F, 0.7F);
            pl.sendStatusMessage(new TextComponentString("Алтарь сотворил Яйцо Призыва Визер-Скелета!"), true);
        {G}
        return true;
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/world/DungeonWorldGen.java", f"""package com.withercraft.world;
import com.withercraft.config.WitherConfig;
import com.withercraft.init.ModBlocks;
import com.withercraft.init.ModItems;
import net.minecraft.init.Blocks;
import net.minecraft.item.ItemStack;
import net.minecraft.tileentity.TileEntity;
import net.minecraft.tileentity.TileEntityChest;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import net.minecraft.world.chunk.IChunkProvider;
import net.minecraft.world.gen.IChunkGenerator;
import net.minecraftforge.fml.common.IWorldGenerator;
import java.util.Random;

public class DungeonWorldGen implements IWorldGenerator {L}
    @Override
    public void generate(Random r, int cx, int cz, World w, IChunkGenerator g, IChunkProvider p) {L}
        int dim = w.provider.getDimension();
        if (r.nextInt(dim == WitherConfig.witheredDimensionId ? 35 : 85) != 0) return;
        int x = cx * 16 + 8, z = cz * 16 + 8;
        int y = dim == -1 ? 45 + r.nextInt(40) : (dim == 0 ? 22 + r.nextInt(20) : w.getTopSolidOrLiquidBlock(new BlockPos(x, 80, z)).getY());
        BlockPos base = new BlockPos(x, y, z);

        for (int dx = -3; dx <= 3; dx++) for (int dz = -3; dz <= 3; dz++) {L}
            w.setBlockState(base.add(dx, 0, dz), ModBlocks.IRON_OBSIDIAN.getDefaultState(), 2);
            for (int dy = 1; dy <= 4; dy++) w.setBlockToAir(base.add(dx, dy, dz));
            if (Math.abs(dx) == 3 && Math.abs(dz) == 3) {L}
                for (int dy = 1; dy <= 4; dy++) w.setBlockState(base.add(dx, dy, dz), ModBlocks.WITHER_BLOCK.getDefaultState(), 2);
            {G}
        {G}
        w.setBlockState(base.up(), dim == WitherConfig.witheredDimensionId ? ModBlocks.CURSE_OBELISK.getDefaultState() : ModBlocks.ALTAR_CORE.getDefaultState(), 2);
        BlockPos chestPos = base.add(1, 1, 0);
        w.setBlockState(chestPos, Blocks.CHEST.getDefaultState(), 2);
        TileEntity te = w.getTileEntity(chestPos);
        if (te instanceof TileEntityChest) {L}
            TileEntityChest c = (TileEntityChest) te;
            c.setInventorySlotContents(0, new ItemStack(ModItems.WITHER_ESSENCE, 4 + r.nextInt(6)));
            c.setInventorySlotContents(1, new ItemStack(ModItems.WITHERED_BONE, 6 + r.nextInt(8)));
            c.setInventorySlotContents(2, new ItemStack(ModItems.WITHER_INGOT, 1 + r.nextInt(3)));
        {G}
    {G}
{G}
""")

    write_file(f"{BASE_RES}/blockstates/altar_core.json", f"""{L} "variants": {L} "normal": {L} "model": "withercraft:altar_core" {G} {G} {G}""")
    write_file(f"{BASE_RES}/models/block/altar_core.json", f"""{L} "parent": "block/cube_all", "textures": {L} "all": "withercraft:blocks/wither_essence_block" {G} {G}""")
    write_file(f"{BASE_RES}/models/item/altar_core.json", f"""{L} "parent": "withercraft:block/altar_core" {G}""")
    write_file(f"{BASE_RES}/recipes/altar_core.json", f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1}"OWO","WEW","OWO"{B2}, "key": {L}"O":{L}"item":"withercraft:iron_obsidian"{G},"W":{L}"item":"withercraft:wither_block"{G},"E":{L}"item":"minecraft:enchanting_table"{G}{G}, "result": {L}"item":"withercraft:altar_core","count":1{G} {G}""")
    print("gen_09a_altar_dungeons.py OK")

run()

