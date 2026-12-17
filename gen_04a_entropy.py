import os

BASE_JAVA = "src/main/java/com/withercraft"
L = "{"
G = "}"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def run():
    write_file(f"{BASE_JAVA}/entropy/EntropyManager.java", f"""package com.withercraft.entropy;
import com.withercraft.WitherCraft;
import com.withercraft.items.ItemWitherArmor;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.ScaledResolution;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.MobEffects;
import net.minecraft.item.ItemStack;
import net.minecraft.potion.PotionEffect;
import net.minecraft.util.DamageSource;
import net.minecraftforge.client.event.RenderGameOverlayEvent;
import net.minecraftforge.event.entity.living.LivingDeathEvent;
import net.minecraftforge.event.entity.living.LivingHurtEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;
import net.minecraftforge.fml.common.gameevent.TickEvent;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class EntropyManager {L}
    public static final String NBT_ENTROPY = "WitherCraftEntropy";
    public static final DamageSource ENTROPY_DECAY = new DamageSource("withercraft.entropy_decay").setDamageBypassesArmor().setDamageIsAbsolute();

    public static float getEntropy(EntityPlayer p) {L} return p.getEntityData().getFloat(NBT_ENTROPY); {G}
    public static void setEntropy(EntityPlayer p, float v) {L} p.getEntityData().setFloat(NBT_ENTROPY, Math.max(0.0F, Math.min(100.0F, v))); {G}
    public static void addEntropy(EntityPlayer p, float a) {L} setEntropy(p, getEntropy(p) + a); {G}

    public static boolean hasAnyWitherArmor(EntityPlayer p) {L}
        for (ItemStack s : p.getArmorInventoryList()) if (!s.isEmpty() && s.getItem() instanceof ItemWitherArmor) return true;
        return false;
    {G}

    @SubscribeEvent
    public static void onPlayerTick(TickEvent.PlayerTickEvent e) {L}
        if (e.phase != TickEvent.Phase.END || e.player.world.isRemote) return;
        EntityPlayer p = e.player;
        float ent = getEntropy(p);
        if (p.isPotionActive(MobEffects.WITHER) && hasAnyWitherArmor(p)) {L}
            if (p.ticksExisted % 20 == 0) addEntropy(p, 2.5F);
        {G} else if (ent > 0.0F && p.ticksExisted % 40 == 0) addEntropy(p, -1.0F);
        if (ent >= 90.0F && p.ticksExisted % 40 == 0) {L}
            p.attackEntityFrom(ENTROPY_DECAY, 2.0F);
            p.addPotionEffect(new PotionEffect(MobEffects.NAUSEA, 60, 0, true, false));
        {G}
    {G}

    @SubscribeEvent
    public static void onHurt(LivingHurtEvent e) {L}
        if (e.getEntityLiving() instanceof EntityPlayer) {L}
            EntityPlayer p = (EntityPlayer) e.getEntityLiving();
            if (hasAnyWitherArmor(p) && e.getSource() != ENTROPY_DECAY) addEntropy(p, Math.min(12.0F, e.getAmount() * 1.2F));
        {G} else if (e.getSource().getTrueSource() instanceof EntityPlayer) {L}
            float ent = getEntropy((EntityPlayer) e.getSource().getTrueSource());
            if (ent >= 60.0F && ent < 90.0F) e.setAmount(e.getAmount() * 1.15F);
        {G}
    {G}

    @SubscribeEvent
    public static void onKill(LivingDeathEvent e) {L}
        if (e.getSource().getTrueSource() instanceof EntityPlayer) {L}
            EntityPlayer p = (EntityPlayer) e.getSource().getTrueSource();
            if (hasAnyWitherArmor(p)) addEntropy(p, 4.0F);
        {G}
    {G}

    @SideOnly(Side.CLIENT)
    @SubscribeEvent
    public static void onRenderHud(RenderGameOverlayEvent.Text e) {L}
        Minecraft mc = Minecraft.getMinecraft();
        if (mc.player == null) return;
        float ent = getEntropy(mc.player);
        if (ent <= 0.1F && !hasAnyWitherArmor(mc.player)) return;
        int color = ent >= 90.0F ? 0xFF3333 : (ent >= 60.0F ? 0xB84DFF : 0xAAAAAA);
        String label = String.format("Энтропия: %.0f%%", ent);
        mc.fontRenderer.drawStringWithShadow(label, 8, 8, color);
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/items/ItemEntropyStabilizer.java", f"""package com.withercraft.items;
import com.withercraft.entropy.EntropyManager;
import net.minecraft.entity.EntityLivingBase;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.init.MobEffects;
import net.minecraft.init.SoundEvents;
import net.minecraft.item.ItemStack;
import net.minecraft.potion.PotionEffect;
import net.minecraft.util.*;
import net.minecraft.util.math.AxisAlignedBB;
import net.minecraft.world.World;
import net.minecraft.world.WorldServer;

public class ItemEntropyStabilizer extends ItemBase {L}
    public ItemEntropyStabilizer() {L} super("entropy_stabilizer"); setMaxStackSize(1); setMaxDamage(256); {G}
    @Override
    public ActionResult<ItemStack> onItemRightClick(World w, EntityPlayer p, EnumHand h) {L}
        ItemStack st = p.getHeldItem(h);
        float ent = EntropyManager.getEntropy(p);
        if (ent <= 5.0F) return new ActionResult<>(EnumActionResult.PASS, st);
        if (!w.isRemote) {L}
            EntropyManager.setEntropy(p, 0.0F);
            AxisAlignedBB box = p.getEntityBoundingBox().grow(3.0D + ent / 25.0D);
            for (EntityLivingBase t : w.getEntitiesWithinAABB(EntityLivingBase.class, box)) {L}
                if (t != p) {L}
                    t.attackEntityFrom(DamageSource.causePlayerDamage(p), 4.0F + ent * 0.12F);
                    t.addPotionEffect(new PotionEffect(MobEffects.WITHER, 80, 1));
                {G}
            {G}
            if (w instanceof WorldServer) ((WorldServer) w).spawnParticle(EnumParticleTypes.SMOKE_LARGE, p.posX, p.posY + 1.0D, p.posZ, 20, 1.2D, 0.4D, 1.2D, 0.05D);
            w.playSound(null, p.getPosition(), SoundEvents.ENTITY_GENERIC_EXPLODE, SoundCategory.PLAYERS, 0.7F, 1.4F);
            st.damageItem(1, p);
            p.getCooldownTracker().setCooldown(this, 160);
        {G}
        return new ActionResult<>(EnumActionResult.SUCCESS, st);
    {G}
{G}
""")
    print("gen_04a_entropy.py OK")

run()
