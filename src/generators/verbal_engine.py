import json
import random
from pathlib import Path
from typing import Dict, Any, List, Tuple

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

ALPHABET_26 = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
VOWELS = {"A", "E", "I", "O", "U"}

WORD_LENGTH_BANK: Dict[int, List[Tuple[str, str, str]]] = {
    2: [
        ("A _", "AT", "Préposition 'à / chez'"),
        ("I _", "IN", "Préposition 'dans'"),
        ("O _", "ON", "Préposition 'sur'"),
        ("U _", "UP", "Adverbe 'en haut'"),
        ("G _", "GO", "Verbe 'aller'"),
        ("M _", "MY", "Adjectif 'mon / ma'"),
        ("W _", "WE", "Pronom 'nous'"),
        ("H _", "HE", "Pronom 'il'"),
    ],
    3: [
        ("C _ T", "CAT", "Animal : le chat"),
        ("D _ G", "DOG", "Animal : le chien"),
        ("S _ N", "SUN", "Astre : le soleil"),
        ("P _ N", "PEN", "Objet : le stylo"),
        ("B _ X", "BOX", "Objet : la boîte"),
        ("H _ T", "HAT", "Vêtement : le chapeau"),
        ("C _ P", "CUP", "Objet : la tasse"),
        ("B _ D", "BED", "Meuble : le lit"),
    ],
    4: [
        ("B _ _ K", "BOOK", "Objet : le livre"),
        ("F _ _ H", "FISH", "Animal : le poisson"),
        ("S _ _ R", "STAR", "Astre : l'étoile"),
        ("T _ _ E", "TREE", "Nature : l'arbre"),
        ("M _ _ N", "MOON", "Astre : la lune"),
        ("B _ _ D", "BIRD", "Animal : l'oiseau"),
        ("D _ _ R", "DOOR", "Maison : la porte"),
        ("M _ _ K", "MILK", "Boisson : le lait"),
    ],
    5: [
        ("A P _ L E", "APPLE", "Fruit : la pomme"),
        ("T R _ I N", "TRAIN", "Transport : le train"),
        ("H O _ S E", "HOUSE", "Lieu : la maison"),
        ("C H _ I R", "CHAIR", "Meuble : la chaise"),
        ("W A _ E R", "WATER", "Boisson : l'eau"),
        ("S H _ E P", "SHEEP", "Animal : le mouton"),
        ("T I _ E R", "TIGER", "Animal : le tigre"),
        ("B R _ A D", "BREAD", "Aliment : le pain"),
    ],
}

DIGRAPH_BANK: List[Tuple[str, str, str, str]] = [
    ("ch", "begin", "__air  (seat / chaise)", "chair"),
    ("ch", "begin", "__ild  (young person / enfant)", "child"),
    ("ch", "end", "wat__  (clock on wrist / montre)", "watch"),
    ("ch", "end", "lun__  (midday meal / déjeuner)", "lunch"),
    ("fr", "begin", "__og  (green amphibian / grenouille)", "frog"),
    ("fr", "begin", "__uit  (apple or mango / fruit)", "fruit"),
    ("gr", "begin", "__ass  (green lawn / herbe)", "grass"),
    ("gr", "begin", "__een  (color of leaves / vert)", "green"),
    ("tr", "begin", "__ee  (tall plant / arbre)", "tree"),
    ("tr", "begin", "__ain  (railway transport / train)", "train"),
    ("sh", "begin", "__ip  (large boat / navire)", "ship"),
    ("sh", "begin", "__eep  (wool animal / mouton)", "sheep"),
    ("sh", "end", "fi__  (swims in water / poisson)", "fish"),
    ("sh", "end", "di__  (plate or bowl / plat)", "dish"),
    ("ck", "end", "du__  (water bird / canard)", "duck"),
    ("ck", "end", "clo__  (tells time / horloge)", "clock"),
    ("ck", "end", "bla__  (dark color / noir)", "black"),
    ("ck", "end", "boo__  (pages to read / livre)", "book"),
]

ANIMAL_HOMES: List[Tuple[str, str, str]] = [
    ("Dog (Chien)", "Kennel", "La niche du chien"),
    ("Bird (Oiseau)", "Nest", "Le nid de l'oiseau"),
    ("Lion (Lion)", "Den", "La tanière du lion"),
    ("Bee (Abeille)", "Hive", "La ruche des abeilles"),
    ("Horse (Cheval)", "Stable", "L'écurie du cheval"),
    ("Cow (Vache)", "Shed / Barn", "L'étable de la vache"),
    ("Pig (Cochon)", "Sty", "La porcherie du cochon"),
    ("Rabbit (Lapin)", "Burrow / Hutch", "Le terrier / clapier"),
    ("Spider (Araignée)", "Web", "La toile d'araignée"),
    ("Fish (Poisson)", "Water / Pond", "L'eau / l'étang"),
    ("Hen (Poule)", "Coop", "Le poulailler"),
    ("Sheep (Mouton)", "Fold / Pen", "La bergerie"),
]

ANIMAL_GENDERS: List[Tuple[str, str, str]] = [
    ("Lion (Lion)", "Lioness", "Féminin de Lion (Lionne)"),
    ("Bull (Taureau)", "Cow", "Féminin de Taureau (Vache)"),
    ("Cock / Rooster (Coq)", "Hen", "Féminin de Coq (Poule)"),
    ("Ram (Bélier)", "Ewe", "Féminin de Bélier (Brebis)"),
    ("Stallion (Étalon)", "Mare", "Féminin d'Étalon (Jument)"),
    ("Tiger (Tigre)", "Tigress", "Féminin de Tigre (Tigresse)"),
    ("Drake (Canard)", "Duck", "Féminin de Canard (Cane)"),
    ("Billy goat (Bouc)", "Nanny goat", "Féminin de Bouc (Chèvre)"),
    ("Boar (Verrat)", "Sow", "Féminin de Verrat (Truie)"),
    ("Dog (Chien)", "Bitch", "Féminin de Chien (Chienne)"),
    ("Peacock (Paon)", "Peahen", "Féminin de Paon (Paonne)"),
    ("Fox (Renard)", "Vixen", "Féminin de Renard (Renarde)"),
]

WORD_SORT_BANK: List[List[str]] = [
    ["DOG", "ANT", "CAT", "BALL"],
    ["FISH", "EGG", "GOAT", "DUCK"],
    ["LION", "KITE", "HOUSE", "JAM"],
    ["NEST", "QUEEN", "MOON", "ORANGE"],
    ["STAR", "RAIN", "TREE", "UMBRELLA"],
    ["ZEBRA", "VAN", "WATER", "YAM"],
    ["APPLE", "BOOK", "CHAIR", "DESK"],
    ["FROG", "GRASS", "HAND", "INK"],
    ["MILK", "LAMP", "PEN", "NOSE"],
    ["SHIP", "TIGER", "ROPE", "UNCLE"],
]


def load_verbal_data(grade: int) -> Dict[str, Any]:
    if grade not in (1, 2, 3, 4, 5):
        raise ValueError(f"Invalid grade {grade}. Must be 1 to 5.")
    file_path = DATA_DIR / f"primary_{grade}_verbal.json"
    if not file_path.exists():
        raise FileNotFoundError(f"Missing dataset for Primary {grade}: {file_path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def generate_verbal_unit(grade: int, unit_number: int) -> Dict[str, Any]:
    if grade not in (1, 2, 3, 4, 5):
        raise ValueError(f"Invalid grade {grade}. Must be 1 to 5.")

    rng = random.Random(grade * 20000 + unit_number)

    modes = [
        "alphabet_26",
        "vowels_consonants",
        "words_2_to_5",
        "digraphs_ch_sh_ck",
        "alphabetical_order",
        "animal_homes",
        "animal_genders",
        "word_wheel",
        "digraph_grid",
    ]
    mode = modes[(unit_number - 1) % len(modes)]

    # 1. THE 26 LETTERS (A-Z) & ALPHABETICAL SEQUENCE
    if mode == "alphabet_26":
        questions = []
        for q_idx in range(1, 5):
            start = rng.randint(0, 20)
            chunk = ALPHABET_26[start:start + 5]
            hide = rng.randint(1, 3)
            ans = chunk[hide]
            shown = ["[    ]" if i == hide else ch for i, ch in enumerate(chunk)]
            questions.append({
                "q_num": q_idx,
                "prompt": f"{'   '.join(shown)}     (Letter #{start + hide + 1} of 26)",
                "fr_note": "Complétez la lettre manquante dans l'ordre alphabétique (A–Z).",
                "answer": ans,
            })
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "The 26 Alphabet Letters (A–Z)",
            "title_fr": "Les 26 lettres de l'alphabet (A–Z)",
            "en_instruction": "There are 26 letters in the English alphabet (A to Z). Fill in each missing letter.",
            "fr_instruction": "L'alphabet compte 26 lettres (de A à Z). Complétez chaque lettre manquante.",
            "parent_guide_fr": "Astuce parent : Récitez les 26 lettres : A B C D E F G H I J K L M N O P Q R S T U V W X Y Z.",
            "sample_text": "A   B   [ C ]   D   E   (26 letters total / 26 lettres au total)",
            "questions": questions,
        }

    # 2. VOWELS & CONSONANTS
    if mode == "vowels_consonants":
        word_pool = ["APPLE", "BANANA", "ORANGE", "SCHOOL", "PENCIL", "RABBIT", "TIGER", "MONKEY", "GARDEN", "WINDOW"]
        chosen = rng.sample(word_pool, 4)
        questions = []
        for q_idx, word in enumerate(chosen, start=1):
            v_list = [ch for ch in word if ch in VOWELS]
            c_list = [ch for ch in word if ch not in VOWELS]
            if q_idx % 2 == 1:
                prompt = f"Word :  {word}   --->   Vowels / Voyelles = [        ]   (Count : ___)"
                ans = f"{','.join(v_list)} ({len(v_list)})"
                note = "Relevez les voyelles (A, E, I, O, U) dans ce mot."
            else:
                prompt = f"Word :  {word}   --->   Consonants / Consonnes = [            ]   (Count : ___)"
                ans = f"{','.join(c_list)} ({len(c_list)})"
                note = "Relevez les consonnes (les 21 autres lettres) dans ce mot."
            questions.append({
                "q_num": q_idx,
                "prompt": prompt,
                "fr_note": note,
                "answer": ans,
            })
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "Vowels & Consonants (5 + 21 = 26)",
            "title_fr": "Voyelles et consonnes (5 + 21 = 26)",
            "en_instruction": "Identify the vowels (A, E, I, O, U) and consonants in each word.",
            "fr_instruction": "Identifiez les voyelles (A, E, I, O, U) et les consonnes dans chaque mot.",
            "parent_guide_fr": "Astuce parent : Sur les 26 lettres, il y a 5 voyelles (A, E, I, O, U) et 21 consonnes.",
            "sample_text": "CAT  --->  Vowel: A (1)  |  Consonants: C, T (2)",
            "questions": questions,
        }

    # 3. 2-LETTER TO 5-LETTER WORDS
    if mode == "words_2_to_5":
        questions = []
        for idx, length in enumerate([2, 3, 4, 5], start=1):
            clue, full_word, fr_hint = rng.choice(WORD_LENGTH_BANK[length])
            questions.append({
                "q_num": idx,
                "prompt": f"({length}-letter word)   {clue}   --->   [            ]",
                "fr_note": f"Mot de {length} lettres — {fr_hint}",
                "answer": full_word,
            })
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "2-Letter to 5-Letter Word Builder",
            "title_fr": "Construction de mots (2 à 5 lettres)",
            "en_instruction": "Complete each word from 2 letters up to 5 letters.",
            "fr_instruction": "Complétez chaque mot de 2 lettres jusqu'à 5 lettres.",
            "parent_guide_fr": "Astuce parent : Progressez étape par étape : 2 lettres (IN), 3 lettres (CAT), 4 lettres (BOOK), 5 lettres (APPLE).",
            "sample_text": "2: ON  |  3: SUN  |  4: STAR  |  5: TRAIN",
            "questions": questions,
        }

    # 4. WORDS BEGINNING & ENDING WITH CH, FR, GR, TR, SH, CK
    if mode == "digraphs_ch_sh_ck":
        chosen_digraphs = rng.sample(DIGRAPH_BANK, 4)
        questions = []
        for q_idx, (sound, pos, clue, full_word) in enumerate(chosen_digraphs, start=1):
            pos_label = "Begins with / Commence par" if pos == "begin" else "Ends with / Se termine par"
            questions.append({
                "q_num": q_idx,
                "prompt": f"Choose (ch, fr, gr, tr, sh, ck) :   {clue}   --->   [            ]",
                "fr_note": f"{pos_label} '{sound}'",
                "answer": full_word,
            })
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "Sounds: ch, fr, gr, tr, sh, ck",
            "title_fr": "Sons au début et à la fin : ch, fr, gr, tr, sh, ck",
            "en_instruction": "Complete the words that begin or end with ch, fr, gr, tr, sh, or ck.",
            "fr_instruction": "Complétez les mots qui commencent ou finissent par ch, fr, gr, tr, sh ou ck.",
            "parent_guide_fr": "Astuce parent : Début : chair, frog, grass, tree, ship. Fin : watch, fish, duck.",
            "sample_text": "__og -> frog (begin)   |   du__ -> duck (end)",
            "questions": questions,
        }

    # 5. REARRANGING WORDS IN ALPHABETICAL ORDER
    if mode == "alphabetical_order":
        chosen_sets = rng.sample(WORD_SORT_BANK, 4)
        questions = []
        for q_idx, words in enumerate(chosen_sets, start=1):
            sorted_words = sorted(words)
            questions.append({
                "q_num": q_idx,
                "prompt": f"{' ,  '.join(words)}   --->   ______, ______, ______, ______",
                "fr_note": "Classez ces 4 mots selon leur première lettre de A à Z.",
                "answer": ", ".join(sorted_words),
            })
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "Alphabetical Order of Words",
            "title_fr": "Ranger les mots par ordre alphabétique",
            "en_instruction": "Rearrange each group of words in alphabetical order (A to Z).",
            "fr_instruction": "Rangez chaque groupe de mots dans l'ordre alphabétique (de A à Z).",
            "parent_guide_fr": "Astuce parent : Regardez la première lettre de chaque mot et suivez l'ordre A–Z.",
            "sample_text": "CAT, APPLE, BALL  --->  APPLE, BALL, CAT",
            "questions": questions,
        }

    # 6. WHERE ANIMALS LIVE (ANIMAL HOMES)
    if mode == "animal_homes":
        chosen_homes = rng.sample(ANIMAL_HOMES, 4)
        questions = []
        for q_idx, (animal, home, fr_hint) in enumerate(chosen_homes, start=1):
            questions.append({
                "q_num": q_idx,
                "prompt": f"Where does a {animal} live?   --->   [                ]",
                "fr_note": f"Habitat de l'animal ({fr_hint})",
                "answer": home,
            })
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "Where Animals Live (Homes)",
            "title_fr": "Où vivent les animaux (Habitats)",
            "en_instruction": "Write the correct home where each animal lives.",
            "fr_instruction": "Écrivez le nom de l'abri où vit chaque animal.",
            "parent_guide_fr": "Astuce parent : Dog -> Kennel (niche), Bird -> Nest (nid), Lion -> Den (tanière), Bee -> Hive (ruche).",
            "sample_text": "A Bird lives in a [ Nest ]   |   A Bee lives in a [ Hive ]",
            "questions": questions,
        }

    # 7. MALE & FEMALE ANIMALS
    if mode == "animal_genders":
        chosen_genders = rng.sample(ANIMAL_GENDERS, 4)
    questions = []
    for q_idx, (male, female, fr_hint) in enumerate(chosen_genders, start=1):
            questions.append({
                "q_num": q_idx,
                "prompt": f"Male :  {male}     --->     Female :   [                ]",
                "fr_note": fr_hint,
                "answer": female,
            })
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "Male & Female Animals",
            "title_fr": "Animaux mâles et femelles",
            "en_instruction": "Write the matching female name for each male animal.",
            "fr_instruction": "Écrivez le nom de la femelle correspondant à chaque animal mâle.",
            "parent_guide_fr": "Astuce parent : Lion -> Lioness, Bull -> Cow, Cock -> Hen, Ram -> Ewe.",
            "sample_text": "Male: Lion  --->  Female: [ Lioness ]",
            "questions": questions,
        }

    # 8. 8-SPOKE LETTER WHEELS (2-TO-5 LETTER WORD BUILDING)
    if mode == "word_wheel":
        wheel_samples = [
            {"center": "A", "outer": ["C", "T", "M", "N", "P", "R", "S", "B"], "words": ["AT", "CAT", "MAT", "MAN", "PAN", "STAR"]},
            {"center": "E", "outer": ["P", "N", "T", "H", "B", "D", "R", "S"], "words": ["PEN", "TEN", "HEN", "BED", "RED", "REST"]},
            {"center": "O", "outer": ["D", "G", "P", "T", "B", "K", "S", "N"], "words": ["ON", "DOG", "POT", "BOOK", "STOP", "SPOT"]},
        ]
        sw = wheel_samples[(unit_number + grade) % len(wheel_samples)]
        questions = []
        for q_idx in range(1, 4):
            qw = wheel_samples[(unit_number + grade + q_idx) % len(wheel_samples)]
            questions.append({
                "q_num": q_idx,
                "wheel": qw,
                "fr_note": f"Formez 6 mots (2 à 5 lettres) avec la lettre centrale '{qw['center']}'.",
                "answer": ", ".join(qw["words"]),
            })
        return {
            "track": "verbal",
            "visual_mode": "word_wheel",
            "unit_number": unit_number,
            "title_en": "Letter Wheel Word Building",
            "title_fr": "Roue des lettres (mots de 2 à 5 lettres)",
            "en_instruction": "Use the center letter and outer letters to form 6 words.",
            "fr_instruction": "Utilisez la lettre centrale et les lettres autour pour former 6 mots.",
            "parent_guide_fr": "Astuce parent : Chaque mot doit contenir la lettre du milieu (ex. AT, CAT, STAR).",
            "sample_wheel": sw,
            "questions": questions,
        }

    # 9. 3x3 DIGRAPH SOUND GRIDS (ch, fr, gr, tr, sh, ck)
    grid_samples = [
        {"digraph": "ch", "letters": ["a", "t", "i", "n", "o", "p", "e", "s"], "words": ["chat", "chin", "chop", "chest", "rich", "much"]},
        {"digraph": "sh", "letters": ["i", "p", "o", "t", "u", "d", "f", "e"], "words": ["ship", "shop", "shut", "shed", "fish", "dish"]},
        {"digraph": "fr", "letters": ["o", "g", "y", "e", "t", "a", "m", "i"], "words": ["frog", "fry", "fret", "from", "free", "fresh"]},
        {"digraph": "gr", "letters": ["a", "b", "i", "n", "o", "w", "e", "s"], "words": ["grab", "grin", "grow", "grey", "grass", "green"]},
        {"digraph": "tr", "letters": ["a", "p", "i", "n", "o", "t", "e", "e"], "words": ["trap", "trip", "trot", "tree", "train", "trim"]},
        {"digraph": "ck", "letters": ["d", "u", "b", "a", "l", "o", "s", "i"], "words": ["duck", "back", "lock", "sock", "sick", "kick"]},
    ]
    sg = grid_samples[(unit_number + grade) % len(grid_samples)]
    questions = []
    for q_idx in range(1, 4):
        qg = grid_samples[(unit_number + grade + q_idx) % len(grid_samples)]
        questions.append({
            "q_num": q_idx,
            "grid": qg,
            "fr_note": f"Formez 6 mots commençant ou finissant par '{qg['digraph']}'.",
            "answer": ", ".join(qg["words"]),
        })
    return {
        "track": "verbal",
        "visual_mode": "digraph_grid",
        "unit_number": unit_number,
        "title_en": "Digraph Sound Grids (ch, fr, gr, tr, sh, ck)",
        "title_fr": "Grilles de sons (ch, fr, gr, tr, sh, ck)",
        "en_instruction": "Combine the center sound with the surrounding letters to write 6 words.",
        "fr_instruction": "Combinez le son central avec les lettres autour pour écrire 6 mots.",
        "parent_guide_fr": "Astuce parent : Le son du milieu peut se placer au début (frog, tree) ou à la fin (duck, fish).",
        "sample_grid": sg,
        "questions": questions,
    }
