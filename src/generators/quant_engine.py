import random
from typing import Dict, Any

def generate_quant_unit(grade: int, unit_number: int) -> Dict[str, Any]:
    max_num = {1: 12, 2: 30, 3: 60, 4: 120, 5: 300}.get(grade, 20)
    mode = ["pyramid", "cross_product", "sequence"][unit_number % 3]

    if mode == "pyramid":
        questions = []
        for q_idx in range(1, 5):
            left = random.randint(2, max_num // 2)
            right = random.randint(2, max_num // 2)
            top = left + right
            hidden = random.choice(["top", "left", "right"])
            disp_top = "?" if hidden == "top" else str(top)
            disp_left = "?" if hidden == "left" else str(left)
            disp_right = "?" if hidden == "right" else str(right)
            questions.append({
                "q_num": q_idx,
                "prompt": f"Top: [ {disp_top} ]   |   Bottom-Left: [ {disp_left} ]   |   Bottom-Right: [ {disp_right} ]",
                "fr_note": "Règle : Haut = Gauche + Droite",
                "answer": str({"top": top, "left": left, "right": right}[hidden])
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Addition Number Pyramids",
            "title_fr": "Pyramides d'addition",
            "en_instruction": "Study the sample. Find the missing number in each pyramid.",
            "fr_instruction": "Observez l'exemple. Trouvez le nombre manquant dans chaque pyramide.",
            "parent_guide_fr": "Astuce parent : Le nombre du haut est toujours la somme des deux nombres du bas. Pour trouver un nombre du bas, soustrayez.",
            "sample_text": "Top: [ 11 ]  |  Bottom-Left: [ 4 ]  |  Bottom-Right: [ 7 ]   (4 + 7 = 11)",
            "questions": questions
        }

    if mode == "cross_product":
        questions = []
        for q_idx in range(1, 5):
            a = random.randint(2, 5 + grade * 2)
            b = random.randint(2, 5 + grade)
            center = a * b
            hide_center = random.choice([True, False])
            questions.append({
                "q_num": q_idx,
                "prompt": f"Left: ( {a} )  ---  Center: [ {'?' if hide_center else center} ]  ---  Right: ( {'?' if not hide_center else b} )",
                "fr_note": "Règle : Centre = Gauche × Droite",
                "answer": str(center if hide_center else b)
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Multiplicative Wing Boxes",
            "title_fr": "Boîtes multiplicatives",
            "en_instruction": "Study the sample. Multiply the two outer numbers to get the center.",
            "fr_instruction": "Observez l'exemple. Multipliez les deux nombres extérieurs pour trouver le centre.",
            "parent_guide_fr": "Astuce parent : Le nombre central est le produit des ailes gauche et droite. Si une aile manque, divisez le centre.",
            "sample_text": "Left: ( 3 )  ---  Center: [ 12 ]  ---  Right: ( 4 )   (3 × 4 = 12)",
            "questions": questions
        }

    questions = []
    for q_idx in range(1, 5):
        start = random.randint(1, 15 * grade)
        step = random.randint(2, 3 + grade)
        seq = [start + step * i for i in range(4)]
        hide_idx = random.randint(1, 3)
        ans = seq[hide_idx]
        disp = ["?" if i == hide_idx else str(val) for i, val in enumerate(seq)]
        questions.append({
            "q_num": q_idx,
            "prompt": f"Sequence:   {disp[0]}   -->   {disp[1]}   -->   {disp[2]}   -->   {disp[3]}",
            "fr_note": f"Pas constant (+{step})",
            "answer": str(ans)
        })
    return {
        "track": "quantitative",
        "unit_number": unit_number,
        "title_en": "Number Step Chains",
        "title_fr": "Chaînes numériques régulières",
        "en_instruction": "Find the pattern step and write the missing number in the chain.",
        "fr_instruction": "Trouvez le pas de progression et écrivez le nombre manquant.",
        "parent_guide_fr": "Astuce parent : Calculez la différence entre deux nombres voisins pour découvrir combien on ajoute à chaque étape.",
        "sample_text": "2   -->   5   -->   8   -->   11   (+3 at each step / +3 à chaque étape)",
        "questions": questions
    }
