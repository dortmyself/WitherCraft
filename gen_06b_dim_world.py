import os

BASE_JAVA = "src/main/java/com/withercraft"
L = "{"
G = "}"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def run():
    write_file(f"{BASE_JAVA}/world/dim/BiomeWitheredWastes.java", f"""package com.withercraft.world.dim;
import com.withercraft.init.ModBlocks;
import net.minecraft.world.biome.Biome;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;

public class BiomeWitheredWastes extends Biome {L}
    public BiomeWitheredWastes() {L}
        super(new BiomeProperties("The Withered Wastes").setBaseHeight(0.2F).setHeightVariation(0.25F).setTemperature(0.8F).setRainfall(0.0F).setRainDisabled());
        this.topBlock = ModBlocks.WITHERED_DIRT.getDefaultState();
        this.fillerBlock = ModBlocks.ASH_STONE.getDefaultState();
        this.spawnableCreatureList.clear();
        this.spawnableWaterCreatureList.clear();
        this.spawnableCaveCreatureList.clear();
    {G}
    @SideOnly(Side.CLIENT) @Override public int getSkyColorByTemp(float t) {L} return 0x160E1E; {G}
{G}
""")

    write_file(f"{BASE_JAVA}/world/dim/ChunkGeneratorWithered.java", f"""package com.withercraft.world.dim;
import com.withercraft.init.ModBlocks;
import net.minecraft.block.state.IBlockState;
import net.minecraft.entity.EnumCreatureType;
import net.minecraft.init.Blocks;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import net.minecraft.world.biome.Biome;
import net.minecraft.world.chunk.Chunk;
import net.minecraft.world.chunk.ChunkPrimer;
import net.minecraft.world.gen.IChunkGenerator;
import net.minecraft.world.gen.NoiseGeneratorOctaves;
import javax.annotation.Nullable;
import java.util.List;
import java.util.Random;

public class ChunkGeneratorWithered implements IChunkGenerator {L}
    private final World world;
    private final Random rand;
    private final NoiseGeneratorOctaves noiseGen;

    public ChunkGeneratorWithered(World w, long seed) {L}
        this.world = w;
        this.rand = new Random(seed);
        this.noiseGen = new NoiseGeneratorOctaves(this.rand, 4);
    {G}

    @Override
    public Chunk generateChunk(int cx, int cz) {L}
        this.rand.setSeed((long) cx * 341873128712L + (long) cz * 132897987541L);
        ChunkPrimer primer = new ChunkPrimer();
        IBlockState stone = ModBlocks.ASH_STONE.getDefaultState();
        IBlockState dirt = ModBlocks.WITHERED_DIRT.getDefaultState();
        IBlockState bed = Blocks.BEDROCK.getDefaultState();
        double[] noise = this.noiseGen.generateNoiseOctaves(null, cx * 16, 0, cz * 16, 16, 1, 16, 0.04D, 1.0D, 0.04D);

        for (int x = 0; x < 16; x++) {L}
            for (int z = 0; z < 16; z++) {L}
                int h = 58 + (int) (noise[x * 16 + z] * 6.0D);
                h = Math.max(30, Math.min(110, h));
                primer.setBlockState(x, 0, z, bed);
                for (int y = 1; y < h - 3; y++) primer.setBlockState(x, y, z, stone);
                for (int y = h - 3; y < h; y++) primer.setBlockState(x, y, z, dirt);
            {G}
        {G}
        Chunk chunk = new Chunk(this.world, primer, cx, cz);
        byte[] biomes = chunk.getBiomeArray();
        byte id = (byte) Biome.getIdForBiome(ModDimension.WITHERED_BIOME);
        for (int i = 0; i < biomes.length; i++) biomes[i] = id;
        chunk.generateSkylightMap();
        return chunk;
    {G}

    @Override
    public void populate(int cx, int cz) {L}
        int bx = cx * 16, bz = cz * 16;
        for (int i = 0; i < 10; i++) {L}
            int x = bx + rand.nextInt(16), z = bz + rand.nextInt(16), y = 15 + rand.nextInt(60);
            if (world.getBlockState(new BlockPos(x, y, z)).getBlock() == ModBlocks.ASH_STONE)
                world.setBlockState(new BlockPos(x, y, z), ModBlocks.WITHER_ORE.getDefaultState(), 2);
        {G}
        if (rand.nextInt(3) == 0) {L}
            BlockPos p = world.getTopSolidOrLiquidBlock(new BlockPos(bx + 8, 80, bz + 8));
            if (world.getBlockState(p.down()).getBlock() == ModBlocks.WITHERED_DIRT) {L}
                for (int h = 0; h < 4 + rand.nextInt(3); h++) world.setBlockState(p.up(h), ModBlocks.CHARRED_LOG.getDefaultState(), 2);
            {G}
        {G}
        if (rand.nextInt(4) == 0) {L}
            BlockPos p = world.getTopSolidOrLiquidBlock(new BlockPos(bx + rand.nextInt(16), 80, bz + rand.nextInt(16)));
            if (world.getBlockState(p.down()).getBlock() == ModBlocks.WITHERED_DIRT) world.setBlockState(p, ModBlocks.ASH_WART.getDefaultState(), 2);
        {G}
    {G}

    @Override public boolean generateStructures(Chunk c, int x, int z) {L} return false; {G}
    @Override public List<Biome.SpawnListEntry> getPossibleCreatures(EnumCreatureType t, BlockPos p) {L} return ModDimension.WITHERED_BIOME.getSpawnableList(t); {G}
    @Nullable @Override public BlockPos getNearestStructurePos(World w, String s, BlockPos p, boolean f) {L} return null; {G}
    @Override public void recreateStructures(Chunk c, int x, int z) {L}{G}
    @Override public boolean isInsideStructure(World w, String s, BlockPos p) {L} return false; {G}
{G}
""")

    write_file(f"{BASE_JAVA}/world/dim/WorldProviderWithered.java", f"""package com.withercraft.world.dim;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.DimensionType;
import net.minecraft.world.WorldProvider;
import net.minecraft.world.biome.BiomeProviderSingle;
import net.minecraft.world.gen.IChunkGenerator;
import net.minecraftforge.fml.relauncher.Side;
import net.minecraftforge.fml.relauncher.SideOnly;

public class WorldProviderWithered extends WorldProvider {L}
    @Override protected void init() {L} this.biomeProvider = new BiomeProviderSingle(ModDimension.WITHERED_BIOME); this.hasSkyLight = true; {G}
    @Override public DimensionType getDimensionType() {L} return ModDimension.WITHERED_DIM_TYPE; {G}
    @Override public IChunkGenerator createChunkGenerator() {L} return new ChunkGeneratorWithered(this.world, this.world.getSeed()); {G}
    @Override public boolean canRespawnHere() {L} return false; {G}
    @Override public float calculateCelestialAngle(long t, float pt) {L} return 0.5F; {G}
    @SideOnly(Side.CLIENT) @Override public Vec3d getFogColor(float a, float b) {L}
        boolean storm = (this.world.getWorldTime() / 6000L) % 3L == 0L;
        return storm ? new Vec3d(0.06D, 0.03D, 0.08D) : new Vec3d(0.14D, 0.10D, 0.18D);
    {G}
{G}
""")

    write_file(f"{BASE_JAVA}/world/dim/ModDimension.java", f"""package com.withercraft.world.dim;
import com.withercraft.WitherCraft;
import com.withercraft.blocks.BlockBase;
import com.withercraft.blocks.BlockWitherPortal;
import com.withercraft.config.WitherConfig;
import com.withercraft.init.ModBlocks;
import com.withercraft.items.ItemWitherFlint;
import net.minecraft.block.material.Material;
import net.minecraft.world.DimensionType;
import net.minecraft.world.biome.Biome;
import net.minecraftforge.common.DimensionManager;
import net.minecraftforge.event.RegistryEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.common.eventhandler.SubscribeEvent;

@Mod.EventBusSubscriber(modid = WitherCraft.MODID)
public class ModDimension {L}
    public static DimensionType WITHERED_DIM_TYPE;
    public static Biome WITHERED_BIOME;

    public static void init() {L}
        ModBlocks.ASH_STONE = new BlockBase("ash_stone", Material.ROCK, 2.5F, 12.0F, "pickaxe", 1);
        ModBlocks.WITHERED_DIRT = new BlockBase("withered_dirt", Material.GROUND, 1.0F, 5.0F, "shovel", 0);
        ModBlocks.CHARRED_LOG = new BlockBase("charred_log", Material.WOOD, 2.5F, 10.0F, "axe", 0);
        ModBlocks.ASH_WART = new BlockBase("ash_wart", Material.PLANTS, 0.2F, 1.0F, "axe", 0);
        ModBlocks.WITHER_PORTAL = new BlockWitherPortal();
        new ItemWitherFlint();

        WITHERED_BIOME = new BiomeWitheredWastes().setRegistryName(WitherCraft.MODID, "withered_wastes");
        WITHERED_DIM_TYPE = DimensionType.register("withered_wastes", "_withered", WitherConfig.witheredDimensionId, WorldProviderWithered.class, false);
        DimensionManager.registerDimension(WitherConfig.witheredDimensionId, WITHERED_DIM_TYPE);
    {G}

    @SubscribeEvent
    public static void onBiomeReg(RegistryEvent.Register<Biome> e) {L}
        e.getRegistry().register(WITHERED_BIOME);
    {G}
{G}
""")
    print("gen_06b_dim_world.py OK")

run()

