import os
import zlib
import struct

BASE_RES = "src/main/resources/assets/withercraft"
L = "{"
G = "}"
B1 = "["
B2 = "]"

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def make_png(path, w, h, grid):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        for x in range(w):
            r, g, b, a = grid[y][x]
            raw.extend([r, g, b, a])
    def chunk(tag, data):
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack("!IIBBBBB", w, h, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

def outline(grid):
    h, w = len(grid), len(grid[0])
    out = [row[:] for row in grid]
    for y in range(h):
        for x in range(w):
            if grid[y][x][3] == 0:
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < w and 0 <= ny < h and grid[ny][nx][3] > 0:
                            out[y][x] = (14, 10, 20, 255)
    return out

def draw_scythe(frame):
    g = [[(0, 0, 0, 0) for _ in range(32)] for _ in range(32)]
    for i in range(23):
        x, y = 4 + i, 28 - i
        g[y][x] = (48, 42, 58, 255)
        if x + 1 < 32: g[y][x + 1] = (32, 28, 40, 255)
        if i % 5 == 0 and y - 1 >= 0: g[y - 1][x] = (155, 75, 235, 255)
    g[8][24] = (230, 140, 255, 255) if frame == 0 else (160, 65, 235, 255)
    for x in range(3, 28):
        t = (27 - x) / 24.0
        ty = int(3 + (t ** 1.75) * 10)
        th = int(5.5 * (1.0 - t * 0.72)) + 1
        for dy in range(th):
            y = ty + dy
            if 0 <= y < 32:
                if dy == 0: g[y][x] = (38, 32, 52, 255)
                elif dy == th - 1: g[y][x] = (225, 150, 255, 255) if frame == 0 else (190, 105, 245, 255)
                else: g[y][x] = (135, 55, 210, 255) if (x + dy) % 4 == 0 else (68, 56, 92, 255)
    return outline(g)

def draw_blade(c_edge, c_core, is_paxel=False):
    g = [[(0, 0, 0, 0) for _ in range(32)] for _ in range(32)]
    for i in range(20):
        x, y = 4 + i, 27 - i
        g[y][x] = (55, 50, 68, 255)
        g[y][x + 1] = (35, 30, 45, 255)
    if is_paxel:
        for y in range(3, 18):
            for x in range(14, 29):
                if abs(y - 10) <= 7 and (x - 14) >= abs(y - 10) // 2:
                    g[y][x] = c_edge if (x >= 26 or y in (3, 17)) else c_core
    else:
        for i in range(17):
            bx, by = 11 + i, 20 - i
            for dx, dy in ((0, 0), (-1, 0), (0, 1), (-1, -1), (1, 1)):
                nx, ny = bx + dx, by + dy
                if 0 <= nx < 32 and 0 <= ny < 32:
                    g[ny][nx] = c_edge if (dx, dy) in ((0, 0), (-1, -1), (1, 1)) else c_core
    return outline(g)

def draw_armor(slot, c1, c2):
    g = [[(0, 0, 0, 0) for _ in range(16)] for _ in range(16)]
    for y in range(16):
        for x in range(16):
            ok = (4 <= x <= 11 and 3 <= y <= 9) if slot == "helmet" else ((3 <= x <= 12 and 3 <= y <= 13) if slot == "chestplate" else ((4 <= x <= 11 and 3 <= y <= 13 and not (7 <= x <= 8 and 8 <= y <= 13)) if slot == "leggings" else ((3 <= x <= 6 or 9 <= x <= 12) and 7 <= y <= 13)))
            if ok: g[y][x] = (*c2, 255) if (x in (3, 4, 11, 12) or y in (3, 13)) else (*c1, 255)
    return g

def run():
    make_png(f"{BASE_RES}/textures/items/void_scythe.png", 32, 64, draw_scythe(0) + draw_scythe(1))
    write_file(f"{BASE_RES}/textures/items/void_scythe.png.mcmeta", f"""{L} "animation": {L} "frametime": 6, "interpolate": true {G} {G}""")
    write_file(f"{BASE_RES}/models/item/void_scythe.json", f"""{L} "parent": "item/handheld", "textures": {L} "layer0": "withercraft:items/void_scythe" {G}, "display": {L} "thirdperson_righthand": {L} "rotation": {B1}0,-90,45{B2}, "translation": {B1}0,6.5,1.5{B2}, "scale": {B1}1.55,1.55,0.9{B2} {G}, "firstperson_righthand": {L} "rotation": {B1}0,-90,35{B2}, "translation": {B1}1.5,4.5,0.5{B2}, "scale": {B1}1.35,1.35,0.9{B2} {G} {G} {G}""")
    write_file(f"{BASE_RES}/models/item/wither_paxel.json", f"""{L} "parent": "item/handheld", "textures": {L} "layer0": "withercraft:items/wither_paxel" {G}, "display": {L} "thirdperson_righthand": {L} "rotation": {B1}0,-90,55{B2}, "translation": {B1}0,5.0,1.0{B2}, "scale": {B1}1.25,1.25,0.9{B2} {G}, "firstperson_righthand": {L} "rotation": {B1}0,-90,30{B2}, "translation": {B1}1.2,3.8,1.0{B2}, "scale": {B1}1.15,1.15,0.9{B2} {G} {G} {G}""")

    make_png(f"{BASE_RES}/textures/items/wither_paxel.png", 32, 32, draw_blade((220, 145, 255, 255), (68, 56, 92, 255), True))
    for t in ("wither_sword", "wither_pickaxe", "wither_axe", "wither_shovel", "wither_hoe"):
        write_file(f"{BASE_RES}/models/item/{t}.json", f"""{L} "parent": "item/handheld", "textures": {L} "layer0": "withercraft:items/{t}" {G} {G}""")
        make_png(f"{BASE_RES}/textures/items/{t}.png", 32, 32, draw_blade((185, 125, 245, 255), (72, 65, 98, 255), False))

    for it in ("wither_bow", "wither_crossbow", "wither_arrow", "wither_amulet", "entropy_stabilizer"):
        write_file(f"{BASE_RES}/models/item/{it}.json", f"""{L} "parent": "item/generated", "textures": {L} "layer0": "withercraft:items/{it}" {G} {G}""")
        make_png(f"{BASE_RES}/textures/items/{it}.png", 16, 16, draw_armor("helmet", (95, 70, 135), (185, 125, 245)))

    for pref, c1, c2 in (("wither_bone", (65, 62, 70), (115, 110, 125)), ("wither", (45, 42, 58), (95, 90, 115)), ("void_overlord", (32, 16, 52), (175, 95, 245))):
        for sl in ("helmet", "chestplate", "leggings", "boots"):
            nm = f"{pref}_{sl}"
            write_file(f"{BASE_RES}/models/item/{nm}.json", f"""{L} "parent": "item/generated", "textures": {L} "layer0": "withercraft:items/{nm}" {G} {G}""")
            make_png(f"{BASE_RES}/textures/items/{nm}.png", 16, 16, draw_armor(sl, c1, c2))
    print("gen_05c_hd_textures.py OK")

run()

