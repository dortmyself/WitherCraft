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
    write_file(f"{BASE_JAVA}/items/ItemWitherRanged.java", f"""package com.withercraft.items;
import com.withercraft.WitherCraft;
import com.withercraft.init.ModItems;
import net.minecraft.entity.EntityLivingBase;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.entity.projectile.EntityTippedArrow;
import net.minecraft.init.MobEffects;
import net.minecraft.init.SoundEvents;
import net.minecraft.item.ItemBow;
import net.minecraft.item.ItemStack;
import net.minecraft.potion.PotionEffect;
import net.minecraft.stats.StatList;
import net.minecraft.util.*;
import net.minecraft.world.World;

public class ItemWitherRanged extends ItemBow {L}
    private final boolean isCrossbow;
    public ItemWitherRanged(String name, boolean isCrossbow) {L}
        this.isCrossbow = isCrossbow;
        setUnlocalizedName(WitherCraft.MODID + "." + name);
        setRegistryName(name);
        setCreativeTab(WitherCraft.TAB);
        setMaxDamage(isCrossbow ? 1800 : 1200);
        ModItems.ITEMS.add(this);
    {G}
    private ItemStack findAmmo(EntityPlayer p) {L}
        if (p.getHeldItem(EnumHand.OFF_HAND).getItem() == ModItems.WITHER_ARROW) return p.getHeldItem(EnumHand.OFF_HAND);
        if (p.getHeldItem(EnumHand.MAIN_HAND).getItem() == ModItems.WITHER_ARROW) return p.getHeldItem(EnumHand.MAIN_HAND);
        for (int i = 0; i < p.inventory.getSizeInventory(); ++i) {L}
            ItemStack s = p.inventory.getStackInSlot(i);
            if (s.getItem() == ModItems.WITHER_ARROW) return s;
        {G}
        return ItemStack.EMPTY;
    {G}
    @Override public ActionResult<ItemStack> onItemRightClick(World w, EntityPlayer p, EnumHand h) {L}
        ItemStack st = p.getHeldItem(h);
        if (!p.capabilities.isCreativeMode && findAmmo(p).isEmpty()) return new ActionResult<>(EnumActionResult.FAIL, st);
        p.setActiveHand(h);
        return new ActionResult<>(EnumActionResult.SUCCESS, st);
    {G}
    @Override public void onPlayerStoppedUsing(ItemStack st, World w, EntityLivingBase el, int timeLeft) {L}
        if (!(el instanceof EntityPlayer)) return;
        EntityPlayer p = (EntityPlayer) el;
        ItemStack ammo = findAmmo(p);
        if (ammo.isEmpty() && !p.capabilities.isCreativeMode) return;
        float v = getArrowVelocity(this.getMaxItemUseDuration(st) - timeLeft);
        if (v < 0.1F) return;
        if (!w.isRemote) {L}
            EntityTippedArrow arrow = new EntityTippedArrow(w, p);
            arrow.addEffect(new PotionEffect(MobEffects.WITHER, 140, 2));
            arrow.setDamage(isCrossbow ? 7.5D : 5.5D);
            arrow.shoot(p, p.rotationPitch, p.rotationYaw, 0.0F, v * (isCrossbow ? 4.2F : 3.4F), 0.5F);
            if (v >= 1.0F) arrow.setIsCritical(true);
            st.damageItem(1, p);
            w.spawnEntity(arrow);
        {G}
        w.playSound(null, p.posX, p.posY, p.posZ, SoundEvents.ENTITY_ARROW_SHOOT, SoundCategory.PLAYERS, 1.0F, 0.7F);
        if (!p.capabilities.isCreativeMode && !ammo.isEmpty()) ammo.shrink(1);
        p.addStat(StatList.getObjectUseStats(this));
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/items/ItemWitherAmulet.java", f"""package com.withercraft.items;
import net.minecraft.entity.Entity;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.MobEffects;
import net.minecraft.item.ItemStack;
import net.minecraft.potion.PotionEffect;
import net.minecraft.world.World;

public class ItemWitherAmulet extends ItemBase {L}
    public ItemWitherAmulet() {L} super("wither_amulet"); setMaxStackSize(1); {G}
    @Override public void onUpdate(ItemStack st, World w, Entity e, int slot, boolean sel) {L}
        if (!w.isRemote && e instanceof EntityPlayer) {L}
            EntityPlayer p = (EntityPlayer) e;
            if (p.isPotionActive(MobEffects.WITHER)) p.removePotionEffect(MobEffects.WITHER);
            if (p.isBurning()) p.extinguish();
            p.addPotionEffect(new PotionEffect(MobEffects.FIRE_RESISTANCE, 40, 0, true, false));
        {G}
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/enchantments/ModEnchantments.java", f"""package com.withercraft.enchantments;
import com.withercraft.WitherCraft;
import com.withercraft.init.ModItems;
import net.minecraft.enchantment.*;
import net.minecraft.entity.EntityLivingBase;
import net.minecraft.entity.item.EntityItem;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.MobEffects;
import net.minecraft.inventory.EntityEquipmentSlot;
import net.minecraft.item.ItemStack;
import net.minecraft.potion.PotionEffect;
import net.minecraftforge.event.RegistryEvent;
import net.minecraftforge.event.entity.living.LivingDropsEvent;
import net.minecraftforge.event.entity.living.LivingHurtEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class ModEnchantments {L}
    public static final Enchantment SEAL_OF_DECAY = new Enchantment(Enchantment.Rarity.RARE, EnumEnchantmentType.WEAPON, new EntityEquipmentSlot{B1} EntityEquipmentSlot.MAINHAND {B2}) {L}
        @Override public int getMaxLevel() {L} return 3; {G}
    {G}.setRegistryName(WitherCraft.MODID, "seal_of_decay").setName(WitherCraft.MODID + ".seal_of_decay");

    public static final Enchantment AURA_OF_DECAY = new Enchantment(Enchantment.Rarity.RARE, EnumEnchantmentType.ARMOR_CHEST, new EntityEquipmentSlot{B1} EntityEquipmentSlot.CHEST {B2}) {L}
        @Override public int getMaxLevel() {L} return 2; {G}
    {G}.setRegistryName(WitherCraft.MODID, "aura_of_decay").setName(WitherCraft.MODID + ".aura_of_decay");

    public static final Enchantment VOID_SHOT = new Enchantment(Enchantment.Rarity.RARE, EnumEnchantmentType.BOW, new EntityEquipmentSlot{B1} EntityEquipmentSlot.MAINHAND {B2}) {L}
        @Override public int getMaxLevel() {L} return 1; {G}
    {G}.setRegistryName(WitherCraft.MODID, "void_shot").setName(WitherCraft.MODID + ".void_shot");

    @SubscribeEvent public static void onReg(RegistryEvent.Register<Enchantment> e) {L} e.getRegistry().registerAll(SEAL_OF_DECAY, AURA_OF_DECAY, VOID_SHOT); {G}

    @SubscribeEvent public static void onDrops(LivingDropsEvent e) {L}
        if (e.getSource().getTrueSource() instanceof EntityPlayer && e.getEntityLiving().getMaxHealth() >= 20.0F) {L}
            EntityPlayer p = (EntityPlayer) e.getSource().getTrueSource();
            int lvl = EnchantmentHelper.getMaxEnchantmentLevel(SEAL_OF_DECAY, p);
            if (p.getHeldItemMainhand().getItem() == ModItems.WITHER_SWORD) lvl = Math.max(lvl, 1);
            if (p.getHeldItemMainhand().getItem() == ModItems.WITHER_PAXEL) lvl = Math.max(lvl, 2);
            if (lvl > 0 && e.getEntityLiving().world.rand.nextFloat() < 0.20F * lvl)
                e.getDrops().add(new EntityItem(e.getEntityLiving().world, e.getEntityLiving().posX, e.getEntityLiving().posY, e.getEntityLiving().posZ, new ItemStack(ModItems.WITHER_ESSENCE, 1 + e.getEntityLiving().world.rand.nextInt(lvl))));
        {G}
    {G}

    @SubscribeEvent public static void onHurt(LivingHurtEvent e) {L}
        if (e.getEntityLiving() instanceof EntityPlayer && e.getSource().getTrueSource() instanceof EntityLivingBase) {L}
            int lvl = EnchantmentHelper.getMaxEnchantmentLevel(AURA_OF_DECAY, (EntityPlayer) e.getEntityLiving());
            if (lvl > 0) ((EntityLivingBase) e.getSource().getTrueSource()).addPotionEffect(new PotionEffect(MobEffects.WITHER, 80 * lvl, lvl - 1));
        {G}
    {G}
{G}
""")
    print("gen_04c_ranged_enchants.py OK")

run()

