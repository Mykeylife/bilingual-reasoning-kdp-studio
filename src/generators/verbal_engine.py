import json
import random
from pathlib import Path
from typing import Dict, Any, List

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

def load_verbal_data(grade: int) -> Dict[str, Any]:
    file_path = DATA_DIR / f"primary_{grade}_verbal.json"
    if not file_path.exists():
        file_path = DATA_DIR / "primary_1_verbal.json"
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def generate_verbal_unit(grade: int, unit_number: int) -> Dict[str, Any]:
    data = load_verbal_data(grade)
    mode = ["analogies", "odd_one_out", "anagrams"][unit_number % 3]

    if mode == "analogies":
        items = random.sample(data["analogies"], k=min(4, len(data["analogies"])))
        sample = items[0]
        questions = []
        for idx, item in enumerate(items, start=1):
            questions.append({
                "q_num": idx,
                "prompt": f"{item['a']} is to {item['b']}  as  {item['c']} is to  __________",
                "fr_note": item["fr_hint"],
                "answer": item["d"]
            })
        return {
            "track": "verbal",
            "unit_number": unit_number,
            "title_en": "Word Analogies",
            "title_fr": "Analogies de mots",
            "en_instruction": "Study the sample. Complete each pair with the matching English word.",
            "fr_instruction": "Observez l'exemple. Complétez chaque paire avec le mot anglais correspondant.",
            "parent_guide_fr": "Astuce parent : Identifiez le lien entre les deux premiers mots (ex. animal et son cri) et appliquez-le au troisième.",
            "sample_text": f"{sample['a']}  -->  {sample['b']}   |   {sample['c']}  -->  {sample['d']}",
            "questions": questions
        }

    if mode == "odd_one_out":
        items = random.sample(data["odd_one_out"], k=min(4, len(data["odd_one_out"])))
        sample = items[0]
        questions = []
        for idx, item in enumerate(items, start=1):
            words_str = "   |   ".join(item["words"])
            questions.append({
                "q_num": idx,
                "prompt": f"[  {words_str}  ]   -->   __________",
                "fr_note": item["fr_hint"],
                "answer": item["answer"]
            })
        return {
            "track": "verbal",
            "unit_number": unit_number,
            "title_en": "Odd One Out",
            "title_fr": "Trouvez l'intrus",
            "en_instruction": "Circle and write the word that does not belong to the group.",
            "fr_instruction": "Entourez et écrivez le mot qui n'appartient pas au groupe.",
            "parent_guide_fr": "Astuce parent : Trois mots appartiennent à la même famille (fruits, couleurs, objets). Cherchez celui qui est différent.",
            "sample_text": f"{', '.join(sample['words'])}   -->   Odd word: {sample['answer']}",
            "questions": questions
        }

    items = random.sample(data["anagrams"], k=min(4, len(data["anagrams"])))
    sample = items[0]
    questions = []
    for idx, item in enumerate(items, start=1):
        questions.append({
            "q_num": idx,
            "prompt": f"Letters:  ( {item['scrambled']} )   -->   Word: __________",
            "fr_note": f"Indice en français : {item['fr']}",
            "answer": item["answer"]
        })
    return {
        "track": "verbal",
        "unit_number": unit_number,
        "title_en": "Word Building (Anagrams)",
        "title_fr": "Formation de mots (Anagrammes)",
        "en_instruction": "Rearrange the scrambled letters to form a correct English word.",
        "fr_instruction": "Remettez les lettres en ordre pour former un mot anglais correct.",
        "parent_guide_fr": "Astuce parent : Utilisez l'indice en français entre parenthèses pour aider votre enfant à retrouver le mot anglais.",
        "sample_text": f"( {sample['scrambled']} )   -->   {sample['answer']}  ({sample['fr']})",
        "questions": questions
    }
