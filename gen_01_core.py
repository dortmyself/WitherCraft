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
    write_file("src/main/resources/mcmod.info", f"""{B1}
  {L}
    "modid": "withercraft",
    "name": "Wither Craft",
    "description": "Dark RPG and Void Energy expansion for Minecraft 1.12.2",
    "version": "1.0.0",
    "mcversion": "1.12.2",
    "authorList": {B1}"dortmyself"{B2}
  {G}
{B2}""")

    write_file(f"{BASE_JAVA}/WitherCraft.java", f"""package com.withercraft;

import com.withercraft.config.WitherConfig;
import com.withercraft.init.ModBlocks;
import com.withercraft.init.ModItems;
import com.withercraft.init.ModOreDict;
import com.withercraft.proxy.CommonProxy;
import com.withercraft.world.ModWorldGen;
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

    @Mod.Instance(MODID)
    public static WitherCraft instance;

    @SidedProxy(clientSide = "com.withercraft.proxy.ClientProxy", serverSide = "com.withercraft.proxy.CommonProxy")
    public static CommonProxy proxy;

    public static final CreativeTabs TAB = new CreativeTabs("withercraft_tab") {L}
        @Override
        public ItemStack getTabIconItem() {L}
            return new ItemStack(ModItems.WITHER_INGOT);
        {G}
    {G};

    @Mod.EventHandler
    public void preInit(FMLPreInitializationEvent event) {L}
        WitherConfig.init(event.getSuggestedConfigurationFile());
        ModBlocks.init();
        ModItems.init();
        proxy.preInit(event);
    {G}

    @Mod.EventHandler
    public void init(FMLInitializationEvent event) {L}
        ModOreDict.register();
        GameRegistry.registerWorldGenerator(new ModWorldGen(), 0);
        proxy.init(event);
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/proxy/CommonProxy.java", f"""package com.withercraft.proxy;

import net.minecraft.item.Item;
import net.minecraftforge.fml.common.event.FMLInitializationEvent;
import net.minecraftforge.fml.common.event.FMLPreInitializationEvent;

public class CommonProxy {L}
    public void preInit(FMLPreInitializationEvent event) {L}{G}
    public void init(FMLInitializationEvent event) {L}{G}
    public void registerItemRenderer(Item item, int meta, String id) {L}{G}
{G}
""")

    write_file(f"{BASE_JAVA}/proxy/ClientProxy.java", f"""package com.withercraft.proxy;

import net.minecraft.client.renderer.block.model.ModelResourceLocation;
import net.minecraft.item.Item;
import net.minecraftforge.client.model.ModelLoader;

public class ClientProxy extends CommonProxy {L}
    @Override
    public void registerItemRenderer(Item item, int meta, String id) {L}
        ModelLoader.setCustomModelResourceLocation(item, meta, new ModelResourceLocation(item.getRegistryName(), id));
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/config/WitherConfig.java", f"""package com.withercraft.config;

import net.minecraftforge.common.config.Configuration;
import java.io.File;

public class WitherConfig {L}
    public static Configuration config;
    public static int witheredDimensionId = 77;
    public static int witherOreVeinSize = 6;
    public static int witherOreChances = 8;
    public static int netherWitherOreVeinSize = 8;
    public static int netherWitherOreChances = 12;
    public static int coalAshGenFePerTick = 40;
    public static int essenceGenFePerTick = 240;
    public static int supernovaReactorFePerTick = 12000;
    public static float boss1Health = 600.0F;
    public static float boss2Health = 1500.0F;
    public static float boss3Health = 4000.0F;
    public static float voidOverlordDamageReduction = 0.88F;

    public static void init(File file) {L}
        config = new Configuration(file);
        config.load();
        witheredDimensionId = config.getInt("witheredDimensionId", "dimensions", 77, -1000, 1000, "Withered Wastes Dimension ID");
        witherOreVeinSize = config.getInt("witherOreVeinSize", "worldgen", 6, 1, 32, "Overworld Wither Ore vein size");
        witherOreChances = config.getInt("witherOreChances", "worldgen", 8, 0, 64, "Overworld Wither Ore veins per chunk");
        netherWitherOreVeinSize = config.getInt("netherWitherOreVeinSize", "worldgen", 8, 1, 32, "Nether Wither Ore vein size");
        netherWitherOreChances = config.getInt("netherWitherOreChances", "worldgen", 12, 0, 64, "Nether Wither Ore veins per chunk");
        coalAshGenFePerTick = config.getInt("coalAshGenFePerTick", "energy", 40, 1, 100000, "Coal-Ash Generator FE/t");
        essenceGenFePerTick = config.getInt("essenceGenFePerTick", "energy", 240, 1, 100000, "Wither Essence Generator FE/t");
        supernovaReactorFePerTick = config.getInt("supernovaReactorFePerTick", "energy", 12000, 100, 10000000, "Supernova Reactor FE/t");
        boss1Health = config.getFloat("boss1Health", "bosses", 600.0F, 100.0F, 100000.0F, "Corrupted Wither HP");
        boss2Health = config.getFloat("boss2Health", "bosses", 1500.0F, 200.0F, 100000.0F, "Lord of Decay HP");
        boss3Health = config.getFloat("boss3Health", "bosses", 4000.0F, 500.0F, 100000.0F, "Emperor of the Void HP");
        voidOverlordDamageReduction = config.getFloat("voidOverlordDamageReduction", "bosses", 0.88F, 0.50F, 0.99F, "Void damage reduction with full Tier 3 armor");
        if (config.hasChanged()) config.save();
    {G}
{G}
""")
    print("gen_01_core.py OK")

run()
