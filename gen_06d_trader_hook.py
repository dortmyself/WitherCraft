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
    write_file(f"{BASE_JAVA}/entity/WitherExileTrader.java", f"""package com.withercraft.entity;
import com.withercraft.WitherCraft;
import com.withercraft.config.WitherConfig;
import com.withercraft.init.ModBlocks;
import com.withercraft.init.ModItems;
import net.minecraft.entity.passive.EntityVillager;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.Items;
import net.minecraft.item.ItemStack;
import net.minecraft.util.EnumHand;
import net.minecraft.village.MerchantRecipe;
import net.minecraft.village.MerchantRecipeList;
import net.minecraftforge.event.entity.EntityJoinWorldEvent;
import net.minecraftforge.event.entity.player.PlayerInteractEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class WitherExileTrader {L}
    @SubscribeEvent
    public static void onSpawn(EntityJoinWorldEvent e) {L}
        if (!e.getWorld().isRemote && e.getEntity() instanceof EntityVillager && e.getEntity().dimension == WitherConfig.witheredDimensionId) {L}
            EntityVillager v = (EntityVillager) e.getEntity();
            v.setCustomNameTag("Торговец-Изгнанник");
            v.getEntityData().setBoolean("WitherExile", true);
        {G}
    {G}

    @SubscribeEvent
    public static void onInteract(PlayerInteractEvent.EntityInteract e) {L}
        if (!e.getWorld().isRemote && e.getTarget() instanceof EntityVillager && e.getTarget().getEntityData().getBoolean("WitherExile")) {L}
            EntityVillager v = (EntityVillager) e.getTarget();
            MerchantRecipeList list = v.getRecipes(e.getEntityPlayer());
            if (list != null && !v.getEntityData().getBoolean("TradesSet")) {L}
                v.getEntityData().setBoolean("TradesSet", true);
                list.clear();
                list.add(new MerchantRecipe(new ItemStack(ModItems.WITHERED_BONE, 8), new ItemStack(ModItems.WITHER_ARROW, 16)));
                list.add(new MerchantRecipe(new ItemStack(ModBlocks.ASH_WART, 6), new ItemStack(ModItems.WITHER_ESSENCE, 4)));
                list.add(new MerchantRecipe(new ItemStack(ModItems.WITHER_INGOT, 4), new ItemStack(ModItems.REINFORCED_WITHER_PLATE, 1)));
                list.add(new MerchantRecipe(new ItemStack(ModItems.WITHER_BLOCK, 2), new ItemStack(Items.SKULL, 1, 1)));
            {G}
        {G}
    {G}
{G}
""")

    # Обновляем ModBlocks.java со всеми полями блоков измерения и обелиска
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
    public static void init() {L}
        WITHER_ORE = new BlockWitherOre("wither_ore", false);
        NETHER_WITHER_ORE = new BlockWitherOre("nether_wither_ore", true);
        WITHER_ESSENCE_BLOCK = new BlockBase("wither_essence_block", Material.ROCK, 5.0F, 30.0F, "pickaxe", 2);
        WITHER_BLOCK = new BlockBase("wither_block", Material.IRON, 8.0F, 60.0F, "pickaxe", 3);
        IRON_OBSIDIAN = new BlockBase("iron_obsidian", Material.ROCK, 35.0F, 6000000.0F, "pickaxe", 3);
        CURSE_OBELISK = new BlockCurseObelisk();
    {G}
{G}
""")

    # Обновляем BiomeWitheredWastes.java со спавном визер-скелетов и редких торговцев-изгнанников
    write_file(f"{BASE_JAVA}/world/dim/BiomeWitheredWastes.java", f"""package com.withercraft.world.dim;
import com.withercraft.init.ModBlocks;
import net.minecraft.entity.monster.EntityWitherSkeleton;
import net.minecraft.entity.passive.EntityVillager;
import net.minecraft.world.biome.Biome;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;

public class BiomeWitheredWastes extends Biome {L}
    public BiomeWitheredWastes() {L}
        super(new BiomeProperties("The Withered Wastes").setBaseHeight(0.2F).setHeightVariation(0.25F).setTemperature(0.8F).setRainfall(0.0F).setRainDisabled());
        this.topBlock = ModBlocks.WITHERED_DIRT.getDefaultState();
        this.fillerBlock = ModBlocks.ASH_STONE.getDefaultState();
        this.spawnableCreatureList.clear();
        this.spawnableWaterCreatureList.clear();
        this.spawnableCaveCreatureList.clear();
        this.spawnableMonsterList.clear();
        this.spawnableMonsterList.add(new SpawnListEntry(EntityWitherSkeleton.class, 100, 2, 5));
        this.spawnableCreatureList.add(new SpawnListEntry(EntityVillager.class, 8, 1, 1));
    {G}
    @SideOnly(Side.CLIENT) @Override public int getSkyColorByTemp(float t) {L} return 0x160E1E; {G}
{G}
""")

    # Обновляем WitherCraft.java для автоматического вызова ModEquipment.init() и ModDimension.init()
    write_file(f"{BASE_JAVA}/WitherCraft.java", f"""package com.withercraft;
import com.withercraft.config.WitherConfig;
import com.withercraft.init.*;
import com.withercraft.proxy.CommonProxy;
import com.withercraft.world.ModWorldGen;
import com.withercraft.world.dim.ModDimension;
import net.minecraft.creativetab.CreativeTabs;
import net.minecraft.item.ItemStack;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.SidedProxy;
import net.minecraftforge.fml.common.event.FMLInitializationEvent;
import net.minecraftforge.fml.common.event.FMLPreInitializationEvent;
import net.minecraftforge.fml.common.registry.GameRegistry;

@Mod(modid = WitherCraft.MODID, name = WitherCraft.NAME, version = WitherCraft.VERSION)
public class WitherCraft {L}
    public static final String MODID = "withercraft";
    public static final String NAME = "Wither Craft";
    public static final String VERSION = "1.0.0";
    @Mod.Instance(MODID) public static WitherCraft instance;
    @SidedProxy(clientSide = "com.withercraft.proxy.ClientProxy", serverSide = "com.withercraft.proxy.CommonProxy")
    public static CommonProxy proxy;

    public static final CreativeTabs TAB = new CreativeTabs("withercraft_tab") {L}
        @Override public ItemStack getTabIconItem() {L} return new ItemStack(ModItems.WITHER_INGOT); {G}
    {G};

    @Mod.EventHandler public void preInit(FMLPreInitializationEvent e) {L}
        WitherConfig.init(e.getSuggestedConfigurationFile());
        ModBlocks.init();
        ModItems.init();
        ModEquipment.init();
        ModDimension.init();
        proxy.preInit(e);
    {G}
    @Mod.EventHandler public void init(FMLInitializationEvent e) {L}
        ModOreDict.register();
        GameRegistry.registerWorldGenerator(new ModWorldGen(), 0);
        proxy.init(e);
    {G}
{G}
""")
    print("gen_06d_trader_hook.py OK")

run()

