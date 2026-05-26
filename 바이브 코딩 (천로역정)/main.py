"""
Pilgrim's Progress RPG | 천로역정 RPG
Based on John Bunyan's "The Pilgrim's Progress" (1678)
"""

import sys
import os
import time
import random

sys.path.insert(0, os.path.dirname(__file__))

from data.player import Player
from data.lang import LANG, set_language, get_text as t
import data.stage_text  # patches LANG with all narrative text
from data.stages import STAGES
from data.enemies import ENEMIES
from engine.combat import combat
from engine.ui import (
    clear, banner, slow_print, divider, prompt_choice,
    show_status, show_inventory
)


def select_language():
    clear()
    banner()
    print("\n  [1] English")
    print("  [2] 한국어")
    while True:
        ch = input("\n  Select language / 언어 선택 (1/2): ").strip()
        if ch == "1":
            set_language("en")
            return
        elif ch == "2":
            set_language("ko")
            return


def intro(player):
    clear()
    banner()
    slow_print(t("intro_text"), delay=0.03)
    player.name = input(f"\n  {t('enter_name')} ").strip() or t("default_name")
    slow_print(f"\n  {t('welcome').format(name=player.name)}", delay=0.03)
    input(f"\n  {t('press_enter')}")


def run_stage(player, stage):
    clear()
    divider()
    print(f"\n  ⛰  {t(stage['title'])}\n")
    slow_print(t(stage["desc"]), delay=0.025)

    for event in stage.get("events", []):
        handle_event(player, event)
        if player.hp <= 0:
            return False  # died

    return True  # survived


def handle_event(player, event):
    etype = event["type"]

    if etype == "narrate":
        divider()
        slow_print(t(event["text"]), delay=0.025)
        input(f"\n  {t('press_enter')}")

    elif etype == "choice":
        divider()
        slow_print(t(event["text"]), delay=0.025)
        options = event["options"]
        idx = prompt_choice([t(o["label"]) for o in options])
        chosen = options[idx]
        slow_print(f"\n  → {t(chosen['result'])}", delay=0.025)
        apply_effects(player, chosen.get("effects", {}))
        input(f"\n  {t('press_enter')}")

    elif etype == "combat":
        divider()
        enemy_key = event["enemy"]
        enemy = dict(ENEMIES[enemy_key])  # copy
        slow_print(f"\n  ⚔  {t('enemy_appears').format(name=t(enemy['name']))}\n", delay=0.025)
        result = combat(player, enemy)
        if result == "dead":
            player.hp = 0
        elif result == "victory":
            reward = event.get("reward", {})
            apply_effects(player, reward)
            slow_print(f"\n  ✓ {t('victory_msg')}", delay=0.02)
            input(f"\n  {t('press_enter')}")

    elif etype == "shop":
        shop_event(player, event)

    elif etype == "rest":
        divider()
        slow_print(t(event["text"]), delay=0.025)
        heal = event.get("heal", 20)
        player.hp = min(player.max_hp, player.hp + heal)
        slow_print(f"\n  ♥ {t('healed').format(hp=heal)}", delay=0.02)
        input(f"\n  {t('press_enter')}")

    elif etype == "stat_check":
        divider()
        slow_print(t(event["text"]), delay=0.025)
        stat_val = getattr(player, event["stat"], 0)
        if stat_val >= event["threshold"]:
            slow_print(f"\n  ✓ {t(event['pass_text'])}", delay=0.02)
            apply_effects(player, event.get("pass_effects", {}))
        else:
            slow_print(f"\n  ✗ {t(event['fail_text'])}", delay=0.02)
            apply_effects(player, event.get("fail_effects", {}))
        input(f"\n  {t('press_enter')}")


def apply_effects(player, effects):
    if not effects:
        return
    if "hp" in effects:
        player.hp = min(player.max_hp, player.hp + effects["hp"])
    if "max_hp" in effects:
        player.max_hp += effects["max_hp"]
        player.hp += effects["max_hp"]
    if "faith" in effects:
        player.faith = min(100, player.faith + effects["faith"])
    if "strength" in effects:
        player.strength += effects["strength"]
    if "wisdom" in effects:
        player.wisdom += effects["wisdom"]
    if "gold" in effects:
        player.gold += effects["gold"]
    if "item" in effects:
        player.inventory.append(effects["item"])
        slow_print(f"\n  + {t('item_gained').format(item=t(effects['item']))}", delay=0.02)
    if "xp" in effects:
        player.gain_xp(effects["xp"])


def shop_event(player, event):
    divider()
    slow_print(t(event["text"]), delay=0.025)
    items = event["items"]
    while True:
        print(f"\n  {t('gold')}: {player.gold}")
        for i, item in enumerate(items, 1):
            print(f"  [{i}] {t(item['name'])} - {item['cost']} {t('gold')}  ({t(item['desc'])})")
        print(f"  [0] {t('leave_shop')}")
        ch = input(f"\n  {t('choose')}: ").strip()
        if ch == "0":
            break
        if ch.isdigit() and 1 <= int(ch) <= len(items):
            chosen = items[int(ch) - 1]
            if player.gold >= chosen["cost"]:
                player.gold -= chosen["cost"]
                apply_effects(player, chosen.get("effects", {}))
                slow_print(f"\n  ✓ {t('purchased').format(item=t(chosen['name']))}", delay=0.02)
            else:
                slow_print(f"\n  ✗ {t('not_enough_gold')}", delay=0.02)


def death_screen(player):
    clear()
    divider()
    slow_print(f"""
  ✝  {t('you_died')}

  {t('death_msg').format(name=player.name)}

  {t('restart_prompt')}
""", delay=0.03)
    input(f"  {t('press_enter')}")


def ending(player):
    clear()
    divider()
    slow_print(t("ending_text").format(name=player.name), delay=0.03)
    show_status(player)
    input(f"\n  {t('press_enter')}")


def main():
    select_language()
    player = Player()
    intro(player)

    for i, stage in enumerate(STAGES):
        show_status(player)
        alive = run_stage(player, stage)
        if not alive:
            death_screen(player)
            # Simple respawn with penalty
            player.hp = player.max_hp // 2
            player.faith = max(0, player.faith - 10)
            slow_print(f"\n  {t('respawn_msg')}", delay=0.03)
            input(f"\n  {t('press_enter')}")
            run_stage(player, stage)  # retry same stage

    ending(player)


if __name__ == "__main__":
    main()
