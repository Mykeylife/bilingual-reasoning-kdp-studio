import random
from typing import Dict, Any, Set, Tuple, List


def generate_quant_unit(grade: int, unit_number: int) -> Dict[str, Any]:
    if grade not in (1, 2, 3, 4, 5):
        raise ValueError(f"Invalid grade {grade}. Must be 1 to 5.")

    rng = random.Random(grade * 10000 + unit_number)
    seen: Set[Any] = set()
    sig: Any = None
    seen: Set[Tuple[Any, ...]] = set()

    max_num = {1: 500, 2: 1000, 3: 2500, 4: 5000, 5: 10000}[grade]
    max_mult_a = {1: 5, 2: 8, 3: 12, 4: 15, 5: 20}[grade]
    max_mult_b = {1: 10, 2: 10, 3: 12, 4: 12, 5: 15}[grade]
    currencies = ["$", "£", "€", "FCFA"]

    modes = [
        "number_range",
        "shape_id",
        "fractions",
        "multiplication_table",
        "division",
        "triangle",
        "pedestal",
        "domino_circle",
        "pyramid",
        "wing_box",
        "substitution",
    ]
    mode = modes[(unit_number - 1) % len(modes)]

    # 1. NUMBERS 1 TO 500 (PRIMARY 1) & 1 TO 1,000 (PRIMARY 2+)
    if mode == "number_range":
        if grade >= 2:
            step = rng.choice([1, 2, 5, 10, 25, 50])
        else:
            step = rng.choice([1, 2, 5, 10])
        questions = []
        for q_idx in range(1, 6):
            while True:
                start = rng.randint(1, max(10, max_num - step * 5))
                if start not in seen:
                    seen.add(start)
                    break
            seq = [start + i * step for i in range(5)]
            hide_idx = rng.randint(1, 4)
            ans_val = seq[hide_idx]
            display = [
                "[        ]" if i == hide_idx else str(val)
                for i, val in enumerate(seq)
            ]
            questions.append({
                "q_num": q_idx,
                "prompt": f"{' ,   '.join(display)}   (Step / Pas : +{step})",
                "fr_note": f"Complétez la suite des nombres (1 à {max_num}) en ajoutant {step}.",
                "answer": str(ans_val),
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": f"Numbers 1 to {max_num} Sequences",
            "title_fr": f"Suites de nombres de 1 à {max_num}",
            "en_instruction": f"Fill in the missing number in each sequence from 1 to {max_num}.",
            "fr_instruction": f"Complétez le nombre manquant dans chaque suite de 1 à {max_num}.",
            "parent_guide_fr": f"Astuce parent : Observez l'écart entre deux nombres voisins (ex. +10 : 120, 130, 140, 150) jusqu'à {max_num}.",
            "sample_text": "120 ,   130 ,   [ 140 ] ,   150 ,   160",
            "questions": questions,
        }

    # 2. 2D & 3D SHAPE IDENTIFICATION
    if mode == "shape_id":
        shape_bank: List[Tuple[str, str, str, str]] = [
            ("circle", "Circle", "Cercle", "0 côtés, forme ronde"),
            ("square", "Square", "Carré", "4 côtés égaux, 4 angles droits"),
            ("rectangle", "Rectangle", "Rectangle", "4 côtés, côtés opposés égaux"),
            ("triangle", "Triangle", "Triangle", "3 côtés et 3 sommets"),
            ("pentagon", "Pentagon", "Pentagone", "5 côtés et 5 sommets"),
            ("hexagon", "Hexagon", "Hexagone", "6 côtés et 6 sommets"),
            ("cube", "Cube", "Cube", "Solide 3D à 6 faces carrées"),
            ("cylinder", "Cylinder", "Cylindre", "Solide 3D à 2 bases circulaires"),
        ]
        chosen = rng.sample(shape_bank, 6)
        questions = []
        for q_idx, (s_key, en_name, fr_name, fr_hint) in enumerate(chosen, start=1):
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "shape_id",
                    "shape_name": s_key,
                    "label": "",
                },
                "fr_note": f"Nom : __________ ({fr_hint})",
                "answer": f"{en_name} / {fr_name}",
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "2D & 3D Shape Identification",
            "title_fr": "Identification des formes 2D et 3D",
            "en_instruction": "Identify each geometric shape and write its English or French name.",
            "fr_instruction": "Identifiez chaque figure géométrique et écrivez son nom.",
            "parent_guide_fr": "Astuce parent : Comptez le nombre de côtés et de sommets (Triangle = 3, Carré = 4, Pentagone = 5, Hexagone = 6).",
            "sample_diagram": {"shape_type": "shape_id", "shape_name": "triangle", "label": "Triangle"},
            "sample_text": "Sample / Exemple :  3 sides / 3 côtés = Triangle",
            "questions": questions,
        }

    # 3. VISUAL FRACTIONS
    if mode == "fractions":
        fraction_bank: List[Tuple[int, int]] = [
            (1, 2), (1, 3), (2, 3), (1, 4), (3, 4),
            (1, 5), (2, 5), (3, 5), (4, 5), (1, 6), (5, 6), (3, 8),
        ]
        chosen_fracs = rng.sample(fraction_bank, 6)
        questions = []
        for q_idx, (num, den) in enumerate(chosen_fracs, start=1):
            questions.append({
                "q_num": q_idx,
                "diagram": {
                    "shape_type": "fraction_bar",
                    "numerator": num,
                    "denominator": den,
                    "label": "",
                },
                "fr_note": f"Parts coloriées / {den} parts = ____ / ____",
                "answer": f"{num}/{den}",
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Visual Fractions",
            "title_fr": "Les fractions illustrées",
            "en_instruction": "Write the fraction that represents the shaded part of each bar.",
            "fr_instruction": "Écrivez la fraction correspondant à la partie coloriée de chaque barre.",
            "parent_guide_fr": "Astuce parent : Numérateur (en haut) = parts coloriées ; Dénominateur (en bas) = nombre total de parts égales.",
            "sample_diagram": {"shape_type": "fraction_bar", "numerator": 3, "denominator": 4, "label": "3 / 4"},
            "sample_text": "Sample / Exemple :  3 shaded out of 4 = 3/4",
            "questions": questions,
        }

    # 4. MULTIPLICATION TABLES
    if mode == "multiplication_table":
        table_num = ((unit_number + grade - 1) % max_mult_a) + 2
        questions = []
        for q_idx in range(1, 6):
            while True:
                factor = rng.randint(1, max_mult_b)
                if factor not in seen:
                    seen.add(factor)
                    break
            product = table_num * factor
            if q_idx % 2 == 1:
                prompt = f"{table_num}  ×  {factor}  =  [        ]"
                ans = str(product)
            else:
                prompt = f"{table_num}  ×  [        ]  =  {product}"
                ans = str(factor)
            questions.append({
                "q_num": q_idx,
                "prompt": prompt,
                "fr_note": f"Table de {table_num} ({table_num} groupes de {factor})",
                "answer": ans,
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": f"Multiplication Table of {table_num}",
            "title_fr": f"Table de multiplication de {table_num}",
            "en_instruction": f"Complete the multiplication facts for the {table_num} times table.",
            "fr_instruction": f"Complétez les multiplications de la table de {table_num}.",
            "parent_guide_fr": f"Astuce parent : Multiplier par {table_num} revient à additionner {table_num} plusieurs fois (ex. {table_num} × 3 = {table_num * 3}).",
            "sample_text": f"{table_num}  ×  3  =  [ {table_num * 3} ]",
            "questions": questions,
        }

    # 5. DIVISION & EQUAL SHARING
    if mode == "division":
        questions = []
        for q_idx in range(1, 6):
            while True:
                divisor = rng.randint(2, max_mult_a)
                quotient = rng.randint(2, max_mult_b)
                sig = (divisor, quotient)
                if sig not in seen:
                    seen.add(sig)
                    break
            dividend = divisor * quotient
            questions.append({
                "q_num": q_idx,
                "prompt": f"{dividend}  ÷  {divisor}  =  [        ]     (Check / Vérif. : {divisor} × ___ = {dividend})",
                "fr_note": f"Partagez {dividend} en {divisor} parts égales.",
                "answer": str(quotient),
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Division & Equal Sharing",
            "title_fr": "Division et partage équitable",
            "en_instruction": "Divide each number equally and find the missing quotient.",
            "fr_instruction": "Divisez chaque nombre équitablement et trouvez le quotient.",
            "parent_guide_fr": "Astuce parent : La division est l'inverse de la multiplication (24 ÷ 4 = 6 car 4 × 6 = 24).",
            "sample_text": "24  ÷  4  =  [ 6 ]   (4 × 6 = 24)",
            "questions": questions,
        }

    # 6. TRIANGLE CORNER SUMS (SCALED TO GRADE RANGE)
    if mode == "triangle":
        curr = currencies[(unit_number + grade) % len(currencies)]
        questions = []
        for q_idx in range(1, 7):
            while True:
                left = rng.randint(10, max_num // 2)
                right = rng.randint(10, max_num // 2)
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
                    "top": "" if hidden == "top" else f"{curr}{top}",
                    "left": "" if hidden == "left" else f"{curr}{left}",
                    "right": "" if hidden == "right" else f"{curr}{right}",
                },
                "fr_note": "Sommet = Gauche + Droite",
                "answer": f"{curr}{ans_val}",
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Triangle Corner Sums",
            "title_fr": "Sommes aux sommets du triangle",
            "en_instruction": "Study the sample triangle. Write the missing value at the empty corner.",
            "fr_instruction": "Observez le triangle exemple. Écrivez la valeur manquante au coin vide.",
            "parent_guide_fr": f"Astuce parent : Le nombre du haut ({curr}150) est la somme des deux coins du bas ({curr}90 + {curr}60).",
            "sample_diagram": {"shape_type": "triangle", "top": f"{curr}150", "left": f"{curr}90", "right": f"{curr}60"},
            "sample_text": f"Sample / Exemple :  {curr}90 + {curr}60 = {curr}150",
            "questions": questions,
        }

    # 7. WINGED PEDESTAL ADDITION
    if mode == "pedestal":
        curr = currencies[(unit_number + grade + 1) % len(currencies)]
        questions = []
        for q_idx in range(1, 7):
            while True:
                left = rng.randint(15, max_num // 2)
                right = rng.randint(15, max_num // 2)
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
                    "top": "" if hidden == "top" else f"{curr}{top}",
                    "left": "" if hidden == "left" else f"{curr}{left}",
                    "right": "" if hidden == "right" else f"{curr}{right}",
                },
                "fr_note": "Colonne = Gauche + Droite",
                "answer": f"{curr}{ans_val}",
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Winged Pedestal Addition",
            "title_fr": "Addition en piédestal",
            "en_instruction": "Add the left and right base boxes to fill the empty center box.",
            "fr_instruction": "Additionnez les cases de gauche et de droite pour remplir la case vide.",
            "parent_guide_fr": f"Astuce parent : La colonne centrale ({curr}220) égale la somme des deux côtés ({curr}120 + {curr}100).",
            "sample_diagram": {"shape_type": "pedestal", "top": f"{curr}220", "left": f"{curr}120", "right": f"{curr}100"},
            "sample_text": f"Sample / Exemple :  {curr}120 + {curr}100 = {curr}220",
            "questions": questions,
        }

    # 8. DIFFERENCE DOMINOES
    if mode == "domino_circle":
        questions = []
        for q_idx in range(1, 7):
            while True:
                right = rng.randint(10, max_num // 2)
                diff = rng.randint(5, max_num // 2)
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
                    "left": "" if hidden == "left" else str(left),
                    "right": "" if hidden == "right" else str(right),
                    "bottom": "" if hidden == "bottom" else str(diff),
                },
                "fr_note": "Cercle = Gauche - Droite",
                "answer": str(ans_val),
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Difference Dominoes",
            "title_fr": "Dominos de soustraction",
            "en_instruction": "Subtract the right number from the left number to fill the empty space.",
            "fr_instruction": "Soustrayez le nombre de droite de celui de gauche pour remplir la case vide.",
            "parent_guide_fr": "Astuce parent : Le cercle du bas (45) est la différence entre les deux cases du haut (185 - 140 = 45).",
            "sample_diagram": {"shape_type": "domino_circle", "left": "185", "right": "140", "bottom": "45"},
            "sample_text": "Sample / Exemple :  185 - 140 = 45",
            "questions": questions,
        }

    # 9. NUMBER PYRAMIDS
    if mode == "pyramid":
        questions = []
        for q_idx in range(1, 7):
            while True:
                left = rng.randint(12, max_num // 2)
                right = rng.randint(12, max_num // 2)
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
                    "top": "" if hidden == "top" else str(top),
                    "left": "" if hidden == "left" else str(left),
                    "right": "" if hidden == "right" else str(right),
                },
                "fr_note": "Haut = Gauche + Droite",
                "answer": str(ans_val),
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Addition Number Pyramids",
            "title_fr": "Pyramides d'addition",
            "en_instruction": "Study the sample pyramid. Fill in the empty brick.",
            "fr_instruction": "Observez la pyramide exemple. Remplissez la brique vide.",
            "parent_guide_fr": "Astuce parent : La brique du haut est la somme des deux briques du bas (140 + 110 = 250).",
            "sample_diagram": {"shape_type": "pyramid", "top": "250", "left": "140", "right": "110"},
            "sample_text": "Sample / Exemple :  140 + 110 = 250",
            "questions": questions,
        }

    # 10. MULTIPLICATION WING BOXES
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
                    "left": "" if hidden == "left" else str(a),
                    "center": "" if hidden == "center" else str(center),
                    "right": "" if hidden == "right" else str(b),
                },
                "fr_note": "Centre = Gauche × Droite",
                "answer": str(ans_val),
            })
        return {
            "track": "quantitative",
            "unit_number": unit_number,
            "title_en": "Multiplication Wing Boxes",
            "title_fr": "Boîtes de multiplication",
            "en_instruction": "Multiply the two outer circles to fill the empty center square.",
            "fr_instruction": "Multipliez les deux cercles extérieurs pour remplir le carré vide.",
            "parent_guide_fr": "Astuce parent : Le carré central est le produit des deux cercles (4 × 5 = 20). Pour trouver un cercle, divisez.",
            "sample_diagram": {"shape_type": "wing_box", "left": "4", "center": "20", "right": "5"},
            "sample_text": "Sample / Exemple :  4 × 5 = 20",
            "questions": questions,
        }

    # 11. ALGEBRAIC LETTER VALUE SUBSTITUTION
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
            "prompt": f"{raw}   --->   ______  +  ______  =  [    ]",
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
