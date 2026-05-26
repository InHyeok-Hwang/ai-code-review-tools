"""
Stage-specific narrative text — bilingual.
This module patches LANG in data/lang.py at import time.
"""

from data.lang import LANG

STAGE_TEXT = {
    # ════════════ STAGE 1: City of Destruction ════════════
    "stage1_title": {"en": "Chapter I — The City of Destruction", "ko": "제1장 — 멸망의 도성"},
    "stage1_desc": {
        "en": "You live in the City of Destruction. Armed with a Book and burdened by the weight of your sins, you hear the warning of Evangelist: flee before the fire falls.",
        "ko": "당신은 멸망의 도성에 살고 있습니다. 책을 손에 쥐고 죄의 무게로 짓눌린 채, 전도자의 경고를 듣습니다: 불이 내리기 전에 도망하라."
    },
    "stage1_narr1": {
        "en": "Evangelist meets you on the road, pointing toward a shining light far away.\n  'Do you see that wicket gate? Make haste — your life depends upon it.'",
        "ko": "전도자가 길에서 당신을 만나, 저 멀리 빛나는 빛을 가리킵니다.\n  '저 좁은 문이 보이느냐? 서둘러라 — 네 목숨이 달린 일이다.'"
    },
    "stage1_choice1": {
        "en": "Your neighbor Obstinate grabs your arm. 'Stay! You are mad to leave comfort and safety.' What do you do?",
        "ko": "이웃 완고 씨가 팔을 잡습니다. '머물러라! 안락함과 안전을 버리다니 미쳤군.' 어떻게 하겠습니까?"
    },
    "stage1_opt1a": {"en": "Shake free and press on toward the gate.", "ko": "뿌리치고 문을 향해 나아간다."},
    "stage1_opt1b": {"en": "Hesitate and listen to Obstinate.", "ko": "망설이며 완고 씨의 말을 듣는다."},
    "stage1_res1a": {
        "en": "You free yourself and run. Pliable joins you briefly, but turns back at the first hardship. You press on alone.",
        "ko": "몸을 빼고 달립니다. 유연 씨가 잠시 함께하지만 첫 어려움에 돌아갑니다. 혼자 계속 나아갑니다."
    },
    "stage1_res1b": {
        "en": "You waver. Precious time is lost and doubt seeps in. Mr. Worldly Wiseman seizes the moment to confront you.",
        "ko": "주저합니다. 소중한 시간을 잃고 의심이 스며듭니다. 세속 현인 씨가 이 틈을 타 당신 앞에 섭니다."
    },
    "stage1_narr2": {
        "en": "The wicket gate stands before you. Goodwill opens it and pulls you inside, away from the arrows of Beelzebub's castle.\n  'Knock, and it shall be opened.'",
        "ko": "좁은 문이 당신 앞에 서 있습니다. 선의 씨가 문을 열어 당신을 안으로 당겨, 바알세불 성의 화살을 피하게 합니다.\n  '두드리라, 그리하면 열릴 것이다.'"
    },

    # ════════════ STAGE 2: Slough of Despond ════════════
    "stage2_title": {"en": "Chapter II — The Slough of Despond", "ko": "제2장 — 낙담의 수렁"},
    "stage2_desc": {
        "en": "The path plunges into a terrible bog — the Slough of Despond — filled with the scum and filth of sin and guilt. Many pilgrims have drowned here in despair.",
        "ko": "길이 끔찍한 늪으로 이어집니다 — 죄와 죄책감의 찌꺼기로 가득 찬 낙담의 수렁. 많은 순례자들이 여기서 절망 속에 빠져 죽었습니다."
    },
    "stage2_narr1": {
        "en": "You sink to your knees in the mire. The weight of your burden drags you deeper. \n  Your companion Pliable scrambles out on the near side and flees home, cursing you.",
        "ko": "당신은 진흙에 무릎까지 빠집니다. 짐의 무게가 당신을 더 깊이 끌어당깁니다.\n  동행 유연 씨가 가까운 쪽으로 기어 나가 집으로 달아나며 당신을 저주합니다."
    },
    "stage2_check1": {
        "en": "The mire rises to your chest. Only faith can keep your head above the slough. (Faith check)",
        "ko": "수렁이 가슴까지 찹니다. 오직 믿음만이 당신의 머리를 수렁 위에 있게 할 수 있습니다. (믿음 판정)"
    },
    "stage2_pass1": {
        "en": "Your faith holds. Help appears — a man named Help reaches down and pulls you to the stepping stones.",
        "ko": "믿음이 버팁니다. 도움이 나타납니다 — '도움' 이라는 사람이 손을 내밀어 디딤돌로 당신을 끌어올립니다."
    },
    "stage2_fail1": {
        "en": "Doubt drags you under. You swallow dark water before dragging yourself to the bank, wounded and weary.",
        "ko": "의심이 당신을 끌어내립니다. 상처 입고 지친 채로 강둑에 기어오르기 전에 검은 물을 삼킵니다."
    },
    "stage2_choice1": {
        "en": "You meet Help on the bank. He says the King has placed stepping stones through the slough, but few use them. Will you memorize their locations?",
        "ko": "강둑에서 도움 씨를 만납니다. 왕이 수렁을 통과하는 디딤돌을 놓았지만 이용하는 사람이 거의 없다고 합니다. 그 위치를 기억하겠습니까?"
    },
    "stage2_opt1a": {"en": "Yes — study the stepping stones carefully.", "ko": "예 — 디딤돌을 꼼꼼히 살펴본다."},
    "stage2_opt1b": {"en": "Press on quickly without studying.", "ko": "살피지 않고 빨리 나아간다."},
    "stage2_res1a": {
        "en": "Wisdom gained. You note the promises of God laid as stones — they will serve you on future crossings.",
        "ko": "지혜를 얻었습니다. 돌로 놓인 하나님의 약속들을 새겨둡니다 — 앞으로의 건넘에서 도움이 될 것입니다."
    },
    "stage2_res1b": {
        "en": "Haste costs you. You stumble again before reaching firm ground, bruising your side.",
        "ko": "서두름이 대가를 치릅니다. 단단한 땅에 닿기 전에 다시 걸려 넘어져 옆구리를 멍들입니다."
    },

    # ════════════ STAGE 3: Interpreter's House ════════════
    "stage3_title": {"en": "Chapter III — The Interpreter's House", "ko": "제3장 — 해석자의 집"},
    "stage3_desc": {
        "en": "Evangelist directs you to the house of the Interpreter, who will show you profitable things for your journey.",
        "ko": "전도자가 당신을 해석자의 집으로 안내합니다. 그는 여정에 유익한 것들을 보여줄 것입니다."
    },
    "stage3_narr1": {
        "en": "The Interpreter leads you through several rooms:\n  - A dusty parlor swept clean by the Gospel\n  - A man in an iron cage of despair\n  - A dreamer trembling before Judgment Day\n  Each vision is a warning and a promise.",
        "ko": "해석자가 여러 방을 안내합니다:\n  - 복음으로 청소된 먼지 가득한 거실\n  - 절망의 쇠 우리에 갇힌 사람\n  - 심판의 날 앞에서 떨고 있는 꿈꾸는 자\n  각 환상은 경고이자 약속입니다."
    },
    "stage3_choice1": {
        "en": "The Interpreter shows you a fire burning against a wall. A man secretly pours oil to keep it burning. 'This is Christ,' he says, 'maintaining the work of grace in your heart.' Will you ask for deeper explanation?",
        "ko": "해석자가 벽을 향해 타오르는 불을 보여줍니다. 한 사람이 몰래 기름을 부어 불을 유지합니다. '이것은 그리스도이십니다,' 그가 말합니다. '당신의 마음에서 은혜의 일을 유지하시는 분.' 더 깊은 설명을 구하겠습니까?"
    },
    "stage3_opt1a": {"en": "Yes — seek deeper wisdom from the Interpreter.", "ko": "예 — 해석자에게 더 깊은 지혜를 구한다."},
    "stage3_opt1b": {"en": "Thank him and move on quickly.", "ko": "감사하고 빨리 떠난다."},
    "stage3_res1a": {
        "en": "The Interpreter gives you a Scroll of Truth — a record of your calling, to be read daily and surrendered at the Celestial Gate.",
        "ko": "해석자가 진리의 두루마리를 줍니다 — 매일 읽고 천상의 문에서 바칠 소명의 기록."
    },
    "stage3_res1b": {
        "en": "You leave quickly, gaining little wisdom from the visions. The road ahead will be harder for it.",
        "ko": "빨리 떠납니다, 환상에서 지혜를 거의 얻지 못합니다. 앞길이 그만큼 더 험할 것입니다."
    },
    "stage3_rest1": {
        "en": "The Interpreter's servants bring you bread and wine and wash your feet. You rest in peace, restored for the journey.",
        "ko": "해석자의 종들이 떡과 포도주를 가져오고 발을 씻겨 줍니다. 여정을 위해 회복되어 평안히 쉽니다."
    },

    # ════════════ STAGE 4: The Cross & Palace Beautiful ════════════
    "stage4_title": {"en": "Chapter IV — The Cross & Palace Beautiful", "ko": "제4장 — 십자가와 아름다운 궁전"},
    "stage4_desc": {
        "en": "You climb a hill toward a wooden cross. As you reach it, your burden rolls off your back, tumbles into an empty tomb, and is seen no more.",
        "ko": "언덕 위 나무 십자가를 향해 오릅니다. 십자가에 이르자 짐이 등에서 굴러 떨어져 빈 무덤으로 들어가 다시는 보이지 않습니다."
    },
    "stage4_narr1": {
        "en": "Three Shining Ones appear:\n  One declares your sins forgiven.\n  One strips off your filthy rags and clothes you in new garments.\n  One marks your forehead with a seal and gives you a Roll.\n  You weep for joy — the burden is gone.",
        "ko": "세 빛나는 자가 나타납니다:\n  하나는 당신의 죄가 용서받았음을 선언합니다.\n  하나는 더러운 누더기를 벗겨 새 옷을 입혀줍니다.\n  하나는 이마에 인을 치고 두루마리를 줍니다.\n  당신은 기쁨으로 웁니다 — 짐이 사라졌습니다."
    },
    "stage4_choice1": {
        "en": "You reach Palace Beautiful, a great house on the highway. The gatekeeper Watchful asks: 'What is your lineage? Where are you going?' Will you give your full testimony?",
        "ko": "큰 길가의 아름다운 궁전에 이릅니다. 문지기 주의 씨가 묻습니다: '당신의 혈통은? 어디로 가십니까?' 완전한 간증을 하겠습니까?"
    },
    "stage4_opt1a": {"en": "Give full testimony and receive the Armor of God.", "ko": "완전한 간증을 하고 하나님의 전신갑주를 받는다."},
    "stage4_opt1b": {"en": "Give only a brief answer and pass quickly.", "ko": "짧게 답하고 빨리 통과한다."},
    "stage4_res1a": {
        "en": "The maidens — Discretion, Prudence, Piety, and Charity — welcome you. They arm you with the full Armor of God for the Valley ahead.",
        "ko": "처녀들 — 분별, 신중, 경건, 자선 — 이 당신을 맞이합니다. 앞에 놓인 골짜기를 위해 하나님의 전신갑주를 입혀줍니다."
    },
    "stage4_res1b": {
        "en": "You pass through quickly. The armor is not offered; you enter the valley less protected.",
        "ko": "빨리 통과합니다. 갑주는 주어지지 않고, 덜 보호된 채 골짜기에 들어섭니다."
    },
    "stage4_shop1": {
        "en": "Before leaving, the maidens offer you provisions for the journey. Purchase what you need.",
        "ko": "떠나기 전, 처녀들이 여정을 위한 양식을 제공합니다. 필요한 것을 구입하십시오."
    },

    # ════════════ STAGE 5: Apollyon ════════════
    "stage5_title": {"en": "Chapter V — Valley of Humiliation & Apollyon", "ko": "제5장 — 겸손의 골짜기와 아볼루온"},
    "stage5_desc": {
        "en": "You descend into the Valley of Humiliation. Here the foul fiend Apollyon straddles the path — half man, half beast, his eyes like flame — and claims you as his subject.",
        "ko": "겸손의 골짜기로 내려갑니다. 여기 흉측한 마귀 아볼루온이 길을 막아섭니다 — 반인반수, 불꽃 같은 눈 — 당신을 자기 신하라 주장합니다."
    },
    "stage5_narr1": {
        "en": "Apollyon roars: 'I am the king of this place! Where do you think you are going? Return to me — I will forgive all you have done.'\n  You answer: 'I have sworn allegiance to the King of kings. I cannot go back.'",
        "ko": "아볼루온이 포효합니다: '나는 이곳의 왕이다! 어디를 가려느냐? 돌아오라 — 네가 한 모든 일을 용서하겠다.'\n  당신이 대답합니다: '나는 왕중왕에게 충성을 맹세했습니다. 돌아갈 수 없습니다.'"
    },
    "stage5_check1": {
        "en": "Apollyon flings a flaming dart straight at your heart. Your faith is your shield. (Faith check)",
        "ko": "아볼루온이 불화살을 당신의 심장을 향해 던집니다. 믿음이 방패입니다. (믿음 판정)"
    },
    "stage5_pass1": {
        "en": "Your shield catches the dart. You stand firm, sword in hand. The battle begins with strength!",
        "ko": "방패가 화살을 막습니다. 검을 손에 쥐고 굳게 섭니다. 힘차게 전투가 시작됩니다!"
    },
    "stage5_fail1": {
        "en": "The dart grazes your side. You stumble, entering the battle already wounded.",
        "ko": "화살이 옆구리를 스칩니다. 이미 부상을 입은 채 전투에 들어섭니다."
    },
    "stage5_narr2": {
        "en": "Apollyon falls. A hand appears from among the trees bearing leaves from the Tree of Life — your wounds are healed.\n  'Thanks be to the King who giveth us the victory!'",
        "ko": "아볼루온이 쓰러집니다. 나무들 사이에서 생명나무 잎사귀를 든 손이 나타납니다 — 상처가 치유됩니다.\n  '우리에게 승리를 주시는 왕에게 감사를!'"
    },

    # ════════════ STAGE 6: Valley of the Shadow of Death ════════════
    "stage6_title": {"en": "Chapter VI — Valley of the Shadow of Death", "ko": "제6장 — 사망의 그늘 골짜기"},
    "stage6_desc": {
        "en": "Beyond Apollyon lies an even darker trial — the Valley of the Shadow of Death. On one side a ditch, on the other a quag. Hobgoblins, satyrs, and dragons crowd the darkness.",
        "ko": "아볼루온 너머에 더 어두운 시련이 있습니다 — 사망의 그늘 골짜기. 한쪽엔 도랑, 다른 쪽엔 수렁. 어둠 속에 도깨비, 반인수, 용들이 가득합니다."
    },
    "stage6_narr1": {
        "en": "Two men flee back toward you, warning: 'Turn back! The valley is full of confusion!' \n  But there is no other road to the Celestial City. You grip your sword and walk on.",
        "ko": "두 사람이 당신을 향해 달려옵니다, 경고합니다: '돌아가라! 골짜기가 혼란으로 가득하다!' \n  그러나 천상의 도성으로 가는 다른 길은 없습니다. 검을 쥐고 걸어갑니다."
    },
    "stage6_choice1": {
        "en": "A voice in the darkness whispers blasphemous thoughts. You realize later it was a demon beside you, not your own mind. How do you respond?",
        "ko": "어둠 속 목소리가 불경한 생각을 속삭입니다. 나중에야 그것이 당신 자신의 마음이 아닌 옆에 있는 악마였음을 깨닫습니다. 어떻게 반응합니까?"
    },
    "stage6_opt1a": {"en": "Pray aloud and recite scripture.", "ko": "소리 내어 기도하고 성경을 암송한다."},
    "stage6_opt1b": {"en": "Try to reason with the voice.", "ko": "목소리와 이성적으로 대화하려 한다."},
    "stage6_res1a": {
        "en": "The fiend flees at the Word. Dawn breaks and you see the path clearly — strewn with traps, but now visible.",
        "ko": "말씀에 악마가 달아납니다. 날이 밝아 길이 선명하게 보입니다 — 함정이 널려 있지만 이제 보입니다."
    },
    "stage6_res1b": {
        "en": "The voice multiplies and grows louder. You struggle through the darkness, exhausted and confused.",
        "ko": "목소리가 배가되어 더 커집니다. 지치고 혼란스러운 채로 어둠 속을 헤쳐 나갑니다."
    },

    # ════════════ STAGE 7: Vanity Fair ════════════
    "stage7_title": {"en": "Chapter VII — Vanity Fair", "ko": "제7장 — 허영의 시장"},
    "stage7_desc": {
        "en": "The road runs directly through the town of Vanity, where a year-round fair is held — selling houses, honors, preferments, titles, countries, lusts, pleasures, and delights of all sorts.",
        "ko": "길이 허영 마을을 곧바로 통과합니다, 연중 장이 열리는 곳 — 집, 명예, 특권, 칭호, 나라, 욕망, 온갖 쾌락과 기쁨이 팔립니다."
    },
    "stage7_narr1": {
        "en": "The merchants are outraged by your clothing and speech — you buy nothing, you speak the language of Canaan, and you stop your ears at their offers.",
        "ko": "상인들이 당신의 옷과 말에 분개합니다 — 당신은 아무것도 사지 않고, 가나안 언어로 말하며, 그들의 제안에 귀를 막습니다."
    },
    "stage7_choice1": {
        "en": "They drag you before the judge for 'disturbing the fair.' Your companion Faithful stands firm and is martyred. How do you respond at trial?",
        "ko": "그들이 '시장을 어지럽혔다'는 이유로 당신을 판사 앞에 끌고 갑니다. 동행 신실 씨는 굳건히 서다가 순교합니다. 재판에서 어떻게 답하겠습니까?"
    },
    "stage7_opt1a": {"en": "Speak truth boldly and accept the consequences.", "ko": "담대하게 진실을 말하고 결과를 받아들인다."},
    "stage7_opt1b": {"en": "Stay silent and try to blend in.", "ko": "침묵하며 섞여들려 한다."},
    "stage7_res1a": {
        "en": "You are beaten and caged, but a new companion — Hopeful — rises from the crowd, inspired by Faithful's death. He joins your pilgrimage.",
        "ko": "당신은 구타당하고 우리에 갇히지만, 새 동행 — 소망 씨 — 이 신실 씨의 죽음에 감동받아 군중에서 일어납니다. 그가 순례에 합류합니다."
    },
    "stage7_res1b": {
        "en": "Your silence costs you faith. You escape the cage sooner, but without the companion Hopeful — and with a heavier conscience.",
        "ko": "침묵이 믿음의 대가를 치릅니다. 우리에서 더 빨리 탈출하지만, 소망 씨라는 동행도 없이 — 더 무거운 양심을 지닌 채."
    },
    "stage7_narr2": {
        "en": "You escape the fair in the night. Hopeful walks beside you now.\n  'I am glad I came this way,' he says. 'I might have died in Vanity.'",
        "ko": "밤에 시장을 탈출합니다. 소망 씨가 이제 당신 곁을 걷습니다.\n  '이 길로 온 것이 기쁩니다,' 그가 말합니다. '허영에서 죽을 뻔했습니다.'"
    },

    # ════════════ STAGE 8: Doubting Castle ════════════
    "stage8_title": {"en": "Chapter VIII — Doubting Castle", "ko": "제8장 — 의심의 성"},
    "stage8_desc": {
        "en": "You leave the highway, take a shortcut through the grounds of Giant Despair, and are captured. Giant Despair throws you into a dark dungeon with nothing but bread and water.",
        "ko": "큰 길을 벗어나 절망 거인의 영지를 통과하는 지름길을 택하다가 붙잡힙니다. 절망 거인이 당신을 빵과 물만 있는 어두운 지하 감옥에 던져 넣습니다."
    },
    "stage8_narr1": {
        "en": "Giant Despair beats you without mercy. His wife Diffidence counsels him to urge you to destroy yourselves.\n  'You will never get out,' he hisses. 'Your King has abandoned you.'",
        "ko": "절망 거인이 무자비하게 당신을 두들겨 팁니다. 아내 불신 씨가 스스로를 죽이도록 촉구하라고 조언합니다.\n  '너는 결코 나가지 못할 것이다,' 그가 속삭입니다. '네 왕은 너를 버렸다.'"
    },
    "stage8_check1": {
        "en": "At midnight you remember: 'I have a Key called Promise, given at the Palace Beautiful. Does it fit this dungeon?' (Wisdom check)",
        "ko": "자정에 당신은 기억합니다: '아름다운 궁전에서 받은 약속이라는 열쇠가 있다. 이 지하 감옥 문에 맞을까?' (지혜 판정)"
    },
    "stage8_pass1": {
        "en": "The Key of Promise opens every lock. You and Hopeful escape into the morning air, vowing never to leave the King's highway again.",
        "ko": "약속의 열쇠가 모든 자물쇠를 엽니다. 당신과 소망 씨는 아침 공기 속으로 탈출하며, 다시는 왕의 큰 길을 벗어나지 않겠다고 맹세합니다."
    },
    "stage8_fail1": {
        "en": "You forget the Key and must fight your way out the hard way. Giant Despair confronts you at the gate.",
        "ko": "열쇠를 잊고 힘겹게 싸워 나가야 합니다. 절망 거인이 문에서 당신을 막아섭니다."
    },

    # ════════════ STAGE 9: Delectable Mountains ════════════
    "stage9_title": {"en": "Chapter IX — The Delectable Mountains", "ko": "제9장 — 즐거운 산들"},
    "stage9_desc": {
        "en": "After the dungeon, the road climbs into sunlit mountains — Immanuel's Land, the Delectable Mountains. Here shepherds named Knowledge, Experience, Watchful, and Sincere tend their flocks.",
        "ko": "지하 감옥 후 길이 햇빛 가득한 산으로 오릅니다 — 임마누엘의 땅, 즐거운 산들. 여기서 지식, 경험, 주의, 진실이라는 목자들이 양 떼를 돌봅니다."
    },
    "stage9_narr1": {
        "en": "The shepherds show you the Celestial City through a perspective glass — glorious but yet far off.\n  They also show you the Hill of Error, By-path Meadow, and the Door in the side of the hill leading to Hell.\n  'These are warnings for all who forget the way,' they say.",
        "ko": "목자들이 망원경으로 천상의 도성을 보여줍니다 — 영광스럽지만 아직 멀리 있습니다.\n  또한 오류의 산, 곁길 초원, 지옥으로 이어지는 산 옆 문을 보여줍니다.\n  '이것들은 길을 잊은 모든 이에 대한 경고입니다,' 그들이 말합니다."
    },
    "stage9_rest1": {
        "en": "The shepherds invite you to rest on the mountains. Cool springs, green pastures, and fellowship restore your strength for the final leg.",
        "ko": "목자들이 산에서 쉬도록 초대합니다. 시원한 샘, 푸른 초장, 교제가 마지막 여정을 위해 힘을 회복시킵니다."
    },
    "stage9_shop1": {
        "en": "One shepherd opens a storehouse of provisions. 'Take what you need for the road ahead — the River is not far now.'",
        "ko": "한 목자가 양식 창고를 엽니다. '앞길을 위해 필요한 것을 가져가시오 — 강이 이제 멀지 않습니다.'"
    },
    "stage9_choice1": {
        "en": "A young man named Ignorance walks cheerfully behind you. He insists his heart is good and he needs no Cross or Gate. Will you reason with him?",
        "ko": "무지라는 젊은이가 당신 뒤에서 즐겁게 걸어옵니다. 그는 자기 마음이 선하며 십자가나 문이 필요 없다고 주장합니다. 그와 이야기를 나누겠습니까?"
    },
    "stage9_opt1a": {"en": "Reason with Ignorance patiently from scripture.", "ko": "인내하며 성경으로 무지 씨와 이야기한다."},
    "stage9_opt1b": {"en": "Leave him — he won't listen anyway.", "ko": "그냥 두라 — 어차피 듣지 않을 것이다."},
    "stage9_res1a": {
        "en": "Ignorance is not persuaded but you earn wisdom in the exchange. Hopeful marvels at the grace that distinguishes you from him.",
        "ko": "무지 씨는 납득하지 않지만 당신은 대화에서 지혜를 얻습니다. 소망 씨는 당신과 그를 구분하는 은혜에 경탄합니다."
    },
    "stage9_res1b": {
        "en": "You press on. Ignorance follows at a distance, confident in himself — unaware of what awaits him at the Gate.",
        "ko": "계속 나아갑니다. 무지 씨가 자신감 있게 거리를 두고 따라옵니다 — 문에서 무엇이 기다리는지 모르고."
    },

    # ════════════ STAGE 10: River of Death ════════════
    "stage10_title": {"en": "Chapter X — The River of Death & The Celestial City", "ko": "제10장 — 죽음의 강과 천상의 도성"},
    "stage10_desc": {
        "en": "You come at last to the River of Death. There is no bridge. Every pilgrim must pass through the water — deep or shallow, according to their faith.",
        "ko": "마침내 죽음의 강에 이릅니다. 다리가 없습니다. 모든 순례자는 물을 건너야 합니다 — 믿음에 따라 깊거나 얕게."
    },
    "stage10_narr1": {
        "en": "Two Shining Ones wait on the far bank.\n  Hopeful cries: 'I can feel the bottom! Be of good cheer — Jesus Christ maketh thee whole!'\n  You step into the cold water. The current is strong.",
        "ko": "두 빛나는 자가 맞은편 강둑에서 기다립니다.\n  소망 씨가 외칩니다: '바닥이 느껴집니다! 기운을 내세요 — 예수 그리스도께서 당신을 온전하게 하십니다!'\n  차가운 물 속으로 발을 딛습니다. 물살이 강합니다."
    },
    "stage10_check1": {
        "en": "The River rises to your neck. Terrors of judgment flood your mind. Only faith can carry you through. (Faith check)",
        "ko": "강이 목까지 찹니다. 심판의 두려움이 마음에 가득합니다. 오직 믿음만이 당신을 건너게 할 수 있습니다. (믿음 판정)"
    },
    "stage10_pass1": {
        "en": "The River grows shallow. You see the Gate, you hear the bells — and your face lights up with the glory of the Celestial City.",
        "ko": "강이 얕아집니다. 문이 보이고, 종소리가 들립니다 — 당신의 얼굴이 천상의 도성의 영광으로 빛납니다."
    },
    "stage10_fail1": {
        "en": "Darkness covers you. You cry out — 'I sink in deep waters! The waves go over me!' The River of Death tests you to the uttermost.",
        "ko": "어둠이 당신을 덮습니다. 외칩니다 — '깊은 물에 빠졌습니다! 파도가 저를 덮습니다!' 죽음의 강이 당신을 끝까지 시험합니다."
    },
    "stage10_narr2": {
        "en": "You emerge from the water. The Shining Ones take your hands.\n  The gates of the Celestial City — blazing like the sun — swing open.\n  Trumpets sound: 'Enter ye into the joy of your Lord.'\n\n  Behind you, you catch a glimpse of Ignorance arriving alone at the gate — without a certificate. A door opens in the hill, and he is taken away.",
        "ko": "물에서 나옵니다. 빛나는 자들이 손을 잡습니다.\n  천상의 도성 문들이 — 태양처럼 타오르며 — 활짝 열립니다.\n  나팔 소리: '주인의 즐거움에 들어오라.'\n\n  뒤를 돌아보니, 무지 씨가 혼자 문에 도착하는 것이 보입니다 — 증명서도 없이. 산 옆 문이 열리고 그는 끌려갑니다."
    },
}

LANG.update(STAGE_TEXT)
