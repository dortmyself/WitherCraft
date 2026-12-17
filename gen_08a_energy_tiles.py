import os

BASE_JAVA = "src/main/java/com/withercraft"
L = "{"
G = "}"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def run():
    write_file(f"{BASE_JAVA}/tile/TileVoidGenerator.java", f"""package com.withercraft.tile;
import com.withercraft.config.WitherConfig;
import com.withercraft.entropy.EntropyManager;
import com.withercraft.init.ModBlocks;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.tileentity.TileEntity;
import net.minecraft.util.EnumFacing;
import net.minecraft.util.ITickable;
import net.minecraft.util.math.AxisAlignedBB;
import net.minecraft.util.math.BlockPos;
import net.minecraftforge.common.capabilities.Capability;
import net.minecraftforge.energy.CapabilityEnergy;
import net.minecraftforge.energy.EnergyStorage;
import net.minecraftforge.energy.IEnergyStorage;
import javax.annotation.Nullable;

public class TileVoidGenerator extends TileEntity implements ITickable {L}
    private final int tier;
    private final EnergyStorage storage;

    public TileVoidGenerator() {L} this(1); {G}
    public TileVoidGenerator(int tier) {L}
        this.tier = tier;
        int cap = tier == 1 ? 50000 : (tier == 2 ? 250000 : (tier == 3 ? 500000 : 5000000));
        this.storage = new EnergyStorage(cap, 0, cap / 10);
    {G}

    private boolean isReactorValid() {L}
        for (int dx = -1; dx <= 1; dx++) for (int dz = -1; dz <= 1; dz++) {L}
            if (world.getBlockState(pos.add(dx, -1, dz)).getBlock() != ModBlocks.IRON_OBSIDIAN) return false;
            if (world.getBlockState(pos.add(dx, 2, dz)).getBlock() != ModBlocks.WITHER_BLOCK) return false;
        {G}
        return true;
    {G}

    @Override
    public void update() {L}
        if (world == null || world.isRemote) return;
        int gen = 0;
        if (tier == 1) gen = WitherConfig.coalAshGenFePerTick;
        else if (tier == 2) gen = WitherConfig.essenceGenFePerTick;
        else if (tier == 3) {L}
            for (EntityPlayer p : world.getEntitiesWithinAABB(EntityPlayer.class, new AxisAlignedBB(pos.up()).grow(0.5D))) {L}
                float ent = EntropyManager.getEntropy(p);
                if (ent >= 1.0F) {L}
                    EntropyManager.addEntropy(p, -1.0F);
                    gen += 400;
                {G}
            {G}
        {G} else if (tier == 4 && isReactorValid()) {L}
            gen = WitherConfig.supernovaReactorFePerTick;
        {G}

        if (gen > 0 && storage.getEnergyStored() < storage.getMaxEnergyStored()) {L}
            int next = Math.min(storage.getMaxEnergyStored(), storage.getEnergyStored() + gen);
            try {L}
                java.lang.reflect.Field f = EnergyStorage.class.getDeclaredField("energy");
                f.setAccessible(true);
                f.setInt(storage, next);
            {G} catch (Exception ignored) {L}{G}
        {G}

        for (EnumFacing face : EnumFacing.VALUES) {L}
            TileEntity te = world.getTileEntity(pos.offset(face));
            if (te != null && te.hasCapability(CapabilityEnergy.ENERGY, face.getOpposite())) {L}
                IEnergyStorage target = te.getCapability(CapabilityEnergy.ENERGY, face.getOpposite());
                if (target != null && target.canReceive() && storage.getEnergyStored() > 0) {L}
                    int sent = target.receiveEnergy(Math.min(storage.getEnergyStored(), storage.getMaxEnergyStored() / 10), false);
                    storage.extractEnergy(sent, false);
                {G}
            {G}
        {G}
    {G}

    @Override public boolean hasCapability(Capability<?> cap, @Nullable EnumFacing facing) {L}
        return cap == CapabilityEnergy.ENERGY || super.hasCapability(cap, facing);
    {G}
    @Nullable @Override public <T> T getCapability(Capability<T> cap, @Nullable EnumFacing facing) {L}
        return cap == CapabilityEnergy.ENERGY ? CapabilityEnergy.ENERGY.cast(storage) : super.getCapability(cap, facing);
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/blocks/BlockVoidMachine.java", f"""package com.withercraft.blocks;
import com.withercraft.tile.TileVoidGenerator;
import net.minecraft.block.ITileEntityProvider;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.player.EntityPlayer;
import net.minecraft.tileentity.TileEntity;
import net.minecraft.util.*;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.text.TextComponentString;
import net.minecraft.world.World;
import net.minecraftforge.energy.CapabilityEnergy;
import net.minecraftforge.energy.IEnergyStorage;
import javax.annotation.Nullable;

public class BlockVoidMachine extends BlockBase implements ITileEntityProvider {L}
    private final int tier;
    public BlockVoidMachine(String name, int tier) {L}
        super(name, Material.IRON, 6.0F, 60.0F, "pickaxe", 2);
        this.tier = tier;
    {G}
    @Nullable @Override public TileEntity createNewTileEntity(World w, int meta) {L} return new TileVoidGenerator(tier); {G}
    @Override public boolean onBlockActivated(World w, BlockPos pos, IBlockState s, EntityPlayer p, EnumHand h, EnumFacing f, float x, float y, float z) {L}
        if (!w.isRemote) {L}
            TileEntity te = w.getTileEntity(pos);
            if (te != null && te.hasCapability(CapabilityEnergy.ENERGY, f)) {L}
                IEnergyStorage es = te.getCapability(CapabilityEnergy.ENERGY, f);
                if (es != null) p.sendStatusMessage(new TextComponentString("Энергия Пустоты: " + es.getEnergyStored() + " / " + es.getMaxEnergyStored() + " FE"), true);
            {G}
        {G}
        return true;
    {G}
{G}
""")
    print("gen_08a_energy_tiles.py OK")

run()

