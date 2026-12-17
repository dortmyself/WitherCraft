import os
import zlib
import struct

BASE_RES = "src/main/resources/assets/withercraft"
L = "{"
G = "}"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def make_png16(path, pixels):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = bytearray()
    for y in range(16):
        raw.append(0)
        for x in range(16):
            r, g, b, a = pixels[y * 16 + x]
            raw.extend([r, g, b, a])
    def chunk(tag, data):
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack("!IIBBBBB", 16, 16, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

def gen_ore(base, speck, seed):
    px = []
    for y in range(16):
        for x in range(16):
            d = (((x * 37 + y * 91 + seed * 17) ^ (x * 13 - y * 29)) & 15 - 7) * 2
            c = [max(0, min(255, base[i] + d)) for i in range(3)]
            if (x in (3, 4, 10, 11) and y in (3, 4, 9, 10)) or ((x, y) in ((7, 6), (12, 13), (2, 12))):
                c = list(speck)
            px.append((c[0], c[1], c[2], 255))
    return px

def gen_block(main, edge, core=None):
    px = []
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15): px.append((*edge, 255))
            elif core and 5 <= x <= 10 and 5 <= y <= 10: px.append((*core, 255))
            else:
                d = (((x * 19 + y * 43) & 7) - 3) * 2
                px.append((max(0, min(255, main[0] + d)), max(0, min(255, main[1] + d)), max(0, min(255, main[2] + d)), 255))
    return px

def gen_ingot(c1, c2, c3):
    px = []
    for y in range(16):
        for x in range(16):
            if 5 <= y <= 10 and 2 <= x <= 13:
                if y in (5, 10) or x in (2, 13): px.append((*c3, 255))
                elif y == 6 or x == 3: px.append((*c1, 255))
                else: px.append((*c2, 255))
            else: px.append((0, 0, 0, 0))
    return px

def gen_gem(c1, c2, c3):
    px = []
    for y in range(16):
        for x in range(16):
            d = abs(x - 7.5) + abs(y - 7.5)
            if d <= 5.5:
                if d >= 4.5: px.append((*c3, 255))
                elif x < 7 and y < 7: px.append((*c1, 255))
                else: px.append((*c2, 255))
            else: px.append((0, 0, 0, 0))
    return px

def run():
    for b in ("wither_ore", "nether_wither_ore", "wither_essence_block", "wither_block", "iron_obsidian"):
        write_file(f"{BASE_RES}/blockstates/{b}.json", f"""{L} "variants": {L} "normal": {L} "model": "withercraft:{b}" {G} {G} {G}""")
        write_file(f"{BASE_RES}/models/block/{b}.json", f"""{L} "parent": "block/cube_all", "textures": {L} "all": "withercraft:blocks/{b}" {G} {G}""")
        write_file(f"{BASE_RES}/models/item/{b}.json", f"""{L} "parent": "withercraft:block/{b}" {G}""")

    for it in ("withered_bone", "wither_essence", "mixed_alloy_ingot", "wither_ingot", "reinforced_wither_plate", "void_plate", "boss1_star", "boss2_star", "boss3_star"):
        write_file(f"{BASE_RES}/models/item/{it}.json", f"""{L} "parent": "item/generated", "textures": {L} "layer0": "withercraft:items/{it}" {G} {G}""")

    make_png16(f"{BASE_RES}/textures/blocks/wither_ore.png", gen_ore((125, 125, 125), (18, 18, 22), 1))
    make_png16(f"{BASE_RES}/textures/blocks/nether_wither_ore.png", gen_ore((110, 42, 42), (16, 16, 20), 2))
    make_png16(f"{BASE_RES}/textures/blocks/wither_essence_block.png", gen_block((42, 36, 52), (20, 16, 26), (165, 155, 175)))
    make_png16(f"{BASE_RES}/textures/blocks/wither_block.png", gen_block((34, 34, 42), (16, 16, 22), (75, 70, 90)))
    make_png16(f"{BASE_RES}/textures/blocks/iron_obsidian.png", gen_block((24, 18, 38), (95, 100, 110), (45, 35, 65)))

    make_png16(f"{BASE_RES}/textures/items/withered_bone.png", gen_ingot((80, 76, 88), (52, 48, 58), (24, 22, 28)))
    make_png16(f"{BASE_RES}/textures/items/wither_essence.png", gen_gem((120, 105, 140), (55, 45, 70), (22, 18, 30)))
    make_png16(f"{BASE_RES}/textures/items/mixed_alloy_ingot.png", gen_ingot((235, 195, 120), (180, 125, 95), (105, 65, 55)))
    make_png16(f"{BASE_RES}/textures/items/wither_ingot.png", gen_ingot((95, 90, 115), (45, 42, 56), (18, 16, 24)))
    make_png16(f"{BASE_RES}/textures/items/reinforced_wither_plate.png", gen_block((52, 48, 65), (25, 22, 32), (110, 115, 130)))
    make_png16(f"{BASE_RES}/textures/items/void_plate.png", gen_block((35, 18, 55), (145, 80, 220), (210, 160, 255)))
    make_png16(f"{BASE_RES}/textures/items/boss1_star.png", gen_gem((210, 210, 230), (115, 115, 130), (45, 45, 55)))
    make_png16(f"{BASE_RES}/textures/items/boss2_star.png", gen_gem((245, 130, 150), (140, 45, 65), (55, 18, 25)))
    make_png16(f"{BASE_RES}/textures/items/boss3_star.png", gen_gem((235, 195, 255), (135, 55, 215), (48, 18, 82)))
    print("gen_02b_assets.py OK")

run()
