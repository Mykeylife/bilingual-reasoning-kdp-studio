import json
import random
from pathlib import Path
from typing import Dict, Any

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

WORD_WHEELS = [
    {"center": "F", "outer": ["E", "N", "T", "A", "M", "D", "U", "N"], "words": ["FAT", "FATE", "FADE", "FUN", "FAME", "FEND"], "fr": "Construisez 6 mots contenant la lettre centrale F."},
    {"center": "S", "outer": ["Y", "E", "T", "A", "N", "D", "K", "U"], "words": ["SUN", "SET", "SEND", "SAD", "SAY", "SAT"], "fr": "Construisez 6 mots contenant la lettre centrale S."},
    {"center": "P", "outer": ["T", "I", "L", "E", "A", "R", "O", "N"], "words": ["POT", "PAN", "PIT", "PIN", "PAIL", "PAT"], "fr": "Construisez 6 mots contenant la lettre centrale P."},
    {"center": "J", "outer": ["S", "U", "G", "A", "T", "I", "M", "P"], "words": ["JUG", "JUST", "JUMP", "JAM", "JIM", "JIP"], "fr": "Construisez 6 mots contenant la lettre centrale J."},
    {"center": "K", "outer": ["G", "I", "T", "E", "P", "A", "N", "D"], "words": ["KIND", "KITE", "KID", "KIT", "KIN", "KATE"], "fr": "Construisez 6 mots contenant la lettre centrale K."},
]

DIGRAPH_GRIDS = [
    {"digraph": "ch", "letters": ["t", "a", "i", "e", "r", "n", "k", "l"], "words": ["chair", "chalk", "chain", "chat", "chin", "char"], "fr": "Formez 6 mots avec le son 'ch'."},
    {"digraph": "th", "letters": ["k", "i", "s", "n", "r", "y", "e", "t"], "words": ["this", "the", "they", "thirty", "then", "thirsty"], "fr": "Formez 6 mots avec le son 'th'."},
    {"digraph": "wh", "letters": ["p", "a", "t", "h", "i", "c", "o", "e"], "words": ["what", "who", "whip", "which", "white", "whoa"], "fr": "Formez 6 mots avec le son 'wh'."},
    {"digraph": "sh", "letters": ["a", "i", "r", "e", "t", "n", "p", "o"], "words": ["short", "she", "shoe", "shot", "shop", "shirt"], "fr": "Formez 6 mots avec le son 'sh'."},
]

RHYMING_PAIRS = [
    {"p1": "bind, hind", "p2": "bare, hare", "q": "but", "ans": "hut", "fr": "Changez la première lettre comme dans les deux premiers exemples."},
    {"p1": "bat, bet", "p2": "sat, set", "q": "mat", "ans": "met", "fr": "Remplacez la voyelle 'a' par 'e'."},
    {"p1": "hit, hat", "p2": "sit, sat", "q": "pit", "ans": "pat", "fr": "Remplacez la voyelle 'i' par 'a'."},
    {"p1": "dig, dog", "p2": "fig, fog", "q": "big", "ans": "bog", "fr": "Remplacez la voyelle 'i' par 'o'."},
    {"p1": "pen, pan", "p2": "men, man", "q": "fen", "ans": "fan", "fr": "Remplacez la voyelle 'e' par 'a'."},
    {"p1": "pit, pot", "p2": "lit, lot", "q": "hit", "ans": "hot", "fr": "Remplacez la voyelle 'i' par 'o'."},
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
    data = load_verbal_data(grade)
    modes = ["word_wheel", "digraph_grid", "rhyming_pairs", "analogies", "odd_one_out", "anagrams"]
    mode = modes[unit_number % len(modes)]

    if mode == "word_wheel":
        sample = WORD_WHEELS[0]
        selected = random.sample(WORD_WHEELS[1:], k=3)
        questions = [
            {
                "q_num": idx,
                "wheel": item,
                "fr_note": item["fr"],
                "answer": ", ".join(item["words"])
            }
            for idx, item in enumerate(selected, start=1)
        ]
        return {
            "track": "verbal",
            "visual_mode": "word_wheel",
            "unit_number": unit_number,
            "title_en": "Word Building (Letter Wheel)",
            "title_fr": "Formation de mots (Roue des lettres)",
            "en_instruction": "Make 6 English words from the letters in the circle (using the center letter).",
            "fr_instruction": "Formez 6 mots anglais avec les lettres du cercle (en utilisant la lettre centrale).",
            "parent_guide_fr": "Astuce parent : Chaque mot doit obligatoirement contenir la lettre située au centre du cercle.",
            "sample_wheel": sample,
            "sample_text": ", ".join(sample["words"]),
            "questions": questions
        }

    if mode == "digraph_grid":
        sample = DIGRAPH_GRIDS[0]
        selected = random.sample(DIGRAPH_GRIDS[1:], k=3)
        questions = [
            {
                "q_num": idx,
                "grid": item,
                "fr_note": item["fr"],
                "answer": ", ".join(item["words"])
            }
            for idx, item in enumerate(selected, start=1)
        ]
        return {
            "track": "verbal",
            "visual_mode": "digraph_grid",
            "unit_number": unit_number,
            "title_en": "Word Making (Sound Grid)",
            "title_fr": "Création de mots (Grille de sons)",
            "en_instruction": "Make 6 words starting with the two letters in the center circle.",
            "fr_instruction": "Formez 6 mots commençant par les deux lettres du cercle central.",
            "parent_guide_fr": "Astuce parent : Combinez le son central (ex. 'ch') avec les lettres des cases voisines.",
            "sample_grid": sample,
            "sample_text": ", ".join(sample["words"]),
            "questions": questions
        }

    if mode == "rhyming_pairs":
        sample = RHYMING_PAIRS[0]
        selected = random.sample(RHYMING_PAIRS[1:], k=4)
        questions = [
            {
                "q_num": idx,
                "prompt": f"{item['p1']}     |     {item['p2']}     |     {item['q']},  __________",
                "fr_note": item["fr"],
                "answer": item["ans"]
            }
            for idx, item in enumerate(selected, start=1)
        ]
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "Word Patterns & Rhymes",
            "title_fr": "Transformation de mots",
            "en_instruction": "Change the first word of the third pair in the same way as the other pairs.",
            "fr_instruction": "Transformez le mot de la troisième paire de la même manière que les deux premières.",
            "parent_guide_fr": "Astuce parent : Observez quelle lettre change dans les deux premières paires, puis appliquez la même règle.",
            "sample_text": f"{sample['p1']}   |   {sample['p2']}   |   {sample['q']}, {sample['ans']}",
            "questions": questions
        }

    # Analogies, Odd One Out, Anagrams
    if mode == "analogies":
        items = random.sample(data["analogies"], k=min(4, len(data["analogies"])))
        sample = items[0]
        questions = [
            {
                "q_num": idx,
                "prompt": f"{it['a']} is to {it['b']}  as  {it['c']} is to  __________",
                "fr_note": it["fr_hint"],
                "answer": it["d"]
            }
            for idx, it in enumerate(items, start=1)
        ]
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "Word Analogies",
            "title_fr": "Analogies de mots",
            "en_instruction": "Complete each pair with the matching English word.",
            "fr_instruction": "Complétez chaque paire avec le mot anglais correspondant.",
            "parent_guide_fr": "Astuce parent : Trouvez le lien logique entre les deux premiers mots et appliquez-le au troisième.",
            "sample_text": f"{sample['a']} -> {sample['b']}  |  {sample['c']} -> {sample['d']}",
            "questions": questions
        }

    if mode == "odd_one_out":
        items = random.sample(data["odd_one_out"], k=min(4, len(data["odd_one_out"])))
        sample = items[0]
        questions = [
            {
                "q_num": idx,
                "prompt": f"[  {'  |  '.join(it['words'])}  ]   -->   __________",
                "fr_note": it["fr_hint"],
                "answer": it["answer"]
            }
            for idx, it in enumerate(items, start=1)
        ]
        return {
            "track": "verbal",
            "visual_mode": "text",
            "unit_number": unit_number,
            "title_en": "Odd One Out",
            "title_fr": "Trouvez l'intrus",
            "en_instruction": "Write the word that does not belong to the group.",
            "fr_instruction": "Écrivez le mot qui n'appartient pas au groupe.",
            "parent_guide_fr": "Astuce parent : Trois mots font partie de la même catégorie. Cherchez celui qui est différent.",
            "sample_text": f"{', '.join(sample['words'])}  -->  {sample['answer']}",
            "questions": questions
        }

    items = random.sample(data["anagrams"], k=min(4, len(data["anagrams"])))
    sample = items[0]
    questions = [
        {
            "q_num": idx,
            "prompt": f"Letters: ( {it['scrambled']} )   -->   Word: __________",
            "fr_note": f"Indice en français : {it['fr']}",
            "answer": it["answer"]
        }
        for idx, it in enumerate(items, start=1)
    ]
    return {
        "track": "verbal",
        "visual_mode": "text",
        "unit_number": unit_number,
        "title_en": "Word Building (Anagrams)",
        "title_fr": "Anagrammes",
        "en_instruction": "Rearrange the letters to form a correct English word.",
        "fr_instruction": "Remettez les lettres en ordre pour former un mot anglais correct.",
        "parent_guide_fr": "Astuce parent : Aidez-vous de l'indice en français pour retrouver le mot anglais.",
        "sample_text": f"( {sample['scrambled']} )  -->  {sample['answer']} ({sample['fr']})",
        "questions": questions
    }
