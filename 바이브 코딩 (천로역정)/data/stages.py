"""
Full stage definitions following Pilgrim's Progress narrative arc:
1. City of Destruction
2. Slough of Despond
3. Interpreter's House
4. The Cross & Palace Beautiful
5. Valley of Humiliation / Apollyon
6. Valley of the Shadow of Death
7. Vanity Fair
8. Doubting Castle
9. Delectable Mountains
10. River of Death & Celestial City
"""

STAGES = [
    # ── 1 ──────────────────────────────────────────────────────────────
    {
        "title": "stage1_title",
        "desc":  "stage1_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage1_narr1",
            },
            {
                "type": "choice",
                "text": "stage1_choice1",
                "options": [
                    {
                        "label": "stage1_opt1a",
                        "result": "stage1_res1a",
                        "effects": {"faith": 10, "xp": 15},
                    },
                    {
                        "label": "stage1_opt1b",
                        "result": "stage1_res1b",
                        "effects": {"faith": -5, "hp": -10},
                    },
                ],
            },
            {
                "type": "combat",
                "enemy": "worldly_wiseman",
                "reward": {"xp": 30, "gold": 10, "faith": 5},
            },
            {
                "type": "narrate",
                "text": "stage1_narr2",
            },
        ],
    },

    # ── 2 ──────────────────────────────────────────────────────────────
    {
        "title": "stage2_title",
        "desc":  "stage2_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage2_narr1",
            },
            {
                "type": "stat_check",
                "text": "stage2_check1",
                "stat": "faith",
                "threshold": 45,
                "pass_text": "stage2_pass1",
                "fail_text": "stage2_fail1",
                "pass_effects": {"hp": 10},
                "fail_effects": {"hp": -20},
            },
            {
                "type": "combat",
                "enemy": "slough_demon",
                "reward": {"xp": 25, "gold": 5, "faith": 5},
            },
            {
                "type": "choice",
                "text": "stage2_choice1",
                "options": [
                    {
                        "label": "stage2_opt1a",
                        "result": "stage2_res1a",
                        "effects": {"wisdom": 3, "xp": 10},
                    },
                    {
                        "label": "stage2_opt1b",
                        "result": "stage2_res1b",
                        "effects": {"hp": -15},
                    },
                ],
            },
        ],
    },

    # ── 3 ──────────────────────────────────────────────────────────────
    {
        "title": "stage3_title",
        "desc":  "stage3_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage3_narr1",
            },
            {
                "type": "choice",
                "text": "stage3_choice1",
                "options": [
                    {
                        "label": "stage3_opt1a",
                        "result": "stage3_res1a",
                        "effects": {"wisdom": 5, "faith": 5, "xp": 20, "item": "scroll_truth"},
                    },
                    {
                        "label": "stage3_opt1b",
                        "result": "stage3_res1b",
                        "effects": {"xp": 5},
                    },
                ],
            },
            {
                "type": "rest",
                "text": "stage3_rest1",
                "heal": 30,
            },
        ],
    },

    # ── 4 ──────────────────────────────────────────────────────────────
    {
        "title": "stage4_title",
        "desc":  "stage4_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage4_narr1",
            },
            {
                "type": "choice",
                "text": "stage4_choice1",
                "options": [
                    {
                        "label": "stage4_opt1a",
                        "result": "stage4_res1a",
                        "effects": {"faith": 20, "hp": 20, "item": "armor_god"},
                    },
                    {
                        "label": "stage4_opt1b",
                        "result": "stage4_res1b",
                        "effects": {"faith": 5},
                    },
                ],
            },
            {
                "type": "shop",
                "text": "stage4_shop1",
                "items": [
                    {
                        "name": "shop_potion_name",
                        "desc": "shop_potion_desc",
                        "cost": 10,
                        "effects": {"hp": 40},
                    },
                    {
                        "name": "shop_scroll_name",
                        "desc": "shop_scroll_desc",
                        "cost": 15,
                        "effects": {"strength": 5, "item": "scroll_truth"},
                    },
                ],
            },
        ],
    },

    # ── 5 ──────────────────────────────────────────────────────────────
    {
        "title": "stage5_title",
        "desc":  "stage5_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage5_narr1",
            },
            {
                "type": "stat_check",
                "text": "stage5_check1",
                "stat": "faith",
                "threshold": 55,
                "pass_text": "stage5_pass1",
                "fail_text": "stage5_fail1",
                "pass_effects": {"strength": 5},
                "fail_effects": {"hp": -15},
            },
            {
                "type": "combat",
                "enemy": "apollyon",
                "reward": {"xp": 100, "gold": 20, "faith": 15, "item": "sword_spirit"},
            },
            {
                "type": "narrate",
                "text": "stage5_narr2",
            },
        ],
    },

    # ── 6 ──────────────────────────────────────────────────────────────
    {
        "title": "stage6_title",
        "desc":  "stage6_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage6_narr1",
            },
            {
                "type": "combat",
                "enemy": "doubting_shadow",
                "reward": {"xp": 45, "gold": 8, "faith": 8},
            },
            {
                "type": "choice",
                "text": "stage6_choice1",
                "options": [
                    {
                        "label": "stage6_opt1a",
                        "result": "stage6_res1a",
                        "effects": {"faith": 10, "wisdom": 5, "xp": 20},
                    },
                    {
                        "label": "stage6_opt1b",
                        "result": "stage6_res1b",
                        "effects": {"hp": -25, "faith": -10},
                    },
                ],
            },
        ],
    },

    # ── 7 ──────────────────────────────────────────────────────────────
    {
        "title": "stage7_title",
        "desc":  "stage7_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage7_narr1",
            },
            {
                "type": "choice",
                "text": "stage7_choice1",
                "options": [
                    {
                        "label": "stage7_opt1a",
                        "result": "stage7_res1a",
                        "effects": {"faith": 15, "xp": 30},
                    },
                    {
                        "label": "stage7_opt1b",
                        "result": "stage7_res1b",
                        "effects": {"faith": -20, "hp": -10},
                    },
                ],
            },
            {
                "type": "combat",
                "enemy": "vanity_tempter",
                "reward": {"xp": 60, "gold": 25, "faith": 10},
            },
            {
                "type": "narrate",
                "text": "stage7_narr2",
            },
        ],
    },

    # ── 8 ──────────────────────────────────────────────────────────────
    {
        "title": "stage8_title",
        "desc":  "stage8_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage8_narr1",
            },
            {
                "type": "stat_check",
                "text": "stage8_check1",
                "stat": "wisdom",
                "threshold": 20,
                "pass_text": "stage8_pass1",
                "fail_text": "stage8_fail1",
                "pass_effects": {"xp": 20, "item": "key_promise"},
                "fail_effects": {"hp": -30},
            },
            {
                "type": "combat",
                "enemy": "giant_despair",
                "reward": {"xp": 80, "gold": 15, "faith": 10, "max_hp": 10},
            },
        ],
    },

    # ── 9 ──────────────────────────────────────────────────────────────
    {
        "title": "stage9_title",
        "desc":  "stage9_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage9_narr1",
            },
            {
                "type": "rest",
                "text": "stage9_rest1",
                "heal": 50,
            },
            {
                "type": "shop",
                "text": "stage9_shop1",
                "items": [
                    {
                        "name": "shop_bread_name",
                        "desc": "shop_bread_desc",
                        "cost": 20,
                        "effects": {"hp": 100},
                    },
                    {
                        "name": "shop_lantern_name",
                        "desc": "shop_lantern_desc",
                        "cost": 18,
                        "effects": {"wisdom": 5, "item": "lantern_word"},
                    },
                    {
                        "name": "shop_scroll_name",
                        "desc": "shop_scroll_desc",
                        "cost": 15,
                        "effects": {"strength": 5, "item": "scroll_truth"},
                    },
                ],
            },
            {
                "type": "choice",
                "text": "stage9_choice1",
                "options": [
                    {
                        "label": "stage9_opt1a",
                        "result": "stage9_res1a",
                        "effects": {"faith": 15, "wisdom": 5, "xp": 30},
                    },
                    {
                        "label": "stage9_opt1b",
                        "result": "stage9_res1b",
                        "effects": {"xp": 10, "faith": 5},
                    },
                ],
            },
            {
                "type": "combat",
                "enemy": "ignorance",
                "reward": {"xp": 55, "gold": 5, "faith": 8},
            },
        ],
    },

    # ── 10 ─────────────────────────────────────────────────────────────
    {
        "title": "stage10_title",
        "desc":  "stage10_desc",
        "events": [
            {
                "type": "narrate",
                "text": "stage10_narr1",
            },
            {
                "type": "stat_check",
                "text": "stage10_check1",
                "stat": "faith",
                "threshold": 65,
                "pass_text": "stage10_pass1",
                "fail_text": "stage10_fail1",
                "pass_effects": {"hp": 30, "faith": 10},
                "fail_effects": {"hp": -35},
            },
            {
                "type": "combat",
                "enemy": "river_demon",
                "reward": {"xp": 70, "gold": 10, "faith": 20},
            },
            {
                "type": "narrate",
                "text": "stage10_narr2",
            },
        ],
    },
]
