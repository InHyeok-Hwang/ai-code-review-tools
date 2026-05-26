"""
Bilingual text system — English / Korean
"""

_lang = "en"


def set_language(lang: str):
    global _lang
    _lang = lang


def get_text(key: str, **kwargs) -> str:
    data = LANG.get(key, {})
    if isinstance(data, dict):
        text = data.get(_lang, data.get("en", key))
    else:
        text = str(data)
    if kwargs:
        try:
            text = text.format(**kwargs)
        except KeyError:
            pass
    return text


LANG = {
    # ── UI ────────────────────────────────────────────────
    "intro_text": {
        "en": """
  You carry a great burden on your back and a Book in your hand.
  A voice whispers: 'The City where you dwell shall be burned with fire.
  Flee from the Wrath to come — seek the Celestial City.'

  Your journey is about to begin.
""",
        "ko": """
  당신의 등에는 무거운 짐이, 손에는 한 권의 책이 있습니다.
  한 음성이 속삭입니다: '네가 사는 이 도성은 불로 타버릴 것이다.
  다가오는 진노에서 피하라 — 천상의 도성을 찾아라.'

  당신의 여정이 시작됩니다.
"""
    },
    "enter_name": {
        "en": "Enter your pilgrim name (default: Christian):",
        "ko": "순례자 이름을 입력하세요 (기본값: 크리스천):"
    },
    "default_name": {"en": "Christian", "ko": "크리스천"},
    "welcome": {
        "en": "\n  Arise, {name}. The road to the Celestial City is long and perilous.",
        "ko": "\n  일어나라, {name}. 천상의 도성으로 가는 길은 멀고 험합니다."
    },
    "press_enter": {"en": "[Press Enter to continue]", "ko": "[Enter를 눌러 계속]"},
    "choose":      {"en": "Your choice", "ko": "선택"},
    "gold":        {"en": "Gold", "ko": "골드"},
    "leave_shop":  {"en": "Leave", "ko": "떠나기"},
    "purchased":   {"en": "Purchased: {item}", "ko": "{item} 구입 완료"},
    "not_enough_gold": {"en": "Not enough gold.", "ko": "골드가 부족합니다."},
    "item_gained": {"en": "Item gained: {item}", "ko": "아이템 획득: {item}"},
    "healed":      {"en": "Restored {hp} HP.", "ko": "HP {hp} 회복."},
    "level_up":    {"en": "Level Up! You are now Level {level}!", "ko": "레벨 업! 현재 레벨: {level}!"},
    "you_died":    {"en": "YOU HAVE FALLEN", "ko": "당신은 쓰러졌습니다"},
    "death_msg":   {
        "en": "  {name} has strayed from the path and fallen.\n  But grace is not yet spent...",
        "ko": "  {name}은(는) 길을 잃고 쓰러졌습니다.\n  그러나 은혜는 아직 남아 있습니다..."
    },
    "restart_prompt": {"en": "You are revived by grace.", "ko": "은혜로 다시 살아났습니다."},
    "respawn_msg":    {"en": "With weary legs, you rise again and return to the path.", "ko": "지친 발걸음으로 다시 일어나 길로 돌아갑니다."},
    "victory_msg":    {"en": "Victory! You have overcome.", "ko": "승리! 당신은 이겨냈습니다."},
    "enemy_appears":  {"en": "A foe appears: {name}!", "ko": "적이 나타났습니다: {name}!"},

    # ── STATUS ────────────────────────────────────────────
    "status_header": {"en": "── Pilgrim Status ──", "ko": "── 순례자 현황 ──"},
    "stat_level":    {"en": "Level", "ko": "레벨"},
    "stat_hp":       {"en": "HP", "ko": "체력"},
    "stat_faith":    {"en": "Faith", "ko": "믿음"},
    "stat_strength": {"en": "Strength", "ko": "힘"},
    "stat_wisdom":   {"en": "Wisdom", "ko": "지혜"},
    "stat_gold":     {"en": "Gold", "ko": "골드"},
    "stat_xp":       {"en": "XP", "ko": "경험치"},
    "inventory_hdr": {"en": "── Inventory ──", "ko": "── 소지품 ──"},
    "empty_inv":     {"en": "(empty)", "ko": "(비어 있음)"},

    # ── COMBAT ────────────────────────────────────────────
    "combat_header": {"en": "⚔  BATTLE", "ko": "⚔  전투"},
    "your_hp":       {"en": "Your HP", "ko": "내 HP"},
    "enemy_hp":      {"en": "Enemy HP", "ko": "적 HP"},
    "attack":        {"en": "Attack", "ko": "공격"},
    "pray":          {"en": "Pray (Faith boost)", "ko": "기도 (믿음 강화)"},
    "use_item":      {"en": "Use Item", "ko": "아이템 사용"},
    "flee":          {"en": "Flee", "ko": "도망"},
    "you_attack":    {"en": "You strike for {dmg} damage!", "ko": "당신이 {dmg} 피해를 입혔습니다!"},
    "enemy_attack":  {"en": "{name} strikes for {dmg} damage!", "ko": "{name}이(가) {dmg} 피해를 입혔습니다!"},
    "faith_boost":   {"en": "You pray — Faith surges! (+10 Faith, attack empowered)", "ko": "기도합니다 — 믿음이 솟구칩니다! (+10 믿음, 공격력 강화)"},
    "fled":          {"en": "You fled from battle. (HP penalty)", "ko": "전투에서 도망쳤습니다. (HP 페널티)"},
    "no_items":      {"en": "No usable items.", "ko": "사용할 아이템이 없습니다."},
    "enemy_slain":   {"en": "{name} has been defeated!", "ko": "{name}을(를) 물리쳤습니다!"},

    # ── ITEMS ─────────────────────────────────────────────
    "scroll_truth":   {"en": "Scroll of Truth", "ko": "진리의 두루마리"},
    "sword_spirit":   {"en": "Sword of the Spirit", "ko": "성령의 검"},
    "armor_god":      {"en": "Armor of God", "ko": "하나님의 전신갑주"},
    "shield_faith":   {"en": "Shield of Faith", "ko": "믿음의 방패"},
    "health_potion":  {"en": "Health Potion", "ko": "체력 물약"},
    "bread_heaven":   {"en": "Bread of Heaven", "ko": "하늘의 떡"},
    "key_promise":    {"en": "Key of Promise", "ko": "약속의 열쇠"},
    "lantern_word":   {"en": "Lantern of the Word", "ko": "말씀의 등불"},

    # ── ENEMIES ───────────────────────────────────────────
    "enemy_worldly_wiseman":  {"en": "Mr. Worldly Wiseman", "ko": "세속 현인 씨"},
    "enemy_slough_demon":     {"en": "Slough Demon", "ko": "낙담의 수렁 악마"},
    "enemy_apollyon":         {"en": "Apollyon", "ko": "아볼루온"},
    "enemy_giant_despair":    {"en": "Giant Despair", "ko": "절망 거인"},
    "enemy_vanity_tempter":   {"en": "Vanity Tempter", "ko": "허영의 시장 유혹자"},
    "enemy_doubting_shadow":  {"en": "Shadow of Doubt", "ko": "의심의 그림자"},
    "enemy_river_demon":      {"en": "River Demon", "ko": "강의 악마"},
    "enemy_ignorance":        {"en": "Ignorance", "ko": "무지"},

    # ── SHOP ITEMS ────────────────────────────────────────
    "shop_potion_name": {"en": "Health Potion", "ko": "체력 물약"},
    "shop_potion_desc": {"en": "Restores 40 HP", "ko": "HP 40 회복"},
    "shop_scroll_name": {"en": "Scroll of Truth", "ko": "진리의 두루마리"},
    "shop_scroll_desc": {"en": "+5 Attack", "ko": "공격력 +5"},
    "shop_bread_name":  {"en": "Bread of Heaven", "ko": "하늘의 떡"},
    "shop_bread_desc":  {"en": "Restores HP fully once", "ko": "HP 완전 회복 (1회)"},
    "shop_lantern_name":{"en": "Lantern of the Word", "ko": "말씀의 등불"},
    "shop_lantern_desc":{"en": "+5 Wisdom", "ko": "지혜 +5"},

    # ── ENDING ────────────────────────────────────────────
    "ending_text": {
        "en": """
  ════════════════════════════════════
      THE CELESTIAL CITY
  ════════════════════════════════════

  {name} stood at last before the shining gates.
  The River of Death lay behind, crossed by faith alone.
  Trumpets sounded. The King Himself welcomed the pilgrim home.

  'Well done, good and faithful servant.
   Enter thou into the joy of thy Lord.'

  ✦  YOUR PILGRIMAGE IS COMPLETE  ✦
""",
        "ko": """
  ════════════════════════════════════
      천상의 도성
  ════════════════════════════════════

  {name}은(는) 마침내 빛나는 성문 앞에 섰습니다.
  죽음의 강은 오직 믿음으로 건너 이제 뒤에 있습니다.
  나팔 소리가 울려 퍼졌습니다. 왕께서 친히 순례자를 맞이하셨습니다.

  '잘하였도다, 착하고 충성된 종아.
   네 주인의 즐거움에 참여할지어다.'

  ✦  순례 여정이 완성되었습니다  ✦
"""
    },
}
