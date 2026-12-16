import random
from typing import Dict, Any

def generate_quant_unit(grade: int, unit_number: int) -> Dict[str, Any]:
    max_num = {1: 20, 2: 50, 3: 100, 4: 250, 5: 500}.get(grade, 50)
    currencies = ["$", "£", "€", "FCFA"]
    mode = ["triangle", "pedestal", "domino_circle", "substitution"][unit_number % 4]

    if mode == "triangle":
        curr = random.choice(currencies)
        questions = []
        for q_idx in range(1, 7):
            left = random.randint(5, max_num // 2)
            right = random.randint(5, max_num // 2)
            top = left + right
            hidden = random.choice(["top", "left", "right"])
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "triangle",
                    "top": "[ ? ]" if hidden == "top" else f"{curr}{top}",
                    "left": "[ ? ]" if hidden == "left" else f"{curr}{left}",
                    "right": "[ ? ]" if hidden == "right" else f"{curr}{right}",
                },
                "fr_note": "Sommet = Gauche + Droite",
                "answer": f"{curr}{{'top': top, 'left': left, 'right': right}[hidden]}"
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Triangle Corner Sums",
            "title_fr": "Sommes aux sommets du triangle",
            "en_instruction": "Study the sample triangle. Find the missing value at the corner.",
            "fr_instruction": "Observez le triangle exemple. Trouvez la valeur manquante.",
            "parent_guide_fr": f"Astuce parent : Le nombre du haut ({curr}60) est la somme des deux coins du bas ({curr}40 + {curr}20).",
            "sample_diagram": {"shape_type": "triangle", "top": f"{curr}60", "left": f"{curr}40", "right": f"{curr}20"},
            "sample_text": f"Sample / Exemple :  {curr}40 + {curr}20 = {curr}60",
            "questions": questions
        }

    if mode == "pedestal":
        curr = random.choice(currencies)
        questions = []
        for q_idx in range(1, 7):
            left = random.randint(10, max_num // 2)
            right = random.randint(10, max_num // 2)
            top = left + right
            hidden = random.choice(["top", "left", "right"])
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "pedestal",
                    "top": "?" if hidden == "top" else f"{curr}{top}",
                    "left": "?" if hidden == "left" else f"{curr}{left}",
                    "right": "?" if hidden == "right" else f"{curr}{right}",
                },
                "fr_note": "Colonne = Aile gauche + Aile droite",
                "answer": f"{curr}{{'top': top, 'left': left, 'right': right}[hidden]}"
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Winged Pedestal Addition",
            "title_fr": "Addition en piédestal",
            "en_instruction": "Add the left and right base boxes to get the tall center box.",
            "fr_instruction": "Additionnez les cases de gauche et de droite pour obtenir la colonne centrale.",
            "parent_guide_fr": f"Astuce parent : La colonne centrale ({curr}70) égale la somme des deux côtés ({curr}30 + {curr}40).",
            "sample_diagram": {"shape_type": "pedestal", "top": f"{curr}70", "left": f"{curr}30", "right": f"{curr}40"},
            "sample_text": f"Sample / Exemple :  {curr}30 + {curr}40 = {curr}70",
            "questions": questions
        }

    if mode == "domino_circle":
        questions = []
        for q_idx in range(1, 7):
            right = random.randint(5, max_num // 2)
            diff = random.randint(3, max_num // 2)
            left = right + diff
            hidden = random.choice(["left", "right", "bottom"])
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "domino_circle",
                    "left": "?" if hidden == "left" else str(left),
                    "right": "?" if hidden == "right" else str(right),
                    "bottom": "?" if hidden == "bottom" else str(diff),
                },
                "fr_note": "Cercle = Gauche - Droite",
                "answer": str({"left": left, "right": right, "bottom": diff}[hidden])
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Difference Dominoes",
            "title_fr": "Dominos de soustraction",
            "en_instruction": "Subtract the right number from the left number to get the circle below.",
            "fr_instruction": "Soustrayez le nombre de droite de celui de gauche pour trouver le cercle.",
            "parent_guide_fr": "Astuce parent : Le cercle du bas (10) est la différence entre les deux cases du haut (93 - 83 = 10).",
            "sample_diagram": {"shape_type": "domino_circle", "left": "93", "right": "83", "bottom": "10"},
            "sample_text": "Sample / Exemple :  93 - 83 = 10",
            "questions": questions
        }

    # Mode 4: Algebraic Letter Substitution (Exercise 7a)
    n_val = random.randint(2, 6 + grade)
    b_val = random.randint(2, 5 + grade)
    y_val = random.randint(4, 8 + grade * 2)
    a_val = random.randint(6, 12 + grade * 2)
    exprs = [
        (f"n + a", f"{n_val} + {a_val}", n_val + a_val),
        (f"b + y", f"{b_val} + {y_val}", b_val + y_val),
        (f"a - b", f"{a_val} - {b_val}", a_val - b_val),
        (f"n + y + b", f"{n_val} + {y_val} + {b_val}", n_val + y_val + b_val),
        (f"a + b - n", f"{a_val} + {b_val} - {n_val}", a_val + b_val - n_val),
        (f"y + a", f"{y_val} + {a_val}", y_val + a_val),
    ]
    questions = [
        {
            "q_num": idx,
            "prompt": f"{raw}   --->   ______  +  ______  =  [  ?  ]",
            "fr_note": f"Remplacez chaque lettre par sa valeur ({calc})",
            "answer": str(ans)
        }
        for idx, (raw, calc, ans) in enumerate(exprs, start=1)
    ]
    return {
        "track": "quantitative",
        "unit_number": unit_number,
        "title_en": "Letter Value Substitution",
        "title_fr": "Substitution de valeurs",
        "en_instruction": f"Given:  n = {n_val},   b = {b_val},   y = {y_val},   a = {a_val}.  Evaluate each expression.",
        "fr_instruction": f"Soit :  n = {n_val},   b = {b_val},   y = {y_val},   a = {a_val}.  Calculez chaque expression.",
        "parent_guide_fr": "Astuce parent : Remplacez d'abord chaque lettre par le nombre indiqué en haut, puis effectuez le calcul.",
        "sample_text": f"n + y  =  {n_val} + {y_val}  =  [ {n_val + y_val} ]",
        "questions": questions
    }
