import os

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
    recipes = {
        "wither_paxel.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "SIP", "ABH", " V " {B2},
  "key": {L}
    "S": {L} "item": "withercraft:wither_sword" {G},
    "I": {L} "item": "withercraft:wither_ingot" {G},
    "P": {L} "item": "withercraft:wither_pickaxe" {G},
    "A": {L} "item": "withercraft:wither_axe" {G},
    "B": {L} "item": "withercraft:withered_bone" {G},
    "H": {L} "item": "withercraft:wither_hoe" {G},
    "V": {L} "item": "withercraft:wither_shovel" {G}
  {G},
  "result": {L} "item": "withercraft:wither_paxel", "count": 1 {G}
{G}""",
        "wither_arrow.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "E", "B", "F" {B2},
  "key": {L}
    "E": {L} "item": "withercraft:wither_essence" {G},
    "B": {L} "item": "withercraft:withered_bone" {G},
    "F": {L} "item": "minecraft:feather" {G}
  {G},
  "result": {L} "item": "withercraft:wither_arrow", "count": 8 {G}
{G}""",
        "wither_amulet.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} " G ", "GEG", " B " {B2},
  "key": {L}
    "G": {L} "item": "minecraft:gold_ingot" {G},
    "E": {L} "item": "withercraft:wither_essence_block" {G},
    "B": {L} "item": "withercraft:withered_bone" {G}
  {G},
  "result": {L} "item": "withercraft:wither_amulet", "count": 1 {G}
{G}""",
        "entropy_stabilizer.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} " O ", "IEI", " O " {B2},
  "key": {L}
    "O": {L} "item": "withercraft:iron_obsidian" {G},
    "I": {L} "item": "withercraft:wither_ingot" {G},
    "E": {L} "item": "minecraft:ender_eye" {G}
  {G},
  "result": {L} "item": "withercraft:entropy_stabilizer", "count": 1 {G}
{G}""",
        "wither_sword.json": f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} "I", "I", "B" {B2}, "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G}, "B": {L} "item": "withercraft:withered_bone" {G} {G}, "result": {L} "item": "withercraft:wither_sword", "count": 1 {G} {G}""",
        "wither_pickaxe.json": f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} "III", " B ", " B " {B2}, "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G}, "B": {L} "item": "withercraft:withered_bone" {G} {G}, "result": {L} "item": "withercraft:wither_pickaxe", "count": 1 {G} {G}""",
        "wither_axe.json": f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} "II", "IB", " B" {B2}, "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G}, "B": {L} "item": "withercraft:withered_bone" {G} {G}, "result": {L} "item": "withercraft:wither_axe", "count": 1 {G} {G}""",
        "wither_shovel.json": f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} "I", "B", "B" {B2}, "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G}, "B": {L} "item": "withercraft:withered_bone" {G} {G}, "result": {L} "item": "withercraft:wither_shovel", "count": 1 {G} {G}""",
        "wither_hoe.json": f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} "II", " B", " B" {B2}, "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G}, "B": {L} "item": "withercraft:withered_bone" {G} {G}, "result": {L} "item": "withercraft:wither_hoe", "count": 1 {G} {G}""",
        "void_scythe.json": f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} "III", " IB", "  B" {B2}, "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G}, "B": {L} "item": "withercraft:withered_bone" {G} {G}, "result": {L} "item": "withercraft:void_scythe", "count": 1 {G} {G}""",
        "wither_bow.json": f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} " IS", "B S", " IS" {B2}, "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G}, "B": {L} "item": "withercraft:withered_bone" {G}, "S": {L} "item": "minecraft:string" {G} {G}, "result": {L} "item": "withercraft:wither_bow", "count": 1 {G} {G}""",
        "wither_crossbow.json": f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} "IBI", "SWS", " B " {B2}, "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G}, "B": {L} "item": "withercraft:withered_bone" {G}, "S": {L} "item": "minecraft:string" {G}, "W": {L} "item": "withercraft:wither_block" {G} {G}, "result": {L} "item": "withercraft:wither_crossbow", "count": 1 {G} {G}"""
    }

    pats = { "helmet": '"MMM", "MCM"', "chestplate": '"MCM", "MMM", "MMM"', "leggings": '"MMM", "MCM", "M M"', "boots": '"MCM", "M M"' }
    for s, p in pats.items():
        recipes[f"wither_bone_{s}.json"] = f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} {p} {B2}, "key": {L} "M": {L} "item": "withercraft:withered_bone" {G}, "C": {L} "item": "withercraft:wither_essence_block" {G} {G}, "result": {L} "item": "withercraft:wither_bone_{s}", "count": 1 {G} {G}"""
        recipes[f"wither_{s}.json"] = f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} {p} {B2}, "key": {L} "M": {L} "item": "withercraft:reinforced_wither_plate" {G}, "C": {L} "item": "withercraft:boss1_star" {G} {G}, "result": {L} "item": "withercraft:wither_{s}", "count": 1 {G} {G}"""

    opats = { "helmet": '"PVP", "1N2"', "chestplate": '"P1P", "VNV", "P2P"', "leggings": '"PVP", "1N2", "P P"', "boots": '"1N2", "P P"' }
    for s, p in opats.items():
        recipes[f"void_overlord_{s}.json"] = f"""{L} "type": "minecraft:crafting_shaped", "pattern": {B1} {p} {B2}, "key": {L} "P": {L} "item": "withercraft:void_plate" {G}, "V": {L} "item": "withercraft:wither_block" {G}, "N": {L} "item": "minecraft:nether_star" {G}, "1": {L} "item": "withercraft:boss1_star" {G}, "2": {L} "item": "withercraft:boss2_star" {G} {G}, "result": {L} "item": "withercraft:void_overlord_{s}", "count": 1 {G} {G}"""

    for fname, content in recipes.items():
        write_file(f"{BASE_RES}/recipes/{fname}", content)
    print("gen_05b_equipment_recipes.py OK")

run()
