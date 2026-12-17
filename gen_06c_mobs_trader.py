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
    write_file(f"{BASE_JAVA}/blocks/BlockCurseObelisk.java", f"""package com.withercraft.blocks;
import com.withercraft.init.ModItems;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.item.EntityItem;
import net.minecraft.entity.monster.EntityWitherSkeleton;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.Blocks;
import net.minecraft.init.SoundEvents;
import net.minecraft.item.ItemStack;
import net.minecraft.util.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.text.TextComponentString;
import net.minecraft.world.World;

public class BlockCurseObelisk extends BlockBase {L}
    public BlockCurseObelisk() {L} super("curse_obelisk", Material.ROCK, 15.0F, 6000000.0F, "pickaxe", 3); {G}
    @Override
    public boolean onBlockActivated(World w, BlockPos pos, IBlockState s, EntityPlayer p, EnumHand h, EnumFacing f, float x, float y, float z) {L}
        ItemStack held = p.getHeldItem(h);
        if (held.getItem() == ModItems.WITHER_ESSENCE) {L}
            if (!w.isRemote) {L}
                if (!p.capabilities.isCreativeMode) held.shrink(1);
                for (int i = 0; i < 6; i++) {L}
                    EntityWitherSkeleton sk = new EntityWitherSkeleton(w);
                    sk.setPosition(pos.getX() + (w.rand.nextDouble() - 0.5D) * 8.0D, pos.getY() + 1.0D, pos.getZ() + (w.rand.nextDouble() - 0.5D) * 8.0D);
                    sk.getEntityData().setInteger("WitherVariant", 1 + (i % 4));
                    w.spawnEntity(sk);
                {G}
                w.setBlockState(pos, Blocks.CHEST.getDefaultState());
                w.spawnEntity(new EntityItem(w, pos.getX() + 0.5D, pos.getY() + 1.2D, pos.getZ() + 0.5D, new ItemStack(ModItems.REINFORCED_WITHER_PLATE, 1)));
                w.playSound(null, pos, SoundEvents.ENTITY_WITHER_SPAWN, SoundCategory.HOSTILE, 0.8F, 1.2F);
                p.sendStatusMessage(new TextComponentString("Обелиск Проклятия пробудился! Стражи призваны!"), true);
            {G}
            return true;
        {G}
        return false;
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/entity/WitherVariantHandler.java", f"""package com.withercraft.entity;
import com.withercraft.WitherCraft;
import com.withercraft.config.WitherConfig;
import com.withercraft.init.ModItems;
import net.minecraft.entity.SharedMonsterAttributes;
import net.minecraft.entity.item.EntityItem;
import net.minecraft.entity.monster.EntityWitherSkeleton;
import net.minecraft.init.Items;
import net.minecraft.init.MobEffects;
import net.minecraft.inventory.EntityEquipmentSlot;
import net.minecraft.item.ItemStack;
import net.minecraft.potion.PotionEffect;
import net.minecraftforge.event.entity.EntityJoinWorldEvent;
import net.minecraftforge.event.entity.living.LivingDropsEvent;
import net.minecraftforge.event.entity.living.LivingHurtEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class WitherVariantHandler {L}
    @SubscribeEvent
    public static void onSpawn(EntityJoinWorldEvent e) {L}
        if (e.getWorld().isRemote || !(e.getEntity() instanceof EntityWitherSkeleton)) return;
        EntityWitherSkeleton sk = (EntityWitherSkeleton) e.getEntity();
        if (sk.getEntityData().getBoolean("WitherInitDone")) return;
        sk.getEntityData().setBoolean("WitherInitDone", true);

        int var = sk.getEntityData().getInteger("WitherVariant");
        if (var == 0 && sk.dimension == WitherConfig.witheredDimensionId) var = sk.world.rand.nextInt(5);
        sk.getEntityData().setInteger("WitherVariant", var);

        if (var == 1) {L} // Wither Archer
            sk.setCustomNameTag("Визер-Лучник");
            sk.setItemStackToSlot(EntityEquipmentSlot.MAINHAND, new ItemStack(Items.BOW));
        {G} else if (var == 2) {L} // Ashen Berserker
            sk.setCustomNameTag("Пепельный Берсерк");
            sk.getEntityAttribute(SharedMonsterAttributes.MOVEMENT_SPEED).setBaseValue(0.36D);
            sk.getEntityAttribute(SharedMonsterAttributes.ATTACK_DAMAGE).setBaseValue(11.0D);
        {G} else if (var == 3) {L} // Decay Knight
            sk.setCustomNameTag("Рыцарь Разложения");
            sk.getEntityAttribute(SharedMonsterAttributes.MAX_HEALTH).setBaseValue(60.0D);
            sk.setHealth(60.0F);
            sk.setItemStackToSlot(EntityEquipmentSlot.CHEST, new ItemStack(Items.DIAMOND_CHESTPLATE));
        {G} else if (var == 4) {L} // Void Necromancer
            sk.setCustomNameTag("Некромант Пустоты");
            sk.getEntityAttribute(SharedMonsterAttributes.MAX_HEALTH).setBaseValue(90.0D);
            sk.setHealth(90.0F);
        {G}
    {G}

    @SubscribeEvent
    public static void onHit(LivingHurtEvent e) {L}
        if (e.getSource().getTrueSource() instanceof EntityWitherSkeleton) {L}
            int var = e.getSource().getTrueSource().getEntityData().getInteger("WitherVariant");
            if (var == 2) e.getEntityLiving().setFire(5);
            if (var == 4) e.getEntityLiving().addPotionEffect(new PotionEffect(MobEffects.BLINDNESS, 60, 0));
        {G}
    {G}

    @SubscribeEvent
    public static void onDrops(LivingDropsEvent e) {L}
        if (e.getEntityLiving() instanceof EntityWitherSkeleton) {L}
            boolean storm = e.getEntityLiving().dimension == WitherConfig.witheredDimensionId && (e.getEntityLiving().world.getWorldTime() / 6000L) % 3L == 0L;
            int count = (1 + e.getEntityLiving().world.rand.nextInt(3)) * (storm ? 2 : 1);
            e.getDrops().add(new EntityItem(e.getEntityLiving().world, e.getEntityLiving().posX, e.getEntityLiving().posY, e.getEntityLiving().posZ, new ItemStack(ModItems.WITHERED_BONE, count)));
        {G}
    {G}
{G}
""")

    write_file(f"{BASE_RES}/blockstates/curse_obelisk.json", f"""{L} "variants": {L} "normal": {L} "model": "withercraft:curse_obelisk" {G} {G} {G}""")
    write_file(f"{BASE_RES}/models/block/curse_obelisk.json", f"""{L} "parent": "block/cube_all", "textures": {L} "all": "withercraft:blocks/iron_obsidian" {G} {G}""")
    write_file(f"{BASE_RES}/models/item/curse_obelisk.json", f"""{L} "parent": "withercraft:block/curse_obelisk" {G}""")
    print("gen_06c_mobs_trader.py OK")

run()

