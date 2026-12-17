import os

BASE_JAVA = "src/main/java/com/withercraft"
OB = chr(91)
CB = chr(93)
SQ = OB + CB

def patch(path, old, new):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()
        txt = txt.replace(old, new)
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)

def run():
    p_eq = f"{BASE_JAVA}/init/ModEquipment.java"
    for arr in ("3, 6, 7, 3", "4, 7, 9, 4", "6, 9, 11, 6"):
        patch(p_eq, f"new int{OB}{arr}{CB}", f"new int{SQ}{{{arr}}}")

    p_ench = f"{BASE_JAVA}/enchantments/ModEnchantments.java"
    patch(p_ench, f"new EntityEquipmentSlot{OB} EntityEquipmentSlot.MAINHAND {CB}", f"new EntityEquipmentSlot{SQ}{{ EntityEquipmentSlot.MAINHAND }}")
    patch(p_ench, f"new EntityEquipmentSlot{OB} EntityEquipmentSlot.CHEST {CB}", f"new EntityEquipmentSlot{SQ}{{ EntityEquipmentSlot.CHEST }}")

    p_alt = f"{BASE_JAVA}/blocks/BlockTransmutationAltar.java"
    patch(p_alt, "import net.minecraft.util.*;", "import net.minecraft.util.*;\nimport net.minecraft.util.ResourceLocation;")

    p_tr = f"{BASE_JAVA}/entity/WitherExileTrader.java"
    patch(p_tr, "ModItems.WITHER_BLOCK", "ModBlocks.WITHER_BLOCK")

    p_rng = f"{BASE_JAVA}/items/ItemWitherRanged.java"
    patch(p_rng, "private ItemStack findAmmo", "protected ItemStack findAmmo")
    print("gen_11_fix.py OK")

run()
