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
    ru_lang = """itemGroup.withercraft_tab=Wither Craft
tile.withercraft.wither_ore.name=Руда Иссушения
tile.withercraft.nether_wither_ore.name=Адская Руда Иссушения
tile.withercraft.wither_essence_block.name=Блок Эссенции Иссушения
tile.withercraft.wither_block.name=Блок Иссушения
tile.withercraft.iron_obsidian.name=Железный Обсидиан
tile.withercraft.ash_stone.name=Пепельный Камень
tile.withercraft.withered_dirt.name=Иссушенная Земля
tile.withercraft.charred_log.name=Обугленное Дерево
tile.withercraft.ash_wart.name=Пепельный Нарост
tile.withercraft.wither_portal.name=Портал в Иссушенные Пустоши
tile.withercraft.curse_obelisk.name=Обелиск Проклятия
tile.withercraft.trophy_boss1.name=Трофей Искажённого Иссушителя
tile.withercraft.trophy_boss2.name=Трофей Владыки Разложения
tile.withercraft.trophy_boss3.name=Трофей Императора Пустоты
tile.withercraft.grim_scarecrow.name=Тотем Искажения Душ
tile.withercraft.altar_core.name=Ядро Алтаря Трансмутации
tile.withercraft.coal_ash_generator.name=Угольно-пепельный Генератор
tile.withercraft.essence_generator.name=Генератор Эссенции Иссушения
tile.withercraft.entropy_condenser.name=Конденсатор Энтропии
tile.withercraft.supernova_reactor.name=Ядро Реактора Сверхновой Пустоты
tile.withercraft.basic_void_cable.name=Базовый Кабель Пустоты
tile.withercraft.wither_cable.name=Кабель Иссушения
tile.withercraft.void_superconductor.name=Сверхпроводник Пустоты
tile.withercraft.void_stabilizer.name=Пилон Стабилизации Пустоты
item.withercraft.withered_bone.name=Иссушенная Кость
item.withercraft.wither_essence.name=Эссенция Иссушения
item.withercraft.mixed_alloy_ingot.name=Смешанный Слиток
item.withercraft.wither_ingot.name=Слиток Иссушения
item.withercraft.reinforced_wither_plate.name=Укреплённая Пластина Иссушения
item.withercraft.void_plate.name=Пластина Пустоты
item.withercraft.boss1_star.name=Звезда Искажённого Иссушителя
item.withercraft.boss2_star.name=Звезда Владыки Разложения
item.withercraft.boss3_star.name=Звезда Императора Пустоты
item.withercraft.wither_bone_helmet.name=Костяной Шлем Иссушения
item.withercraft.wither_bone_chestplate.name=Костяной Нагрудник Иссушения
item.withercraft.wither_bone_leggings.name=Костяные Поножи Иссушения
item.withercraft.wither_bone_boots.name=Костяные Ботинки Иссушения
item.withercraft.wither_helmet.name=Шлем Иссушения
item.withercraft.wither_chestplate.name=Нагрудник Иссушения
item.withercraft.wither_leggings.name=Поножи Иссушения
item.withercraft.wither_boots.name=Ботинки Иссушения
item.withercraft.void_overlord_helmet.name=Шлем Повелителя Пустоты
item.withercraft.void_overlord_chestplate.name=Нагрудник Повелителя Пустоты
item.withercraft.void_overlord_leggings.name=Поножи Повелителя Пустоты
item.withercraft.void_overlord_boots.name=Ботинки Повелителя Пустоты
item.withercraft.wither_sword.name=Меч Иссушения
item.withercraft.wither_pickaxe.name=Кирка Иссушения
item.withercraft.wither_axe.name=Топор Иссушения
item.withercraft.wither_shovel.name=Лопата Иссушения
item.withercraft.wither_hoe.name=Мотыга Иссушения
item.withercraft.wither_paxel.name=Разрушитель Пустоты (Мультиинструмент)
item.withercraft.void_scythe.name=Коса Жнеца Пустоты
item.withercraft.wither_bow.name=Лук Иссушения
item.withercraft.wither_crossbow.name=Арбалет Иссушения
item.withercraft.wither_arrow.name=Стрела Иссушения
item.withercraft.wither_amulet.name=Амулет Иссушения
item.withercraft.entropy_stabilizer.name=Катализатор Стабилизации
item.withercraft.wither_flint_and_steel.name=Огниво Иссушения
item.withercraft.void_book.name=Книга Пустоты
enchantment.withercraft.seal_of_decay=Печать Разложения
enchantment.withercraft.aura_of_decay=Аура Разложения
enchantment.withercraft.void_shot=Стрела Пустоты
death.attack.withercraft.entropy_decay=%1$s был поглощён собственной Энтропией
death.attack.withercraft.void_boss=%1$s был стёрт в прах силой Пустоты
"""
    write_file(f"{BASE_RES}/lang/ru_ru.lang", ru_lang)
    write_file(f"{BASE_RES}/lang/en_us.lang", ru_lang)

    # 20 Advancements in Wither Craft tab
    adv_list = [
        ("root", None, "withercraft:withered_bone", "Wither Craft", "Начало пути разложения", "withercraft:withered_bone", True),
        ("essence", "root", "withercraft:wither_essence", "Концентрат Тьмы", "Получите Эссенцию Иссушения", "withercraft:wither_essence", False),
        ("essence_block", "essence", "withercraft:wither_essence_block", "Сжатый Распад", "Скрафтите Блок Эссенции Иссушения", "withercraft:wither_essence_block", False),
        ("mixed_alloy", "essence", "withercraft:mixed_alloy_ingot", "Алхимический Сплав", "Создайте Смешанный Слиток", "withercraft:mixed_alloy_ingot", False),
        ("wither_ingot", "mixed_alloy", "withercraft:wither_ingot", "Металл Иссушения", "Скрафтите Слиток Иссушения", "withercraft:wither_ingot", False),
        ("iron_obsidian", "essence_block", "withercraft:iron_obsidian", "Несокрушимый Монолит", "Создайте Железный Обсидиан", "withercraft:iron_obsidian", False),
        ("bone_armor", "root", "withercraft:wither_bone_chestplate", "Костяной Доспех", "Скрафтите Костяной Нагрудник Иссушения", "withercraft:wither_bone_chestplate", False),
        ("wither_armor", "bone_armor", "withercraft:wither_chestplate", "Закалённый в Пепле", "Скрафтите Нагрудник Иссушения", "withercraft:wither_chestplate", False),
        ("overlord_armor", "wither_armor", "withercraft:void_overlord_chestplate", "Повелитель Пустоты", "Скрафтите финальный Нагрудник Повелителя Пустоты", "withercraft:void_overlord_chestplate", False),
        ("paxel", "wither_ingot", "withercraft:wither_paxel", "Пять в Одном", "Соберите Мультиинструмент Разрушитель Пустоты", "withercraft:wither_paxel", False),
        ("scythe", "wither_ingot", "withercraft:void_scythe", "Жнец Душ", "Выкуйте Косу Жнеца Пустоты", "withercraft:void_scythe", False),
        ("amulet", "essence_block", "withercraft:wither_amulet", "Иммунитет к Разложению", "Скрафтите Амулет Иссушения", "withercraft:wither_amulet", False),
        ("stabilizer", "iron_obsidian", "withercraft:entropy_stabilizer", "Контроль Энтропии", "Создайте Катализатор Стабилизации", "withercraft:entropy_stabilizer", False),
        ("flint", "iron_obsidian", "withercraft:wither_flint_and_steel", "Ключ к Пустошам", "Скрафтите Огниво Иссушения", "withercraft:wither_flint_and_steel", False),
        ("altar", "iron_obsidian", "withercraft:altar_core", "Алтарь Трансмутации", "Создайте Ядро Алтаря Трансмутации", "withercraft:altar_core", False),
        ("gen1", "essence_block", "withercraft:coal_ash_generator", "Пепельная Энергия", "Скрафтите Угольно-пепельный Генератор", "withercraft:coal_ash_generator", False),
        ("reactor", "overlord_armor", "withercraft:supernova_reactor", "Сверхновая Пустоты", "Скрафтите Ядро Реактора Сверхновой", "withercraft:supernova_reactor", False),
        ("boss1", "essence_block", "withercraft:boss1_star", "Искажённый Повержен", "Победите Искажённого Иссушителя (Тир 1)", "withercraft:boss1_star", False),
        ("boss2", "boss1", "withercraft:boss2_star", "Падение Владыки", "Победите Владыку Разложения (Тир 2)", "withercraft:boss2_star", False),
        ("boss3", "boss2", "withercraft:boss3_star", "Конец Пустоты", "Победите Императора Пустоты (Тир 3)", "withercraft:boss3_star", False)
    ]

    for aid, parent, icon, title, desc, item_req, is_root in adv_list:
        p_line = f'"parent": "withercraft:{parent}",' if parent else '"background": "minecraft:textures/blocks/obsidian.png",'
        frame = "challenge" if aid in ("overlord_armor", "paxel", "boss3", "reactor") else "task"
        write_file(f"{BASE_RES}/advancements/{aid}.json", f"""{L}
  "display": {L}
    "icon": {L} "item": "{icon}" {G},
    "title": "{title}",
    "description": "{desc}",
    "frame": "{frame}",
    "show_toast": true,
    "announce_to_chat": true
  {G},
  {p_line}
  "criteria": {L}
    "has_item": {L}
      "trigger": "minecraft:inventory_changed",
      "conditions": {L} "items": {B1} {L} "item": "{item_req}" {G} {B2} {G}
    {G}
  {G}
{G}""")

    # Ready FTB Quests Chapter SNBT
    write_file(f"{BASE_RES}/quests/withercraft_chapter.snbt", f"""{L}
  title: "Wither Craft: Путь Разложения",
  icon: "withercraft:wither_ingot",
  default_quest_shape: "hexagon",
  quests: {B1}
    {L} x: 0.0d, y: 0.0d, tasks: {B1} {L} type: "item", items: {B1} {L} item: "withercraft:withered_bone", count: 4L {G} {B2} {G} {B2}, rewards: {B1} {L} type: "item", item: {L} item: "withercraft:wither_essence", count: 2 {G} {G} {B2} {G},
    {L} x: 2.0d, y: 0.0d, tasks: {B1} {L} type: "item", items: {B1} {L} item: "withercraft:wither_ingot", count: 1L {G} {B2} {G} {B2} {G},
    {L} x: 4.0d, y: 0.0d, tasks: {B1} {L} type: "item", items: {B1} {L} item: "withercraft:wither_paxel", count: 1L {G} {B2} {G} {B2} {G},
    {L} x: 2.0d, y: 2.0d, tasks: {B1} {L} type: "item", items: {B1} {L} item: "withercraft:boss1_star", count: 1L {G} {B2} {G} {B2} {G},
    {L} x: 4.0d, y: 2.0d, tasks: {B1} {L} type: "item", items: {B1} {L} item: "withercraft:boss2_star", count: 1L {G} {B2} {G} {B2} {G},
    {L} x: 6.0d, y: 2.0d, tasks: {B1} {L} type: "item", items: {B1} {L} item: "withercraft:boss3_star", count: 1L {G} {B2} {G} {B2} {G}
  {B2}
{G}""")
    print("gen_10_lang_adv_quests.py OK")

run()

