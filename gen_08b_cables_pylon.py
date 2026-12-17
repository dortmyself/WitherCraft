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
    write_file(f"{BASE_JAVA}/tile/TileVoidCable.java", f"""package com.withercraft.tile;
import net.minecraft.tileentity.TileEntity;
import net.minecraft.util.EnumFacing;
import net.minecraft.util.ITickable;
import net.minecraftforge.common.capabilities.Capability;
import net.minecraftforge.energy.*;
import javax.annotation.Nullable;

public class TileVoidCable extends TileEntity implements ITickable {L}
    private final int rate;
    private final EnergyStorage storage;
    public TileVoidCable() {L} this(800); {G}
    public TileVoidCable(int rate) {L} this.rate = rate; this.storage = new EnergyStorage(rate * 4, rate, rate); {G}
    @Override public void update() {L}
        if (world == null || world.isRemote || storage.getEnergyStored() <= 0) return;
        for (EnumFacing f : EnumFacing.VALUES) {L}
            TileEntity te = world.getTileEntity(pos.offset(f));
            if (te != null && !(te instanceof TileVoidGenerator) && te.hasCapability(CapabilityEnergy.ENERGY, f.getOpposite())) {L}
                IEnergyStorage dst = te.getCapability(CapabilityEnergy.ENERGY, f.getOpposite());
                if (dst != null && dst.canReceive()) {L}
                    int sent = dst.receiveEnergy(Math.min(storage.getEnergyStored(), rate), false);
                    storage.extractEnergy(sent, false);
                {G}
            {G}
        {G}
    {G}
    @Override public boolean hasCapability(Capability<?> c, @Nullable EnumFacing f) {L} return c == CapabilityEnergy.ENERGY || super.hasCapability(c, f); {G}
    @Nullable @Override public <T> T getCapability(Capability<T> c, @Nullable EnumFacing f) {L} return c == CapabilityEnergy.ENERGY ? CapabilityEnergy.ENERGY.cast(storage) : super.getCapability(c, f); {G}
{G}
""")

    write_file(f"{BASE_JAVA}/blocks/BlockVoidCable.java", f"""package com.withercraft.blocks;
import com.withercraft.tile.TileVoidCable;
import net.minecraft.block.ITileEntityProvider;
import net.minecraft.block.material.Material;
import net.minecraft.block.state.IBlockState;
import net.minecraft.tileentity.TileEntity;
import net.minecraft.util.math.AxisAlignedBB;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.IBlockAccess;
import net.minecraft.world.World;
import javax.annotation.Nullable;

public class BlockVoidCable extends BlockBase implements ITileEntityProvider {L}
    private static final AxisAlignedBB BOX = new AxisAlignedBB(0.3125D, 0.3125D, 0.3125D, 0.6875D, 0.6875D, 0.6875D);
    private final int rate;
    public BlockVoidCable(String name, int rate) {L} super(name, Material.IRON, 2.0F, 15.0F, "pickaxe", 1); this.rate = rate; {G}
    @Override public AxisAlignedBB getBoundingBox(IBlockState s, IBlockAccess w, BlockPos p) {L} return BOX; {G}
    @Override public boolean isOpaqueCube(IBlockState s) {L} return false; {G}
    @Override public boolean isFullCube(IBlockState s) {L} return false; {G}
    @Nullable @Override public TileEntity createNewTileEntity(World w, int m) {L} return new TileVoidCable(rate); {G}
{G}
""")

    write_file(f"{BASE_JAVA}/init/ModEnergy.java", f"""package com.withercraft.init;
import com.withercraft.WitherCraft;
import com.withercraft.blocks.*;
import com.withercraft.tile.*;
import net.minecraft.block.Block;
import net.minecraft.block.material.Material;
import net.minecraft.util.ResourceLocation;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import net.minecraftforge.event.world.ExplosionEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;
import net.minecraftforge.fml.common.registry.GameRegistry;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class ModEnergy {L}
    public static Block COAL_ASH_GEN, ESSENCE_GEN, ENTROPY_CONDENSER, SUPERNOVA_REACTOR;
    public static Block CABLE_BASIC, CABLE_WITHER, CABLE_VOID, VOID_STABILIZER;
    public static void init() {L}
        COAL_ASH_GEN = new BlockVoidMachine("coal_ash_generator", 1);
        ESSENCE_GEN = new BlockVoidMachine("essence_generator", 2);
        ENTROPY_CONDENSER = new BlockVoidMachine("entropy_condenser", 3);
        SUPERNOVA_REACTOR = new BlockVoidMachine("supernova_reactor", 4);
        CABLE_BASIC = new BlockVoidCable("basic_void_cable", 800);
        CABLE_WITHER = new BlockVoidCable("wither_cable", 8000);
        CABLE_VOID = new BlockVoidCable("void_superconductor", 64000);
        VOID_STABILIZER = new BlockBase("void_stabilizer", Material.IRON, 8.0F, 6000000.0F, "pickaxe", 3);
        GameRegistry.registerTileEntity(TileVoidGenerator.class, new ResourceLocation(WitherCraft.MODID, "void_gen"));
        GameRegistry.registerTileEntity(TileVoidCable.class, new ResourceLocation(WitherCraft.MODID, "void_cable"));
    {G}
    @SubscribeEvent public static void onExplosion(ExplosionEvent.Detonate e) {L}
        World w = e.getWorld();
        if (w.isRemote) return;
        BlockPos c = new BlockPos(e.getExplosion().getPosition());
        for (BlockPos p : BlockPos.getAllInBox(c.add(-32, -32, -32), c.add(32, 32, 32))) {L}
            if (w.getBlockState(p).getBlock() == VOID_STABILIZER) {L} e.getAffectedBlocks().clear(); return; {G}
        {G}
    {G}
{G}
""")

    for b in ("coal_ash_generator", "essence_generator", "entropy_condenser", "supernova_reactor", "basic_void_cable", "wither_cable", "void_superconductor", "void_stabilizer"):
        write_file(f"{BASE_RES}/blockstates/{b}.json", f"""{L} "variants": {L} "normal": {L} "model": "withercraft:{b}" {G} {G} {G}""")
        write_file(f"{BASE_RES}/models/block/{b}.json", f"""{L} "parent": "block/cube_all", "textures": {L} "all": "withercraft:blocks/wither_block" {G} {G}""")
        write_file(f"{BASE_RES}/models/item/{b}.json", f"""{L} "parent": "withercraft:block/{b}" {G}""")

    write_file(f"{BASE_RES}/recipes/coal_ash_generator.json", f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1}"III","IFI","IRI"{B2}, "key": {L}"I":{L}"item":"minecraft:iron_ingot"{G},"F":{L}"item":"minecraft:furnace"{G},"R":{L}"item":"withercraft:wither_essence_block"{G}{G}, "result": {L}"item":"withercraft:coal_ash_generator","count":1{G} {G}""")
    write_file(f"{BASE_RES}/recipes/essence_generator.json", f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1}"WPW","PGP","WPW"{B2}, "key": {L}"W":{L}"item":"withercraft:wither_ingot"{G},"P":{L}"item":"withercraft:reinforced_wither_plate"{G},"G":{L}"item":"withercraft:coal_ash_generator"{G}{G}, "result": {L}"item":"withercraft:essence_generator","count":1{G} {G}""")
    write_file(f"{BASE_RES}/recipes/entropy_condenser.json", f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1}"OEO","WGW","OEO"{B2}, "key": {L}"O":{L}"item":"withercraft:iron_obsidian"{G},"E":{L}"item":"withercraft:entropy_stabilizer"{G},"W":{L}"item":"withercraft:wither_block"{G},"G":{L}"item":"withercraft:essence_generator"{G}{G}, "result": {L}"item":"withercraft:entropy_condenser","count":1{G} {G}""")
    write_file(f"{BASE_RES}/recipes/supernova_reactor.json", f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1}"VSV","SNS","VSV"{B2}, "key": {L}"V":{L}"item":"withercraft:void_plate"{G},"S":{L}"item":"withercraft:boss2_star"{G},"N":{L}"item":"minecraft:nether_star"{G}{G}, "result": {L}"item":"withercraft:supernova_reactor","count":1{G} {G}""")
    write_file(f"{BASE_RES}/recipes/void_stabilizer.json", f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1}"OEO","ENE","OEO"{B2}, "key": {L}"O":{L}"item":"withercraft:iron_obsidian"{G},"E":{L}"item":"withercraft:wither_essence_block"{G},"N":{L}"item":"minecraft:ender_pearl"{G}{G}, "result": {L}"item":"withercraft:void_stabilizer","count":1{G} {G}""")
    print("gen_08b_cables_pylon.py OK")

run()
