import random
from typing import Dict, Any, Set, Tuple

def generate_quant_unit(grade: int, unit_number: int) -> Dict[str, Any]:
    if grade not in (1, 2, 3, 4, 5):
        raise ValueError(f"Invalid grade {grade}. Must be 1 to 5.")

    # Deterministic seed per grade & unit so books are reproducible and never repeat
    rng = random.Random(grade * 10000 + unit_number)
    seen: Set[Tuple[Any, ...]] = set()

    max_add = {1: 20, 2: 50, 3: 120, 4: 300, 5: 600}[grade]
    max_mult_a = {1: 5, 2: 8, 3: 12, 4: 15, 5: 20}[grade]
    max_mult_b = {1: 5, 2: 6, 3: 10, 4: 12, 5: 15}[grade]
    currencies = ["$", "£", "€", "FCFA"]

    modes = [
        "triangle",
        "pedestal",
        "domino_circle",
        "pyramid",
        "wing_box",
        "substitution",
    ]
    mode = modes[(unit_number - 1) % len(modes)]

    # 1. TRIANGLE CORNER SUMS
    if mode == "triangle":
        curr = currencies[(unit_number + grade) % len(currencies)]
        questions = []
        for q_idx in range(1, 7):
            while True:
                left = rng.randint(4 + unit_number % 5, max_add // 2)
                right = rng.randint(4, max_add // 2)
                hidden = rng.choice(["top", "left", "right"])
                sig = (left, right, hidden)
                if sig not in seen:
                    seen.add(sig)
                    break
            top = left + right
            ans_val = {"top": top, "left": left, "right": right}[hidden]
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "triangle",
                    "top": "[ ? ]" if hidden == "top" else f"{curr}{top}",
                    "left": "[ ? ]" if hidden == "left" else f"{curr}{left}",
                    "right": "[ ? ]" if hidden == "right" else f"{curr}{right}",
                },
                "fr_note": "Sommet = Gauche + Droite",
                "answer": f"{curr}{ans_val}",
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
            "questions": questions,
        }

    # 2. WINGED PEDESTAL ADDITION
    if mode == "pedestal":
        curr = currencies[(unit_number + grade + 1) % len(currencies)]
        questions = []
        for q_idx in range(1, 7):
            while True:
                left = rng.randint(5 + unit_number % 6, max_add // 2)
                right = rng.randint(5, max_add // 2)
                hidden = rng.choice(["top", "left", "right"])
                sig = (left, right, hidden)
                if sig not in seen:
                    seen.add(sig)
                    break
            top = left + right
            ans_val = {"top": top, "left": left, "right": right}[hidden]
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "pedestal",
                    "top": "?" if hidden == "top" else f"{curr}{top}",
                    "left": "?" if hidden == "left" else f"{curr}{left}",
                    "right": "?" if hidden == "right" else f"{curr}{right}",
                },
                "fr_note": "Colonne = Gauche + Droite",
                "answer": f"{curr}{ans_val}",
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
            "questions": questions,
        }

    # 3. DIFFERENCE DOMINOES
    if mode == "domino_circle":
        questions = []
        for q_idx in range(1, 7):
            while True:
                right = rng.randint(4 + unit_number % 5, max_add // 2)
                diff = rng.randint(3, max_add // 2)
                hidden = rng.choice(["left", "right", "bottom"])
                sig = (right, diff, hidden)
                if sig not in seen:
                    seen.add(sig)
                    break
            left = right + diff
            ans_val = {"left": left, "right": right, "bottom": diff}[hidden]
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "domino_circle",
                    "left": "?" if hidden == "left" else str(left),
                    "right": "?" if hidden == "right" else str(right),
                    "bottom": "?" if hidden == "bottom" else str(diff),
                },
                "fr_note": "Cercle = Gauche - Droite",
                "answer": str(ans_val),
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
            "questions": questions,
        }

    # 4. NUMBER PYRAMIDS (NEW)
    if mode == "pyramid":
        questions = []
        for q_idx in range(1, 7):
            while True:
                left = rng.randint(3 + unit_number % 7, max_add // 2)
                right = rng.randint(3, max_add // 2)
                hidden = rng.choice(["top", "left", "right"])
                sig = (left, right, hidden)
                if sig not in seen:
                    seen.add(sig)
                    break
            top = left + right
            ans_val = {"top": top, "left": left, "right": right}[hidden]
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "pyramid",
                    "top": "?" if hidden == "top" else str(top),
                    "left": "?" if hidden == "left" else str(left),
                    "right": "?" if hidden == "right" else str(right),
                },
                "fr_note": "Haut = Gauche + Droite",
                "answer": str(ans_val),
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Addition Number Pyramids",
            "title_fr": "Pyramides d'addition",
            "en_instruction": "Study the sample pyramid. Find the missing number in each brick.",
            "fr_instruction": "Observez la pyramide exemple. Trouvez le nombre manquant.",
            "parent_guide_fr": "Astuce parent : La brique du haut est la somme des deux briques du bas (14 + 11 = 25).",
            "sample_diagram": {"shape_type": "pyramid", "top": "25", "left": "14", "right": "11"},
            "sample_text": "Sample / Exemple :  14 + 11 = 25",
            "questions": questions,
        }

    # 5. MULTIPLICATION WING BOXES (NEW)
    if mode == "wing_box":
        questions = []
        for q_idx in range(1, 7):
            while True:
                a = rng.randint(2, max_mult_a)
                b = rng.randint(2, max_mult_b)
                hidden = rng.choice(["center", "left", "right"])
                sig = (a, b, hidden)
                if sig not in seen:
                    seen.add(sig)
                    break
            center = a * b
            ans_val = {"center": center, "left": a, "right": b}[hidden]
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "wing_box",
                    "left": "?" if hidden == "left" else str(a),
                    "center": "?" if hidden == "center" else str(center),
                    "right": "?" if hidden == "right" else str(b),
                },
                "fr_note": "Centre = Gauche × Droite",
                "answer": str(ans_val),
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Multiplication Wing Boxes",
            "title_fr": "Boîtes de multiplication",
            "en_instruction": "Multiply the two outer circles to find the center square.",
            "fr_instruction": "Multipliez les deux cercles extérieurs pour obtenir le carré central.",
            "parent_guide_fr": "Astuce parent : Le carré central est le produit des deux cercles (4 × 5 = 20). Pour trouver un cercle, divisez.",
            "sample_diagram": {"shape_type": "wing_box", "left": "4", "center": "20", "right": "5"},
            "sample_text": "Sample / Exemple :  4 × 5 = 20",
            "questions": questions,
        }

    # 6. ALGEBRAIC LETTER VALUE SUBSTITUTION
    n_val = rng.randint(2, 5 + grade * 2) + (unit_number % 4)
    b_val = rng.randint(2, 4 + grade * 2)
    y_val = rng.randint(4, 7 + grade * 3)
    a_val = rng.randint(6, 10 + grade * 4)

    exprs = [
        ("n + a", f"{n_val} + {a_val}", n_val + a_val),
        ("b + y", f"{b_val} + {y_val}", b_val + y_val),
        ("a - b", f"{a_val} - {b_val}", a_val - b_val),
        ("n + y + b", f"{n_val} + {y_val} + {b_val}", n_val + y_val + b_val),
        ("a + b - n", f"{a_val} + {b_val} - {n_val}", a_val + b_val - n_val),
        ("y + a - b", f"{y_val} + {a_val} - {b_val}", y_val + a_val - b_val),
    ]
    questions = [
        {
            "q_num": idx,
            "prompt": f"{raw}   --->   ______  +  ______  =  [  ?  ]",
            "fr_note": f"Remplacez chaque lettre par sa valeur ({calc})",
            "answer": str(ans),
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
        "questions": questions,
    }
