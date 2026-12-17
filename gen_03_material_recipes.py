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
        "wither_essence_from_bones.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "BB", "BB" {B2},
  "key": {L} "B": {L} "item": "withercraft:withered_bone" {G} {G},
  "result": {L} "item": "withercraft:wither_essence", "count": 2 {G}
{G}""",
        "wither_essence_block.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "EE", "EE" {B2},
  "key": {L} "E": {L} "item": "withercraft:wither_essence" {G} {G},
  "result": {L} "item": "withercraft:wither_essence_block", "count": 1 {G}
{G}""",
        "wither_essence_unpack.json": f"""{L}
  "type": "minecraft:crafting_shapeless",
  "ingredients": {B1} {L} "item": "withercraft:wither_essence_block" {G} {B2},
  "result": {L} "item": "withercraft:wither_essence", "count": 4 {G}
{G}""",
        "wither_skull_from_essence_blocks.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "BBB", "BBB", "BBB" {B2},
  "key": {L} "B": {L} "item": "withercraft:wither_essence_block" {G} {G},
  "result": {L} "item": "minecraft:skull", "data": 1, "count": 1 {G}
{G}""",
        "mixed_alloy_ingot.json": f"""{L}
  "type": "minecraft:crafting_shapeless",
  "ingredients": {B1}
    {L} "item": "minecraft:gold_ingot" {G},
    {L} "item": "minecraft:iron_ingot" {G},
    {L} "item": "minecraft:redstone" {G},
    {L} "item": "minecraft:diamond" {G}
  {B2},
  "result": {L} "item": "withercraft:mixed_alloy_ingot", "count": 2 {G}
{G}""",
        "wither_ingot.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} " E ", "EME", " E " {B2},
  "key": {L}
    "E": {L} "item": "withercraft:wither_essence_block" {G},
    "M": {L} "item": "withercraft:mixed_alloy_ingot" {G}
  {G},
  "result": {L} "item": "withercraft:wither_ingot", "count": 1 {G}
{G}""",
        "wither_block.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "III", "III", "III" {B2},
  "key": {L} "I": {L} "item": "withercraft:wither_ingot" {G} {G},
  "result": {L} "item": "withercraft:wither_block", "count": 1 {G}
{G}""",
        "wither_ingot_unpack.json": f"""{L}
  "type": "minecraft:crafting_shapeless",
  "ingredients": {B1} {L} "item": "withercraft:wither_block" {G} {B2},
  "result": {L} "item": "withercraft:wither_ingot", "count": 9 {G}
{G}""",
        "iron_obsidian.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "IEI", "EDE", "IEI" {B2},
  "key": {L}
    "I": {L} "item": "minecraft:iron_block" {G},
    "E": {L} "item": "withercraft:wither_essence_block" {G},
    "D": {L} "item": "minecraft:diamond_block" {G}
  {G},
  "result": {L} "item": "withercraft:iron_obsidian", "count": 8 {G}
{G}""",
        "reinforced_wither_plate.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "OIW", "IWI", "WIO" {B2},
  "key": {L}
    "O": {L} "item": "withercraft:iron_obsidian" {G},
    "I": {L} "item": "withercraft:wither_ingot" {G},
    "W": {L} "item": "withercraft:wither_essence_block" {G}
  {G},
  "result": {L} "item": "withercraft:reinforced_wither_plate", "count": 2 {G}
{G}""",
        "void_plate.json": f"""{L}
  "type": "minecraft:crafting_shaped",
  "pattern": {B1} "PBP", "SNS", "PBP" {B2},
  "key": {L}
    "P": {L} "item": "withercraft:reinforced_wither_plate" {G},
    "B": {L} "item": "withercraft:wither_block" {G},
    "N": {L} "item": "minecraft:nether_star" {G},
    "S": {L} "item": "withercraft:boss1_star" {G}
  {G},
  "result": {L} "item": "withercraft:void_plate", "count": 2 {G}
{G}"""
    }
    for fname, content in recipes.items():
        write_file(f"{BASE_RES}/recipes/{fname}", content)
    print("gen_03_material_recipes.py OK")

run()
