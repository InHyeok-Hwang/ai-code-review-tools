from engine.ui import slow_print
from data.lang import get_text as t


class Player:
    def __init__(self):
        self.name = "Christian"
        self.hp = 100
        self.max_hp = 100
        self.strength = 10
        self.wisdom = 10
        self.faith = 50       # 0–100, core spiritual stat
        self.gold = 20
        self.xp = 0
        self.level = 1
        self.inventory = []
        self.defeated = []    # track which enemies beaten

    def gain_xp(self, amount):
        self.xp += amount
        needed = self.level * 50
        if self.xp >= needed:
            self.xp -= needed
            self.level += 1
            self.max_hp += 15
            self.hp = self.max_hp
            self.strength += 3
            self.wisdom += 2
            slow_print(f"\n  ★ {t('level_up').format(level=self.level)}", delay=0.03)

    def is_alive(self):
        return self.hp > 0

    def attack_power(self):
        bonus = 5 if "scroll_truth" in self.inventory else 0
        bonus += 8 if "sword_spirit" in self.inventory else 0
        return self.strength + bonus + random.randint(0, 5)

    def defense(self):
        bonus = 5 if "armor_god" in self.inventory else 0
        return self.wisdom // 3 + bonus

    def faith_bonus(self):
        # Faith amplifies damage and reduces incoming hits
        return self.faith // 20  # 0–5 bonus


import random
