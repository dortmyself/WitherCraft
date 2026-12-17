import os

BASE_JAVA = "src/main/java/com/withercraft"
SQ = chr(91) + chr(93)

def patch(path, old, new):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()
        txt = txt.replace(old, new)
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)

def run():
    p_eq = f"{BASE_JAVA}/init/ModEquipment.java"
    patch(p_eq, "new int{", f"new int{SQ}{{")

    p_alt = f"{BASE_JAVA}/blocks/BlockTransmutationAltar.java"
    patch(p_alt, "import net.minecraft.util.*;", "import net.minecraft.util.*;\nimport net.minecraft.util.ResourceLocation;")
    print("gen_11_fix.py OK")

run()
