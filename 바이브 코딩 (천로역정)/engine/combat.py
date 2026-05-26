"""Combat engine for Pilgrim's Progress RPG"""

import random
from data.lang import get_text as t
from engine.ui import clear, divider, slow_print, prompt_choice


def combat(player, enemy):
    """
    Returns: 'victory' | 'dead' | 'fled'
    """
    while True:
        _draw_combat(player, enemy)
        action = _player_action(player)

        if action == "attack":
            dmg = _calc_player_dmg(player)
            enemy["hp"] -= dmg
            slow_print(f"\n  ⚔ {t('you_attack').format(dmg=dmg)}", delay=0.02)

        elif action == "pray":
            player.faith = min(100, player.faith + 10)
            slow_print(f"\n  🙏 {t('faith_boost')}", delay=0.02)

        elif action == "item":
            used = _use_item(player)
            if not used:
                continue

        elif action == "flee":
            player.hp = max(1, player.hp - 10)
            slow_print(f"\n  💨 {t('fled')}", delay=0.02)
            return "fled"

        # Check enemy defeat
        if enemy["hp"] <= 0:
            slow_print(f"\n  ✓ {t('enemy_slain').format(name=t(enemy['name']))}", delay=0.02)
            return "victory"

        # Enemy attacks
        e_dmg = _calc_enemy_dmg(player, enemy)
        player.hp -= e_dmg
        slow_print(f"\n  💥 {t('enemy_attack').format(name=t(enemy['name']), dmg=e_dmg)}", delay=0.02)

        if player.hp <= 0:
            return "dead"

        input(f"\n  {t('press_enter')}")


def _draw_combat(player, enemy):
    divider()
    print(f"\n  ⚔  {t('combat_header')}")
    print(f"\n  {t('your_hp')}: {player.hp}/{player.max_hp}  |  {t('stat_faith')}: {player.faith}")
    print(f"  {t('enemy_hp')} ({t(enemy['name'])}): {enemy['hp']}\n")


def _player_action(player):
    options = [
        t("attack"),
        t("pray"),
        t("use_item"),
        t("flee"),
    ]
    keys = ["attack", "pray", "item", "flee"]
    idx = prompt_choice(options)
    return keys[idx]


def _calc_player_dmg(player):
    base = player.strength + player.faith_bonus()
    bonus = 8 if "sword_spirit" in player.inventory else 0
    bonus += 5 if "scroll_truth" in player.inventory else 0
    return max(1, base + bonus + random.randint(-3, 5))


def _calc_enemy_dmg(player, enemy):
    defense = player.wisdom // 4
    defense += 5 if "armor_god" in player.inventory else 0
    defense += 4 if "shield_faith" in player.inventory else 0
    raw = enemy["attack"] + random.randint(-3, 4)
    return max(1, raw - defense)


def _use_item(player):
    usable = {
        "health_potion": 40,
        "bread_heaven": 999,
    }
    items_held = [i for i in player.inventory if i in usable]
    if not items_held:
        slow_print(f"\n  {t('no_items')}", delay=0.02)
        return False

    for i, item in enumerate(items_held, 1):
        print(f"  [{i}] {t(item)}")
    ch = input(f"  {t('choose')}: ").strip()
    if ch.isdigit() and 1 <= int(ch) <= len(items_held):
        chosen = items_held[int(ch) - 1]
        heal = usable[chosen]
        player.hp = min(player.max_hp, player.hp + heal)
        player.inventory.remove(chosen)
        slow_print(f"\n  ♥ {t('healed').format(hp=min(heal, player.max_hp))}", delay=0.02)
        return True
    return False
