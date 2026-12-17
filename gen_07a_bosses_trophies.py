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
    write_file(f"{BASE_JAVA}/blocks/BlockBossTrophy.java", f"""package com.withercraft.blocks;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.SoundEvents;
import net.minecraft.util.*;
import net.minecraft.util.math.AxisAlignedBB;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.IBlockAccess;
import net.minecraft.world.World;

public class BlockBossTrophy extends BlockBase {L}
    private static final AxisAlignedBB BOX = new AxisAlignedBB(0.1875D, 0.0D, 0.1875D, 0.8125D, 0.625D, 0.8125D);
    private final float pitch;

    public BlockBossTrophy(String name, float pitch) {L}
        super(name, Material.IRON, 4.0F, 30.0F, "pickaxe", 2);
        this.pitch = pitch;
    {G}
    @Override public AxisAlignedBB getBoundingBox(IBlockState s, IBlockAccess w, BlockPos p) {L} return BOX; {G}
    @Override public boolean isOpaqueCube(IBlockState s) {L} return false; {G}
    @Override public boolean isFullCube(IBlockState s) {L} return false; {G}
    @Override public boolean onBlockActivated(World w, BlockPos pos, IBlockState s, EntityPlayer p, EnumHand h, EnumFacing f, float x, float y, float z) {L}
        if (!w.isRemote) w.playSound(null, pos, SoundEvents.ENTITY_WITHER_AMBIENT, SoundCategory.BLOCKS, 1.0F, pitch);
        return true;
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/entity/WitherBossHandler.java", f"""package com.withercraft.entity;
import com.withercraft.WitherCraft;
import com.withercraft.config.WitherConfig;
import com.withercraft.entropy.EntropyManager;
import com.withercraft.init.ModBlocks;
import com.withercraft.init.ModEquipment;
import com.withercraft.init.ModItems;
import com.withercraft.items.ItemWitherArmor;
import net.minecraft.entity.EntityLivingBase;
import net.minecraft.entity.SharedMonsterAttributes;
import net.minecraft.entity.boss.EntityWither;
import net.minecraft.entity.item.EntityItem;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.SoundEvents;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NBTTagCompound;
import net.minecraft.util.*;
import net.minecraft.util.text.TextComponentString;
import net.minecraft.world.WorldServer;
import net.minecraftforge.event.entity.living.LivingDropsEvent;
import net.minecraftforge.event.entity.living.LivingEvent;
import net.minecraftforge.event.entity.living.LivingHurtEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class WitherBossHandler {L}
    public static final DamageSource VOID_BOSS_DMG = new DamageSource("withercraft.void_boss").setDamageBypassesArmor().setDamageIsAbsolute();

    public static void setupBoss(EntityWither w, int tier) {L}
        NBTTagCompound t = w.getEntityData();
        t.setInteger("WitherBossTier", tier);
        t.setInteger("NextWindowTick", 120 + w.world.rand.nextInt(60));
        float hp = tier == 1 ? WitherConfig.boss1Health : (tier == 2 ? WitherConfig.boss2Health : WitherConfig.boss3Health);
        w.getEntityAttribute(SharedMonsterAttributes.MAX_HEALTH).setBaseValue(hp);
        w.setHealth(hp);
        w.setCustomNameTag(tier == 1 ? "Искажённый Иссушитель" : (tier == 2 ? "Владыка Разложения" : "Император Пустоты"));
    {G}

    @SubscribeEvent
    public static void onBossTick(LivingEvent.LivingUpdateEvent e) {L}
        if (e.getEntityLiving().world.isRemote || !(e.getEntityLiving() instanceof EntityWither)) return;
        EntityWither w = (EntityWither) e.getEntityLiving();
        NBTTagCompound t = w.getEntityData();
        int tier = t.getInteger("WitherBossTier");
        if (tier <= 0) return;

        int nextWin = t.getInteger("NextWindowTick") - 1;
        int winTicks = t.getInteger("ResonanceWindow");
        int brokenTicks = t.getInteger("ShieldBroken");

        if (brokenTicks > 0) {L}
            t.setInteger("ShieldBroken", brokenTicks - 1);
            return;
        {G}
        if (nextWin == 25) {L}
            w.world.playSound(null, w.getPosition(), SoundEvents.BLOCK_NOTE_BELL, SoundCategory.HOSTILE, 1.5F, 0.6F);
        {G} else if (nextWin <= 0) {L}
            winTicks = 14; // 0.7 seconds strict timing window
            nextWin = 130 + w.world.rand.nextInt(70);
            w.world.playSound(null, w.getPosition(), SoundEvents.ENTITY_EXPERIENCE_ORB_PICKUP, SoundCategory.HOSTILE, 1.8F, 1.8F);
            if (w.world instanceof WorldServer) {L}
                ((WorldServer) w.world).spawnParticle(EnumParticleTypes.DRAGON_BREATH, w.posX, w.posY + 1.5D, w.posZ, 35, 1.2D, 1.2D, 1.2D, 0.05D);
            {G}
        {G}
        if (winTicks > 0) winTicks--;
        t.setInteger("NextWindowTick", nextWin);
        t.setInteger("ResonanceWindow", winTicks);
    {G}

    @SubscribeEvent
    public static void onBossHurt(LivingHurtEvent e) {L}
        if (e.getEntityLiving().world.isRemote) return;
        if (e.getEntityLiving() instanceof EntityWither) {L}
            EntityWither w = (EntityWither) e.getEntityLiving();
            NBTTagCompound t = w.getEntityData();
            int tier = t.getInteger("WitherBossTier");
            if (tier <= 0) return;

            if (t.getInteger("ShieldBroken") > 0) {L}
                e.setAmount(e.getAmount() * 2.5F);
                return;
            {G}
            if (t.getInteger("ResonanceWindow") > 0 && e.getSource().getTrueSource() instanceof EntityPlayer) {L}
                EntityPlayer p = (EntityPlayer) e.getSource().getTrueSource();
                Item held = p.getHeldItemMainhand().getItem();
                if (held == ModItems.WITHER_SWORD || held == ModItems.WITHER_PAXEL || held == ModEquipment.VOID_SCYTHE || e.getSource().isProjectile()) {L}
                    t.setInteger("ResonanceWindow", 0);
                    t.setInteger("ShieldBroken", 80);
                    e.setAmount(e.getAmount() * 2.5F);
                    EntropyManager.addEntropy(p, -20.0F);
                    w.world.playSound(null, w.getPosition(), SoundEvents.BLOCK_GLASS_BREAK, SoundCategory.HOSTILE, 1.6F, 0.7F);
                    p.sendStatusMessage(new TextComponentString("ИДЕАЛЬНЫЙ ТАЙМИНГ! Щит Пустоты пробит!"), true);
                    return;
                {G}
            {G}
            e.setAmount(e.getAmount() * 0.10F);
            if (e.getSource().getTrueSource() instanceof EntityPlayer) {L}
                EntityPlayer p = (EntityPlayer) e.getSource().getTrueSource();
                EntropyManager.addEntropy(p, 25.0F);
                p.knockBack(w, 1.1F, w.posX - p.posX, w.posZ - p.posZ);
                w.world.playSound(null, w.getPosition(), SoundEvents.ITEM_SHIELD_BLOCK, SoundCategory.HOSTILE, 1.2F, 0.6F);
            {G}
        {G} else if (e.getEntityLiving() instanceof EntityPlayer && e.getSource().getTrueSource() instanceof EntityWither) {L}
            int tier = e.getSource().getTrueSource().getEntityData().getInteger("WitherBossTier");
            if (tier >= 2 && e.getSource() != VOID_BOSS_DMG) {L}
                EntityPlayer p = (EntityPlayer) e.getEntityLiving();
                int armorTier = ItemWitherArmor.getFullSetTier(p);
                float raw = tier == 2 ? 18.0F : 34.0F;
                float finalDmg = (tier == 3 && armorTier == 3) ? raw * (1.0F - WitherConfig.voidOverlordDamageReduction) : (tier == 2 && armorTier >= 2 ? raw * 0.25F : raw);
                e.setCanceled(true);
                p.attackEntityFrom(VOID_BOSS_DMG, finalDmg);
            {G}
        {G}
    {G}

    @SubscribeEvent
    public static void onBossDrops(LivingDropsEvent e) {L}
        if (e.getEntityLiving() instanceof EntityWither) {L}
            int tier = e.getEntityLiving().getEntityData().getInteger("WitherBossTier");
            if (tier == 1) {L}
                e.getDrops().add(new EntityItem(e.getEntityLiving().world, e.getEntityLiving().posX, e.getEntityLiving().posY, e.getEntityLiving().posZ, new ItemStack(ModItems.BOSS1_STAR)));
                e.getDrops().add(new EntityItem(e.getEntityLiving().world, e.getEntityLiving().posX, e.getEntityLiving().posY, e.getEntityLiving().posZ, new ItemStack(ModBlocks.TROPHY_BOSS1)));
            {G} else if (tier == 2) {L}
                e.getDrops().add(new EntityItem(e.getEntityLiving().world, e.getEntityLiving().posX, e.getEntityLiving().posY, e.getEntityLiving().posZ, new ItemStack(ModItems.BOSS2_STAR)));
                e.getDrops().add(new EntityItem(e.getEntityLiving().world, e.getEntityLiving().posX, e.getEntityLiving().posY, e.getEntityLiving().posZ, new ItemStack(ModBlocks.TROPHY_BOSS2)));
            {G} else if (tier == 3) {L}
                e.getDrops().add(new EntityItem(e.getEntityLiving().world, e.getEntityLiving().posX, e.getEntityLiving().posY, e.getEntityLiving().posZ, new ItemStack(ModItems.BOSS3_STAR)));
                e.getDrops().add(new EntityItem(e.getEntityLiving().world, e.getEntityLiving().posX, e.getEntityLiving().posY, e.getEntityLiving().posZ, new ItemStack(ModBlocks.TROPHY_BOSS3)));
            {G}
        {G}
    {G}
{G}
""")
    print("gen_07a_bosses_trophies.py OK")

run()
