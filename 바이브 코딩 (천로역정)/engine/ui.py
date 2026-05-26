"""UI helpers for Pilgrim's Progress RPG"""

import os
import sys
import time
from data.lang import get_text as t


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print("""
  ╔══════════════════════════════════════════════════╗
  ║        THE PILGRIM'S PROGRESS  |  천로역정       ║
  ║           An RPG by John Bunyan (1678)           ║
  ╚══════════════════════════════════════════════════╝""")


def divider():
    print("\n  " + "─" * 52)


def slow_print(text: str, delay: float = 0.03):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()


def prompt_choice(options: list) -> int:
    """Display numbered options, return 0-based index."""
    print()
    for i, opt in enumerate(options, 1):
        print(f"  [{i}] {opt}")
    while True:
        ch = input(f"\n  {t('choose')}: ").strip()
        if ch.isdigit() and 1 <= int(ch) <= len(options):
            return int(ch) - 1


def show_status(player):
    divider()
    print(f"\n  {t('status_header')}")
    print(f"  {t('stat_level')}: {player.level}  |  {t('stat_xp')}: {player.xp}/{player.level * 50}")
    print(f"  {t('stat_hp')}: {player.hp}/{player.max_hp}")

    # Faith bar
    faith_bar = "█" * (player.faith // 10) + "░" * (10 - player.faith // 10)
    print(f"  {t('stat_faith')}: [{faith_bar}] {player.faith}/100")

    print(f"  {t('stat_strength')}: {player.strength}  |  {t('stat_wisdom')}: {player.wisdom}  |  {t('stat_gold')}: {player.gold}")
    divider()
    input(f"  {t('press_enter')}")


def show_inventory(player):
    divider()
    print(f"\n  {t('inventory_hdr')}")
    if not player.inventory:
        print(f"  {t('empty_inv')}")
    else:
        for item in player.inventory:
            print(f"  • {t(item)}")
    divider()
