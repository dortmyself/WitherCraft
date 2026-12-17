import os

BASE_JAVA = "src/main/java/com/withercraft"
B1 = "["
B2 = "]"
L = "{"
G = "}"

def patch(path, old, new):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()
        txt = txt.replace(old, new)
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)

def run():
    p_eq = f"{BASE_JAVA}/init/ModEquipment.java"
    patch(p_eq, f"new int{B1}3, 6, 7, 3{B2}", f"new int{L}3, 6, 7, 3{G}")
    patch(p_eq, f"new int{B1}4, 7, 9, 4{B2}", f"new int{L}4, 7, 9, 4{G}")
    patch(p_eq, f"new int{B1}6, 9, 11, 6{B2}", f"new int{L}6, 9, 11, 6{G}")

    p_alt = f"{BASE_JAVA}/blocks/BlockTransmutationAltar.java"
    patch(p_alt, "import net.minecraft.util.*;", "import net.minecraft.util.*;\nimport net.minecraft.util.ResourceLocation;")
    print("gen_11_fix.py OK")

run()
