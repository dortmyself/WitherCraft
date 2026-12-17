import os

BASE_JAVA = "src/main/java/com/withercraft"
L = "{"
G = "}"
B1 = "["
B2 = "]"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def run():
    write_file(f"{BASE_JAVA}/blocks/BlockBase.java", f"""package com.withercraft.blocks;
import com.withercraft.WitherCraft;
import com.withercraft.init.ModBlocks;
import com.withercraft.init.ModItems;
import net.minecraft.block.Block;
import net.minecraft.block.material.Material;
import net.minecraft.item.ItemBlock;

public class BlockBase extends Block {L}
    public BlockBase(String name, Material mat, float hard, float res, String tool, int lvl) {L}
        super(mat);
        setUnlocalizedName(WitherCraft.MODID + "." + name);
        setRegistryName(name);
        setCreativeTab(WitherCraft.TAB);
        setHardness(hard);
        setResistance(res);
        setHarvestLevel(tool, lvl);
        ModBlocks.BLOCKS.add(this);
        ModItems.ITEMS.add(new ItemBlock(this).setRegistryName(this.getRegistryName()));
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/blocks/BlockWitherOre.java", f"""package com.withercraft.blocks;
import com.withercraft.init.ModItems;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.item.Item;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.IBlockAccess;
import java.util.Random;

public class BlockWitherOre extends BlockBase {L}
    private final boolean isNether;
    public BlockWitherOre(String name, boolean isNether) {L}
        super(name, Material.ROCK, isNether ? 3.5F : 4.0F, 15.0F, "pickaxe", 2);
        this.isNether = isNether;
    {G}
    @Override public Item getItemDropped(IBlockState s, Random r, int f) {L} return ModItems.WITHER_ESSENCE; {G}
    @Override public int quantityDroppedWithBonus(int f, Random r) {L} return (isNether ? 2 : 1) + r.nextInt(f + 2); {G}
    @Override public int getExpDrop(IBlockState s, IBlockAccess w, BlockPos p, int f) {L} return 3 + RANDOM.nextInt(4); {G}
{G}
""")

    write_file(f"{BASE_JAVA}/items/ItemBase.java", f"""package com.withercraft.items;
import com.withercraft.WitherCraft;
import com.withercraft.init.ModItems;
import net.minecraft.item.Item;

public class ItemBase extends Item {L}
    public ItemBase(String name) {L}
        setUnlocalizedName(WitherCraft.MODID + "." + name);
        setRegistryName(name);
        setCreativeTab(WitherCraft.TAB);
        ModItems.ITEMS.add(this);
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/init/ModBlocks.java", f"""package com.withercraft.init;
import com.withercraft.blocks.BlockBase;
import com.withercraft.blocks.BlockWitherOre;
import net.minecraft.block.Block;
import net.minecraft.block.material.Material;
import java.util.ArrayList;
import java.util.List;

public class ModBlocks {L}
    public static final List<Block> BLOCKS = new ArrayList<>();
    public static Block WITHER_ORE, NETHER_WITHER_ORE, WITHER_ESSENCE_BLOCK, WITHER_BLOCK, IRON_OBSIDIAN;
    public static void init() {L}
        WITHER_ORE = new BlockWitherOre("wither_ore", false);
        NETHER_WITHER_ORE = new BlockWitherOre("nether_wither_ore", true);
        WITHER_ESSENCE_BLOCK = new BlockBase("wither_essence_block", Material.ROCK, 5.0F, 30.0F, "pickaxe", 2);
        WITHER_BLOCK = new BlockBase("wither_block", Material.IRON, 8.0F, 60.0F, "pickaxe", 3);
        IRON_OBSIDIAN = new BlockBase("iron_obsidian", Material.ROCK, 35.0F, 6000000.0F, "pickaxe", 3);
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/init/ModItems.java", f"""package com.withercraft.init;
import com.withercraft.items.ItemBase;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;
import java.util.ArrayList;
import java.util.List;

public class ModItems {L}
    public static final List<Item> ITEMS = new ArrayList<>();
    public static Item WITHERED_BONE, WITHER_ESSENCE, MIXED_ALLOY_INGOT, WITHER_INGOT;
    public static Item REINFORCED_WITHER_PLATE, VOID_PLATE, BOSS1_STAR, BOSS2_STAR, BOSS3_STAR;
    public static Item WITHER_SWORD, WITHER_PAXEL, WITHER_ARROW;

    public static void init() {L}
        WITHERED_BONE = new ItemBase("withered_bone");
        WITHER_ESSENCE = new ItemBase("wither_essence");
        MIXED_ALLOY_INGOT = new ItemBase("mixed_alloy_ingot");
        WITHER_INGOT = new ItemBase("wither_ingot");
        REINFORCED_WITHER_PLATE = new ItemBase("reinforced_wither_plate");
        VOID_PLATE = new ItemBase("void_plate");
        BOSS1_STAR = new ItemBase("boss1_star") {L} @Override @SideOnly(Side.CLIENT) public boolean hasEffect(ItemStack s) {L} return true; {G} {G};
        BOSS2_STAR = new ItemBase("boss2_star") {L} @Override @SideOnly(Side.CLIENT) public boolean hasEffect(ItemStack s) {L} return true; {G} {G};
        BOSS3_STAR = new ItemBase("boss3_star") {L} @Override @SideOnly(Side.CLIENT) public boolean hasEffect(ItemStack s) {L} return true; {G} {G};
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/init/RegistryHandler.java", f"""package com.withercraft.init;
import com.withercraft.WitherCraft;
import net.minecraft.block.Block;
import net.minecraft.item.Item;
import net.minecraftforge.client.event.ModelRegistryEvent;
import net.minecraftforge.event.RegistryEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class RegistryHandler {L}
    @SubscribeEvent public static void onBlockReg(RegistryEvent.Register<Block> e) {L} e.getRegistry().registerAll(ModBlocks.BLOCKS.toArray(new Block{B1}0{B2})); {G}
    @SubscribeEvent public static void onItemReg(RegistryEvent.Register<Item> e) {L} e.getRegistry().registerAll(ModItems.ITEMS.toArray(new Item{B1}0{B2})); {G}
    @SubscribeEvent public static void onModelReg(ModelRegistryEvent e) {L}
        for (Item it : ModItems.ITEMS) WitherCraft.proxy.registerItemRenderer(it, 0, "inventory");
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/init/ModOreDict.java", f"""package com.withercraft.init;
import net.minecraftforge.oredict.OreDictionary;

public class ModOreDict {L}
    public static void register() {L}
        OreDictionary.registerOre("ingotWither", ModItems.WITHER_INGOT);
        OreDictionary.registerOre("ingotMixedAlloy", ModItems.MIXED_ALLOY_INGOT);
        OreDictionary.registerOre("blockWither", ModBlocks.WITHER_BLOCK);
        OreDictionary.registerOre("oreWither", ModBlocks.WITHER_ORE);
        OreDictionary.registerOre("oreWither", ModBlocks.NETHER_WITHER_ORE);
        OreDictionary.registerOre("boneWithered", ModItems.WITHERED_BONE);
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/world/ModWorldGen.java", f"""package com.withercraft.world;
import com.withercraft.config.WitherConfig;
import com.withercraft.init.ModBlocks;
import net.minecraft.block.state.pattern.BlockMatcher;
import net.minecraft.init.Blocks;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import net.minecraft.world.chunk.IChunkProvider;
import net.minecraft.world.gen.IChunkGenerator;
import net.minecraft.world.gen.feature.WorldGenMinable;
import net.minecraft.world.gen.feature.WorldGenerator;
import net.minecraftforge.fml.common.IWorldGenerator;
import java.util.Random;

public class ModWorldGen implements IWorldGenerator {L}
    private final WorldGenerator owOre = new WorldGenMinable(ModBlocks.WITHER_ORE.getDefaultState(), WitherConfig.witherOreVeinSize, BlockMatcher.forBlock(Blocks.STONE));
    private final WorldGenerator neOre = new WorldGenMinable(ModBlocks.NETHER_WITHER_ORE.getDefaultState(), WitherConfig.netherWitherOreVeinSize, BlockMatcher.forBlock(Blocks.NETHERRACK));

    @Override
    public void generate(Random r, int cx, int cz, World w, IChunkGenerator g, IChunkProvider p) {L}
        if (w.provider.getDimension() == 0) runGen(owOre, w, r, cx, cz, WitherConfig.witherOreChances, 5, 36);
        else if (w.provider.getDimension() == -1) runGen(neOre, w, r, cx, cz, WitherConfig.netherWitherOreChances, 10, 118);
    {G}
    private void runGen(WorldGenerator gen, World w, Random r, int cx, int cz, int ch, int minY, int maxY) {L}
        for (int i = 0; i < ch; i++) gen.generate(w, r, new BlockPos(cx * 16 + r.nextInt(16), minY + r.nextInt(maxY - minY), cz * 16 + r.nextInt(16)));
    {G}
{G}
""")
    print("gen_02a_blocks_items.py OK")

run()
