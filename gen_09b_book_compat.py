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
    write_file(f"{BASE_JAVA}/items/ItemVoidBook.java", f"""package com.withercraft.items;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.item.ItemStack;
import net.minecraft.util.*;
import net.minecraft.util.text.TextComponentString;
import net.minecraft.world.World;

public class ItemVoidBook extends ItemBase {L}
    public ItemVoidBook() {L} super("void_book"); setMaxStackSize(1); {G}
    @Override
    public ActionResult<ItemStack> onItemRightClick(World w, EntityPlayer p, EnumHand h) {L}
        if (!w.isRemote) {L}
            p.sendMessage(new TextComponentString("§5=== Книга Пустоты (Wither Craft) ==="));
            p.sendMessage(new TextComponentString("§71. §f4 Иссушенные кости -> 2 Эссенции (в дробилках 1:1)."));
            p.sendMessage(new TextComponentString("§72. §fСмешанный слиток (золото+железо+редстоун+алмаз) + 4 Блока Эссенции = Слиток Иссушения."));
            p.sendMessage(new TextComponentString("§73. §fПортал в Иссушенные Пустоши: рамка из Железного Обсидиана + Огниво Иссушения."));
            p.sendMessage(new TextComponentString("§74. §fБоссы (T1/T2/T3): бей в Окно Резонанса (0.7 сек после звона), чтобы пробить Щит!"));
        {G}
        return new ActionResult<>(EnumActionResult.SUCCESS, p.getHeldItem(h));
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/compat/ModCompat.java", f"""package com.withercraft.compat;
import com.withercraft.init.ModItems;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NBTTagCompound;
import net.minecraftforge.fml.common.Loader;
import net.minecraftforge.fml.common.event.FMLInterModComms;

public class ModCompat {L}
    public static void init() {L}
        if (Loader.isModLoaded("thermalexpansion")) {L}
            NBTTagCompound tag = new NBTTagCompound();
            tag.setInteger("energy", 3000);
            tag.setTag("input", new ItemStack(ModItems.WITHERED_BONE, 1).writeToNBT(new NBTTagCompound()));
            tag.setTag("primaryOutput", new ItemStack(ModItems.WITHER_ESSENCE, 1).writeToNBT(new NBTTagCompound()));
            tag.setTag("secondaryOutput", new ItemStack(ModItems.WITHER_ESSENCE, 1).writeToNBT(new NBTTagCompound()));
            tag.setInteger("secondaryChance", 25);
            FMLInterModComms.sendMessage("thermalexpansion", "addpulverizerrecipe", tag);
        {G}
    {G}
{G}
""")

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
    public static Block TROPHY_BOSS1, TROPHY_BOSS2, TROPHY_BOSS3, GRIM_SCARECROW, ALTAR_CORE;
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
        ALTAR_CORE = new BlockTransmutationAltar();
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/WitherCraft.java", f"""package com.withercraft;
import com.withercraft.compat.ModCompat;
import com.withercraft.config.WitherConfig;
import com.withercraft.init.*;
import com.withercraft.items.ItemVoidBook;
import com.withercraft.proxy.CommonProxy;
import com.withercraft.world.DungeonWorldGen;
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
        ModEnergy.init();
        ModDimension.init();
        new ItemVoidBook();
        proxy.preInit(e);
    {G}
    @Mod.EventHandler public void init(FMLInitializationEvent e) {L}
        ModOreDict.register();
        ModCompat.init();
        GameRegistry.registerWorldGenerator(new ModWorldGen(), 0);
        GameRegistry.registerWorldGenerator(new DungeonWorldGen(), 1);
        proxy.init(e);
    {G}
{G}
""")

    write_file(f"{BASE_RES}/models/item/void_book.json", f"""{L} "parent": "item/generated", "textures": {L} "layer0": "items/book_enchanted" {G} {G}""")
    write_file(f"{BASE_RES}/recipes/void_book.json", f"""{L} "type": "minecraft:crafting_shapeless", "ingredients": {B1} {L}"item":"minecraft:book"{G}, {L}"item":"withercraft:wither_essence"{G} {B2}, "result": {L}"item":"withercraft:void_book","count":1{G} {G}""")
    print("gen_09b_book_compat.py OK")

run()

