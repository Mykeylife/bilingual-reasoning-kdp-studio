import random
from typing import Dict, Any

def generate_number_pyramid(grade: int) -> Dict[str, Any]:
    """Generates a 3-brick addition pyramid (Top = Bottom Left + Bottom Right)."""
    max_num = {1: 10, 2: 25, 3: 50, 4: 100, 5: 250}.get(grade, 20)
    left = random.randint(2, max_num // 2)
    right = random.randint(2, max_num // 2)
    top = left + right

    # Hide one value to create the puzzle
    hidden = random.choice(["top", "left", "right"])
    return {
        "type": "number_pyramid",
        "en_instruction": "Study the sample. Find the missing number in the pyramid.",
        "fr_instruction": "Observez l'exemple. Trouvez le nombre manquant dans la pyramide.",
        "parent_guide_fr": "Astuce parent : Le nombre du haut est la somme des deux nombres du bas.",
        "sample": {"top": 9, "left": 4, "right": 5},
        "puzzle": {
            "top": "?" if hidden == "top" else top,
            "left": "?" if hidden == "left" else left,
            "right": "?" if hidden == "right" else right,
        },
        "answer": {"top": top, "left": left, "right": right}[hidden]
    }
