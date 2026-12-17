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
    write_file(f"{BASE_JAVA}/init/ModEquipment.java", f"""package com.withercraft.init;
import com.withercraft.WitherCraft;
import com.withercraft.items.*;
import net.minecraft.entity.EntityLivingBase;
import net.minecraft.init.MobEffects;
import net.minecraft.init.PotionTypes;
import net.minecraft.init.SoundEvents;
import net.minecraft.inventory.EntityEquipmentSlot;
import net.minecraft.item.*;
import net.minecraft.potion.PotionEffect;
import net.minecraft.potion.PotionHelper;
import net.minecraft.potion.PotionType;
import net.minecraftforge.common.util.EnumHelper;
import net.minecraftforge.fml.common.registry.ForgeRegistries;

public class ModEquipment {L}
    public static final ItemArmor.ArmorMaterial BONE_MAT = EnumHelper.addArmorMaterial("WITHER_BONE", WitherCraft.MODID + ":wither_bone", 26, new int{B1}3, 6, 7, 3{B2}, 12, SoundEvents.ITEM_ARMOR_EQUIP_IRON, 1.0F);
    public static final ItemArmor.ArmorMaterial WITHER_MAT = EnumHelper.addArmorMaterial("WITHER_INGOT", WitherCraft.MODID + ":wither_ingot", 48, new int{B1}4, 7, 9, 4{B2}, 18, SoundEvents.ITEM_ARMOR_EQUIP_DIAMOND, 3.0F);
    public static final ItemArmor.ArmorMaterial OVERLORD_MAT = EnumHelper.addArmorMaterial("VOID_OVERLORD", WitherCraft.MODID + ":void_overlord", 95, new int{B1}6, 9, 11, 6{B2}, 25, SoundEvents.ITEM_ARMOR_EQUIP_DIAMOND, 5.0F);
    public static final Item.ToolMaterial WITHER_TOOL = EnumHelper.addToolMaterial("WITHER_TOOL", 4, 2800, 12.0F, 6.5F, 18);

    public static Item BONE_HELMET, BONE_CHESTPLATE, BONE_LEGGINGS, BONE_BOOTS;
    public static Item WITHER_HELMET, WITHER_CHESTPLATE, WITHER_LEGGINGS, WITHER_BOOTS;
    public static Item OVERLORD_HELMET, OVERLORD_CHESTPLATE, OVERLORD_LEGGINGS, OVERLORD_BOOTS;
    public static Item WITHER_SWORD, WITHER_PICKAXE, WITHER_AXE, WITHER_SHOVEL, WITHER_HOE, WITHER_PAXEL, VOID_SCYTHE;
    public static Item WITHER_BOW, WITHER_CROSSBOW, WITHER_ARROW, WITHER_AMULET, ENTROPY_STABILIZER;

    public static void init() {L}
        BONE_HELMET = new ItemWitherArmor("wither_bone_helmet", BONE_MAT, 1, EntityEquipmentSlot.HEAD, 1);
        BONE_CHESTPLATE = new ItemWitherArmor("wither_bone_chestplate", BONE_MAT, 1, EntityEquipmentSlot.CHEST, 1);
        BONE_LEGGINGS = new ItemWitherArmor("wither_bone_leggings", BONE_MAT, 2, EntityEquipmentSlot.LEGS, 1);
        BONE_BOOTS = new ItemWitherArmor("wither_bone_boots", BONE_MAT, 1, EntityEquipmentSlot.FEET, 1);

        WITHER_HELMET = new ItemWitherArmor("wither_helmet", WITHER_MAT, 1, EntityEquipmentSlot.HEAD, 2);
        WITHER_CHESTPLATE = new ItemWitherArmor("wither_chestplate", WITHER_MAT, 1, EntityEquipmentSlot.CHEST, 2);
        WITHER_LEGGINGS = new ItemWitherArmor("wither_leggings", WITHER_MAT, 2, EntityEquipmentSlot.LEGS, 2);
        WITHER_BOOTS = new ItemWitherArmor("wither_boots", WITHER_MAT, 1, EntityEquipmentSlot.FEET, 2);

        OVERLORD_HELMET = new ItemWitherArmor("void_overlord_helmet", OVERLORD_MAT, 1, EntityEquipmentSlot.HEAD, 3);
        OVERLORD_CHESTPLATE = new ItemWitherArmor("void_overlord_chestplate", OVERLORD_MAT, 1, EntityEquipmentSlot.CHEST, 3);
        OVERLORD_LEGGINGS = new ItemWitherArmor("void_overlord_leggings", OVERLORD_MAT, 2, EntityEquipmentSlot.LEGS, 3);
        OVERLORD_BOOTS = new ItemWitherArmor("void_overlord_boots", OVERLORD_MAT, 1, EntityEquipmentSlot.FEET, 3);

        WITHER_SWORD = new ItemSword(WITHER_TOOL) {L}
            @Override public boolean hitEntity(ItemStack s, EntityLivingBase t, EntityLivingBase a) {L}
                t.addPotionEffect(new PotionEffect(MobEffects.WITHER, 100, 2));
                return super.hitEntity(s, t, a);
            {G}
        {G}.setUnlocalizedName(WitherCraft.MODID + ".wither_sword").setRegistryName("wither_sword").setCreativeTab(WitherCraft.TAB);
        ModItems.ITEMS.add(WITHER_SWORD);

        WITHER_PICKAXE = new ItemPickaxe(WITHER_TOOL) {L}{G}.setUnlocalizedName(WitherCraft.MODID + ".wither_pickaxe").setRegistryName("wither_pickaxe").setCreativeTab(WitherCraft.TAB);
        ModItems.ITEMS.add(WITHER_PICKAXE);
        WITHER_AXE = new ItemAxe(WITHER_TOOL, 10.5F, -2.9F) {L}{G}.setUnlocalizedName(WitherCraft.MODID + ".wither_axe").setRegistryName("wither_axe").setCreativeTab(WitherCraft.TAB);
        ModItems.ITEMS.add(WITHER_AXE);
        WITHER_SHOVEL = new ItemSpade(WITHER_TOOL).setUnlocalizedName(WitherCraft.MODID + ".wither_shovel").setRegistryName("wither_shovel").setCreativeTab(WitherCraft.TAB);
        ModItems.ITEMS.add(WITHER_SHOVEL);
        WITHER_HOE = new ItemHoe(WITHER_TOOL).setUnlocalizedName(WitherCraft.MODID + ".wither_hoe").setRegistryName("wither_hoe").setCreativeTab(WitherCraft.TAB);
        ModItems.ITEMS.add(WITHER_HOE);

        WITHER_PAXEL = new ItemWitherPaxel(WITHER_TOOL);
        VOID_SCYTHE = new ItemVoidScythe(WITHER_TOOL);
        WITHER_BOW = new ItemWitherRanged("wither_bow", false);
        WITHER_CROSSBOW = new ItemWitherRanged("wither_crossbow", true);
        WITHER_ARROW = new ItemBase("wither_arrow");
        WITHER_AMULET = new ItemWitherAmulet();
        ENTROPY_STABILIZER = new ItemEntropyStabilizer();

        ModItems.WITHER_SWORD = WITHER_SWORD;
        ModItems.WITHER_PAXEL = WITHER_PAXEL;
        ModItems.WITHER_ARROW = WITHER_ARROW;

        PotionType wp = new PotionType("wither", new PotionEffect(MobEffects.WITHER, 600, 1)).setRegistryName(WitherCraft.MODID, "wither_potion");
        ForgeRegistries.POTION_TYPES.register(wp);
        PotionHelper.addMix(PotionTypes.AWKWARD, ModItems.WITHER_ESSENCE, wp);
    {G}
{G}
""")
    print("gen_05a_equipment_reg.py OK")

run()
