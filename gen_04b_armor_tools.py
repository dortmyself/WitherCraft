import os

BASE_JAVA = "src/main/java/com/withercraft"
L = "{"
G = "}"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def run():
    write_file(f"{BASE_JAVA}/items/ItemWitherArmor.java", f"""package com.withercraft.items;
import com.withercraft.WitherCraft;
import com.withercraft.init.ModItems;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.MobEffects;
import net.minecraft.inventory.EntityEquipmentSlot;
import net.minecraft.item.ItemArmor;
import net.minecraft.item.ItemStack;
import net.minecraft.potion.PotionEffect;
import net.minecraft.world.World;

public class ItemWitherArmor extends ItemArmor {L}
    private final int tier;
    public ItemWitherArmor(String name, ArmorMaterial mat, int idx, EntityEquipmentSlot slot, int tier) {L}
        super(mat, idx, slot);
        this.tier = tier;
        setUnlocalizedName(WitherCraft.MODID + "." + name);
        setRegistryName(name);
        setCreativeTab(WitherCraft.TAB);
        ModItems.ITEMS.add(this);
    {G}
    public int getTier() {L} return tier; {G}
    public static int getFullSetTier(EntityPlayer p) {L}
        int min = 99, cnt = 0;
        for (ItemStack s : p.getArmorInventoryList()) if (!s.isEmpty() && s.getItem() instanceof ItemWitherArmor) {L} cnt++; min = Math.min(min, ((ItemWitherArmor) s.getItem()).getTier()); {G}
        return cnt == 4 ? min : 0;
    {G}
    @Override
    public void onArmorTick(World w, EntityPlayer p, ItemStack st) {L}
        if (w.isRemote || armorType != EntityEquipmentSlot.CHEST) return;
        int ft = getFullSetTier(p);
        if (ft == 1) {L}
            PotionEffect ef = p.getActivePotionEffect(MobEffects.WITHER);
            if (ef != null && ef.getDuration() > 40 && p.ticksExisted % 20 == 0) {L}
                p.removePotionEffect(MobEffects.WITHER);
                p.addPotionEffect(new PotionEffect(MobEffects.WITHER, ef.getDuration() / 2, ef.getAmplifier()));
            {G}
        {G} else if (ft >= 2) {L}
            if (p.isPotionActive(MobEffects.WITHER)) p.removePotionEffect(MobEffects.WITHER);
            if (p.isBurning()) p.extinguish();
            p.addPotionEffect(new PotionEffect(MobEffects.FIRE_RESISTANCE, 40, 0, true, false));
            if (p.getFoodStats().needFood() && p.ticksExisted % 40 == 0) p.getFoodStats().addStats(2, 0.5F);
        {G}
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/items/ItemWitherPaxel.java", f"""package com.withercraft.items;
import com.google.common.collect.Sets;
import com.withercraft.WitherCraft;
import com.withercraft.init.ModItems;
import net.minecraft.block.Block;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.EntityLivingBase;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.Blocks;
import net.minecraft.init.MobEffects;
import net.minecraft.init.SoundEvents;
import net.minecraft.item.ItemStack;
import net.minecraft.item.ItemTool;
import net.minecraft.nbt.NBTTagCompound;
import net.minecraft.potion.PotionEffect;
import net.minecraft.util.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.RayTraceResult;
import net.minecraft.util.text.TextComponentString;
import net.minecraft.world.World;

public class ItemWitherPaxel extends ItemTool {L}
    public ItemWitherPaxel(ToolMaterial mat) {L}
        super(11.0F, -2.2F, mat, Sets.newHashSet(Blocks.STONE, Blocks.DIRT, Blocks.PLANKS));
        setUnlocalizedName(WitherCraft.MODID + ".wither_paxel");
        setRegistryName("wither_paxel");
        setCreativeTab(WitherCraft.TAB);
        setHarvestLevel("pickaxe", 4); setHarvestLevel("axe", 4); setHarvestLevel("shovel", 4);
        ModItems.ITEMS.add(this);
    {G}
    @Override public boolean canHarvestBlock(IBlockState s) {L} return true; {G}
    @Override public float getDestroySpeed(ItemStack st, IBlockState s) {L}
        Material m = s.getMaterial();
        return (m == Material.ROCK || m == Material.IRON || m == Material.WOOD || m == Material.GROUND || m == Material.GRASS || m == Material.SAND) ? this.efficiency : super.getDestroySpeed(st, s);
    {G}
    @Override public boolean hitEntity(ItemStack st, EntityLivingBase t, EntityLivingBase a) {L} t.addPotionEffect(new PotionEffect(MobEffects.WITHER, 120, 2)); return super.hitEntity(st, t, a); {G}
    @Override public ActionResult<ItemStack> onItemRightClick(World w, EntityPlayer p, EnumHand h) {L}
        ItemStack st = p.getHeldItem(h);
        if (p.isSneaking() && !w.isRemote) {L}
            NBTTagCompound t = st.getTagCompound() == null ? new NBTTagCompound() : st.getTagCompound();
            boolean m = !t.getBoolean("Mode3x3");
            t.setBoolean("Mode3x3", m); st.setTagCompound(t);
            p.sendStatusMessage(new TextComponentString(m ? "Режим 3x3: ВКЛ" : "Режим 3x3: ВЫКЛ"), true);
        {G}
        return new ActionResult<>(EnumActionResult.SUCCESS, st);
    {G}
    @Override public EnumActionResult onItemUse(EntityPlayer p, World w, BlockPos pos, EnumHand h, EnumFacing f, float x, float y, float z) {L}
        Block b = w.getBlockState(pos).getBlock();
        if (f != EnumFacing.DOWN && w.isAirBlock(pos.up()) && (b == Blocks.GRASS || b == Blocks.DIRT)) {L}
            if (!w.isRemote) {L} w.setBlockState(pos, Blocks.FARMLAND.getDefaultState(), 11); w.playSound(null, pos, SoundEvents.ITEM_HOE_TILL, SoundCategory.BLOCKS, 1.0F, 1.0F); p.getHeldItem(h).damageItem(1, p); {G}
            return EnumActionResult.SUCCESS;
        {G}
        return EnumActionResult.PASS;
    {G}
    @Override public boolean onBlockDestroyed(ItemStack st, World w, IBlockState s, BlockPos pos, EntityLivingBase el) {L}
        if (!w.isRemote && el instanceof EntityPlayer && st.hasTagCompound() && st.getTagCompound().getBoolean("Mode3x3")) {L}
            EntityPlayer p = (EntityPlayer) el;
            RayTraceResult r = this.rayTrace(w, p, false);
            EnumFacing side = r != null ? r.sideHit : EnumFacing.NORTH;
            for (int dx = -1; dx <= 1; dx++) for (int dy = -1; dy <= 1; dy++) {L}
                if (dx == 0 && dy == 0) continue;
                BlockPos tp = side.getAxis() == EnumFacing.Axis.Y ? pos.add(dx, 0, dy) : (side.getAxis() == EnumFacing.Axis.X ? pos.add(0, dy, dx) : pos.add(dx, dy, 0));
                IBlockState ts = w.getBlockState(tp);
                if (ts.getBlockHardness(w, tp) >= 0 && !w.isAirBlock(tp)) {L} ts.getBlock().harvestBlock(w, p, tp, ts, w.getTileEntity(tp), st); w.setBlockToAir(tp); {G}
            {G}
        {G}
        return super.onBlockDestroyed(st, w, s, pos, el);
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/items/ItemVoidScythe.java", f"""package com.withercraft.items;
import com.withercraft.WitherCraft;
import com.withercraft.init.ModItems;
import net.minecraft.entity.EntityLivingBase;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.MobEffects;
import net.minecraft.init.SoundEvents;
import net.minecraft.item.ItemStack;
import net.minecraft.item.ItemSword;
import net.minecraft.potion.PotionEffect;
import net.minecraft.util.DamageSource;
import net.minecraft.util.SoundCategory;
import net.minecraft.util.math.AxisAlignedBB;

public class ItemVoidScythe extends ItemSword {L}
    public ItemVoidScythe(ToolMaterial mat) {L}
        super(mat);
        setUnlocalizedName(WitherCraft.MODID + ".void_scythe");
        setRegistryName("void_scythe");
        setCreativeTab(WitherCraft.TAB);
        ModItems.ITEMS.add(this);
    {G}
    @Override public boolean hitEntity(ItemStack st, EntityLivingBase t, EntityLivingBase a) {L}
        t.addPotionEffect(new PotionEffect(MobEffects.WITHER, 100, 2));
        if (a instanceof EntityPlayer && !a.world.isRemote) {L}
            EntityPlayer p = (EntityPlayer) a;
            for (EntityLivingBase n : a.world.getEntitiesWithinAABB(EntityLivingBase.class, t.getEntityBoundingBox().grow(2.5D, 1.0D, 2.5D))) {L}
                if (n != p && n != t) {L} n.attackEntityFrom(DamageSource.causePlayerDamage(p), 7.5F); n.addPotionEffect(new PotionEffect(MobEffects.WITHER, 80, 1)); {G}
            {G}
            a.world.playSound(null, p.getPosition(), SoundEvents.ENTITY_PLAYER_ATTACK_SWEEP, SoundCategory.PLAYERS, 1.0F, 0.8F);
        {G}
        return super.hitEntity(st, t, a);
    {G}
{G}
""")
    print("gen_04b_armor_tools.py OK")

run()

