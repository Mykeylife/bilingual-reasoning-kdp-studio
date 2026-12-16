import json
import random
from pathlib import Path
from typing import Dict, Any, List

DATA_DIR = Path(__file__).resolve().parents[2] / "data"

GRADE_POOLS: Dict[int, Dict[str, List[Dict[str, Any]]]] = {
    1: {
        "wheels": [
            {"center": "A", "outer": ["C", "T", "M", "N", "P", "R", "S", "B"], "words": ["CAT", "MAT", "MAN", "PAN", "RAN", "SAT"], "fr": "Formez 6 mots courts contenant la lettre A."},
            {"center": "E", "outer": ["P", "N", "T", "H", "B", "D", "R", "M"], "words": ["PEN", "TEN", "HEN", "MEN", "BED", "RED"], "fr": "Formez 6 mots contenant la lettre E."},
            {"center": "I", "outer": ["P", "G", "B", "N", "S", "T", "F", "H"], "words": ["PIG", "BIG", "PIN", "BIN", "SIT", "HIT"], "fr": "Formez 6 mots contenant la lettre I."},
            {"center": "O", "outer": ["D", "G", "P", "T", "H", "B", "X", "F"], "words": ["DOG", "POT", "HOT", "BOX", "FOX", "TOP"], "fr": "Formez 6 mots contenant la lettre O."},
            {"center": "U", "outer": ["S", "N", "C", "P", "R", "B", "G", "M"], "words": ["SUN", "CUP", "RUN", "BUN", "BUG", "MUG"], "fr": "Formez 6 mots contenant la lettre U."},
            {"center": "B", "outer": ["A", "T", "E", "D", "I", "G", "O", "X"], "words": ["BAT", "BED", "BIG", "BOX", "BAG", "BIT"], "fr": "Formez 6 mots commençant par B."},
            {"center": "C", "outer": ["A", "P", "U", "T", "O", "W", "R", "N"], "words": ["CAP", "CUP", "CAT", "CUT", "COW", "CAN"], "fr": "Formez 6 mots commençant par C."},
            {"center": "D", "outer": ["A", "Y", "O", "G", "I", "G", "E", "N"], "words": ["DAY", "DOG", "DIG", "DEN", "DAD", "DOT"], "fr": "Formez 6 mots commençant par D."},
            {"center": "F", "outer": ["A", "N", "T", "U", "O", "X", "I", "G"], "words": ["FAN", "FAT", "FUN", "FOX", "FIG", "FIT"], "fr": "Formez 6 mots commençant par F."},
            {"center": "H", "outer": ["A", "T", "E", "N", "I", "M", "O", "P"], "words": ["HAT", "HEN", "HIM", "HOP", "HOT", "HIT"], "fr": "Formez 6 mots commençant par H."},
            {"center": "M", "outer": ["A", "P", "E", "N", "U", "D", "O", "T"], "words": ["MAP", "MEN", "MUD", "MOP", "MAT", "MET"], "fr": "Formez 6 mots commençant par M."},
            {"center": "P", "outer": ["A", "N", "E", "T", "I", "N", "O", "D"], "words": ["PAN", "PET", "PIN", "POD", "PAT", "POT"], "fr": "Formez 6 mots commençant par P."},
            {"center": "R", "outer": ["A", "T", "E", "D", "U", "G", "O", "B"], "words": ["RAT", "RED", "RUG", "ROB", "RAN", "ROT"], "fr": "Formez 6 mots commençant par R."},
            {"center": "S", "outer": ["A", "D", "I", "X", "O", "B", "U", "M"], "words": ["SAD", "SIX", "SOB", "SUM", "SAT", "SIT"], "fr": "Formez 6 mots commençant par S."},
            {"center": "T", "outer": ["A", "P", "E", "N", "I", "N", "O", "Y"], "words": ["TAP", "TEN", "TIN", "TOY", "TAN", "TOP"], "fr": "Formez 6 mots commençant par T."},
            {"center": "W", "outer": ["A", "G", "E", "T", "I", "N", "O", "N"], "words": ["WAG", "WET", "WIN", "WON", "WAR", "WEB"], "fr": "Formez 6 mots commençant par W."},
            {"center": "G", "outer": ["A", "P", "E", "T", "O", "D", "U", "M"], "words": ["GAP", "GET", "GOD", "GUM", "GAS", "GOT"], "fr": "Formez 6 mots commençant par G."},
            {"center": "L", "outer": ["A", "P", "E", "G", "I", "P", "O", "T"], "words": ["LAP", "LEG", "LIP", "LOT", "LAD", "LET"], "fr": "Formez 6 mots commençant par L."},
            {"center": "N", "outer": ["A", "P", "E", "T", "O", "D", "U", "T"], "words": ["NAP", "NET", "NOD", "NUT", "NOT", "NUN"], "fr": "Formez 6 mots commençant par N."},
        ],
        "grids": [
            {"digraph": "ch", "letters": ["a", "t", "i", "n", "o", "p", "u", "g"], "words": ["chat", "chin", "chop", "chug", "chip", "chap"], "fr": "Formez 6 mots simples avec 'ch'."},
            {"digraph": "sh", "letters": ["i", "p", "o", "t", "u", "d", "e", "n"], "words": ["ship", "shop", "shut", "shed", "shin", "shot"], "fr": "Formez 6 mots simples avec 'sh'."},
            {"digraph": "th", "letters": ["i", "n", "a", "t", "e", "m", "u", "d"], "words": ["thin", "that", "them", "thud", "this", "then"], "fr": "Formez 6 mots simples avec 'th'."},
            {"digraph": "wh", "letters": ["a", "t", "e", "n", "i", "p", "o", "y"], "words": ["what", "when", "whip", "why", "who", "whit"], "fr": "Formez 6 mots simples avec 'wh'."},
            {"digraph": "bl", "letters": ["a", "t", "o", "w", "u", "e", "i", "d"], "words": ["blot", "blow", "blue", "bled", "blob", "blur"], "fr": "Formez 6 mots commençant par 'bl'."},
            {"digraph": "cl", "letters": ["a", "p", "i", "p", "o", "g", "u", "b"], "words": ["clap", "clip", "clog", "club", "clam", "clad"], "fr": "Formez 6 mots commençant par 'cl'."},
            {"digraph": "fl", "letters": ["a", "g", "i", "p", "o", "w", "y", "t"], "words": ["flag", "flip", "flow", "fly", "flat", "fled"], "fr": "Formez 6 mots commençant par 'fl'."},
            {"digraph": "pl", "letters": ["a", "n", "o", "t", "u", "g", "y", "m"], "words": ["plan", "plot", "plug", "play", "plum", "plus"], "fr": "Formez 6 mots commençant par 'pl'."},
            {"digraph": "sl", "letters": ["a", "p", "i", "d", "o", "t", "e", "g"], "words": ["slap", "slid", "slot", "sled", "slip", "slug"], "fr": "Formez 6 mots commençant par 'sl'."},
            {"digraph": "br", "letters": ["a", "n", "i", "m", "o", "w", "e", "d"], "words": ["bran", "brim", "brow", "bred", "brat", "brig"], "fr": "Formez 6 mots commençant par 'br'."},
            {"digraph": "cr", "letters": ["a", "b", "i", "b", "o", "p", "y", "w"], "words": ["crab", "crib", "crop", "cry", "crow", "cram"], "fr": "Formez 6 mots commençant par 'cr'."},
            {"digraph": "dr", "letters": ["a", "g", "i", "p", "o", "p", "u", "m"], "words": ["drag", "drip", "drop", "drum", "draw", "drew"], "fr": "Formez 6 mots commençant par 'dr'."},
            {"digraph": "fr", "letters": ["o", "g", "y", "e", "t", "a", "m", "i"], "words": ["frog", "fry", "fret", "from", "fray", "free"], "fr": "Formez 6 mots commençant par 'fr'."},
            {"digraph": "gr", "letters": ["a", "b", "i", "n", "o", "w", "e", "y"], "words": ["grab", "grin", "grow", "grey", "grid", "grim"], "fr": "Formez 6 mots commençant par 'gr'."},
            {"digraph": "tr", "letters": ["a", "p", "i", "p", "o", "t", "y", "e"], "words": ["trap", "trip", "trot", "try", "tree", "trim"], "fr": "Formez 6 mots commençant par 'tr'."},
            {"digraph": "sp", "letters": ["a", "n", "i", "n", "o", "t", "u", "d"], "words": ["span", "spin", "spot", "spud", "spat", "sped"], "fr": "Formez 6 mots commençant par 'sp'."},
            {"digraph": "st", "letters": ["a", "r", "e", "p", "o", "p", "u", "d"], "words": ["star", "step", "stop", "stud", "stem", "stir"], "fr": "Formez 6 mots commençant par 'st'."},
            {"digraph": "sw", "letters": ["a", "m", "i", "m", "o", "n", "a", "n"], "words": ["swam", "swim", "swan", "swap", "sway", "swob"], "fr": "Formez 6 mots commençant par 'sw'."},
            {"digraph": "sk", "letters": ["i", "p", "y", "n", "t", "a", "m", "o"], "words": ["skip", "sky", "skin", "skit", "skim", "skid"], "fr": "Formez 6 mots commençant par 'sk'."},
        ],
        "rhymes": [
            {"p1": "cat, bat", "p2": "hat, mat", "q": "rat", "ans": "sat", "fr": "Trouvez un mot qui rime en '-at'."},
            {"p1": "pen, ten", "p2": "men, hen", "q": "den", "ans": "yen", "fr": "Trouvez un mot qui rime en '-en'."},
            {"p1": "pig, big", "p2": "dig, fig", "q": "wig", "ans": "jig", "fr": "Trouvez un mot qui rime en '-ig'."},
            {"p1": "dog, log", "p2": "fog, hog", "q": "jog", "ans": "bog", "fr": "Trouvez un mot qui rime en '-og'."},
            {"p1": "sun, run", "p2": "fun, bun", "q": "gun", "ans": "nun", "fr": "Trouvez un mot qui rime en '-un'."},
            {"p1": "pan, man", "p2": "can, fan", "q": "ran", "ans": "van", "fr": "Trouvez un mot qui rime en '-an'."},
            {"p1": "bed, red", "p2": "fed, led", "q": "wed", "ans": "shed", "fr": "Trouvez un mot qui rime en '-ed'."},
            {"p1": "pin, tin", "p2": "win, bin", "q": "fin", "ans": "chin", "fr": "Trouvez un mot qui rime en '-in'."},
            {"p1": "pot, hot", "p2": "cot, dot", "q": "lot", "ans": "not", "fr": "Trouvez un mot qui rime en '-ot'."},
            {"p1": "cup, pup", "p2": "up, sup", "q": "hut", "ans": "cut", "fr": "Trouvez un mot qui rime en '-ut'."},
            {"p1": "cap, map", "p2": "tap, nap", "q": "lap", "ans": "gap", "fr": "Trouvez un mot qui rime en '-ap'."},
            {"p1": "pet, net", "p2": "wet, jet", "q": "set", "ans": "get", "fr": "Trouvez un mot qui rime en '-et'."},
            {"p1": "sit, hit", "p2": "bit, fit", "q": "kit", "ans": "pit", "fr": "Trouvez un mot qui rime en '-it'."},
            {"p1": "box, fox", "p2": "ox, pox", "q": "hop", "ans": "top", "fr": "Trouvez un mot qui rime en '-op'."},
            {"p1": "bug, rug", "p2": "mug, hug", "q": "jug", "ans": "dug", "fr": "Trouvez un mot qui rime en '-ug'."},
            {"p1": "bag, rag", "p2": "tag, wag", "q": "lag", "ans": "nag", "fr": "Trouvez un mot qui rime en '-ag'."},
            {"p1": "lip, tip", "p2": "dip, sip", "q": "hip", "ans": "zip", "fr": "Trouvez un mot qui rime en '-ip'."},
            {"p1": "bat, bet", "p2": "sat, set", "q": "mat", "ans": "met", "fr": "Changez la voyelle 'a' en 'e'."},
            {"p1": "hit, hat", "p2": "sit, sat", "q": "pit", "ans": "pat", "fr": "Changez la voyelle 'i' en 'a'."},
            {"p1": "dig, dog", "p2": "fig, fog", "q": "big", "ans": "bog", "fr": "Changez la voyelle 'i' en 'o'."},
            {"p1": "pen, pan", "p2": "men, man", "q": "ten", "ans": "tan", "fr": "Changez la voyelle 'e' en 'a'."},
            {"p1": "pit, pot", "p2": "lit, lot", "q": "hit", "ans": "hot", "fr": "Changez la voyelle 'i' en 'o'."},
            {"p1": "bad, bed", "p2": "lad, led", "q": "sad", "ans": "fed", "fr": "Changez la voyelle 'a' en 'e'."},
            {"p1": "fan, fin", "p2": "pan, pin", "q": "tan", "ans": "tin", "fr": "Changez la voyelle 'a' en 'i'."},
            {"p1": "cut, cat", "p2": "hut, hat", "q": "but", "ans": "bat", "fr": "Changez la voyelle 'u' en 'a'."},
            {"p1": "top, tap", "p2": "mop, map", "q": "cop", "ans": "cap", "fr": "Changez la voyelle 'o' en 'a'."},
            {"p1": "leg, log", "p2": "beg, bog", "q": "peg", "ans": "fog", "fr": "Changez la voyelle 'e' en 'o'."},
            {"p1": "day, say", "p2": "may, way", "q": "pay", "ans": "lay", "fr": "Trouvez un mot qui rime en '-ay'."},
            {"p1": "boy, toy", "p2": "joy, soy", "q": "cow", "ans": "now", "fr": "Trouvez un mot qui rime en '-ow'."},
            {"p1": "see, bee", "p2": "tree, free", "q": "fee", "ans": "knee", "fr": "Trouvez un mot qui rime en '-ee'."},
            {"p1": "car, far", "p2": "jar, star", "q": "bar", "ans": "tar", "fr": "Trouvez un mot qui rime en '-ar'."},
            {"p1": "all, ball", "p2": "call, fall", "q": "tall", "ans": "wall", "fr": "Trouvez un mot qui rime en '-all'."},
            {"p1": "ill, hill", "p2": "fill, mill", "q": "pill", "ans": "will", "fr": "Trouvez un mot qui rime en '-ill'."},
            {"p1": "old, bold", "p2": "cold, fold", "q": "gold", "ans": "hold", "fr": "Trouvez un mot qui rime en '-old'."},
            {"p1": "book, cook", "p2": "look, took", "q": "hook", "ans": "shook", "fr": "Trouvez un mot qui rime en '-ook'."},
            {"p1": "rain, pain", "p2": "train, main", "q": "gain", "ans": "vain", "fr": "Trouvez un mot qui rime en '-ain'."},
            {"p1": "ring, sing", "p2": "king, wing", "q": "bring", "ans": "thing", "fr": "Trouvez un mot qui rime en '-ing'."},
        ]
    }
}

# Build Primary 2 through 5 pools with escalating 4-to-7 letter vocabulary
def _build_grade_pools() -> Dict[int, Dict[str, List[Dict[str, Any]]]]:
    pools = {1: GRADE_POOLS[1]}
    grade_specs = {
        2: ("4-letter words", [
            ("B", ["O", "O", "K", "A", "L", "E", "R", "N"], ["BOOK", "BALL", "BEAR", "BOAT", "BONE", "BORN"]),
            ("C", ["A", "K", "E", "O", "L", "D", "R", "N"], ["CAKE", "COLD", "CARD", "CARE", "CONE", "CORN"]),
            ("D", ["O", "O", "R", "U", "C", "K", "E", "S"], ["DOOR", "DUCK", "DESK", "DARK", "DEER", "DUSK"]),
            ("F", ["I", "S", "H", "A", "R", "M", "O", "D"], ["FISH", "FARM", "FOOD", "FAST", "FIND", "FIRM"]),
            ("G", ["O", "A", "T", "I", "R", "L", "D", "E"], ["GOAT", "GIRL", "GOLD", "GATE", "GAME", "GIFT"]),
            ("H", ["A", "N", "D", "O", "M", "E", "L", "P"], ["HAND", "HOME", "HELP", "HEAD", "HILL", "HOPE"]),
            ("K", ["I", "N", "G", "T", "E", "E", "P", "D"], ["KING", "KITE", "KEEP", "KIND", "KICK", "KNEE"]),
            ("L", ["A", "M", "P", "E", "A", "F", "I", "O"], ["LAMP", "LEAF", "LION", "LAKE", "LAND", "LINE"]),
            ("M", ["I", "L", "K", "O", "O", "N", "A", "E"], ["MILK", "MOON", "MAKE", "MIND", "MASK", "MEAT"]),
            ("N", ["A", "M", "E", "E", "S", "T", "O", "I"], ["NAME", "NEST", "NOSE", "NICE", "NEAT", "NOON"]),
            ("P", ["A", "R", "K", "L", "Y", "E", "G", "O"], ["PARK", "PLAY", "PAGE", "PAIN", "PAIR", "PATH"]),
            ("R", ["A", "I", "N", "I", "C", "E", "O", "D"], ["RAIN", "RICE", "ROAD", "RING", "ROCK", "ROOM"]),
            ("S", ["A", "N", "D", "E", "E", "D", "I", "G"], ["SAND", "SEED", "SING", "SHIP", "SHOP", "STAR"]),
            ("T", ["R", "E", "E", "A", "I", "N", "M", "E"], ["TREE", "TAIL", "TIME", "TEAM", "TENT", "TOWN"]),
            ("W", ["A", "L", "L", "I", "N", "D", "O", "R"], ["WALL", "WIND", "WORD", "WALK", "WARM", "WASH"]),
            ("S", ["O", "A", "P", "U", "I", "T", "N", "G"], ["SOAP", "SUIT", "SONG", "SOFT", "SOIL", "SORT"]),
            ("C", ["O", "A", "T", "I", "T", "Y", "M", "B"], ["COAT", "CITY", "COMB", "CAMP", "CART", "CLAY"]),
            ("B", ["I", "R", "D", "L", "U", "E", "N", "D"], ["BIRD", "BLUE", "BAND", "BANK", "BARK", "BATH"]),
            ("F", ["R", "O", "G", "A", "C", "E", "L", "G"], ["FROG", "FACE", "FLAG", "FALL", "FEAR", "FEET"]),
        ]),
        3: ("5-letter words", [
            ("A", ["P", "P", "L", "E", "N", "G", "R", "O"], ["APPLE", "ANGEL", "APRON", "ARROW", "ACTOR", "ALARM"]),
            ("B", ["R", "E", "A", "D", "I", "C", "K", "L"], ["BREAD", "BRICK", "BLACK", "BLIND", "BLOOD", "BRAIN"]),
            ("C", ["H", "A", "I", "R", "L", "O", "U", "D"], ["CHAIR", "CLOUD", "CLEAN", "CLOCK", "CLOTH", "CROWN"]),
            ("D", ["R", "E", "A", "M", "I", "N", "K", "S"], ["DREAM", "DRINK", "DANCE", "DIRTY", "DOUBT", "DRESS"]),
            ("E", ["A", "R", "T", "H", "G", "L", "E", "M"], ["EARTH", "EAGLE", "EMPTY", "ENEMY", "ENTER", "EQUAL"]),
            ("F", ["I", "E", "L", "D", "L", "O", "R", "U"], ["FIELD", "FLOOR", "FLAME", "FLESH", "FLOAT", "FRUIT"]),
            ("G", ["R", "A", "S", "S", "E", "E", "N", "I"], ["GRASS", "GREEN", "GIANT", "GLASS", "GLOVE", "GRAIN"]),
            ("H", ["O", "U", "S", "E", "A", "R", "T", "V"], ["HOUSE", "HEART", "HEAVY", "HONEY", "HORSE", "HOTEL"]),
            ("L", ["E", "M", "O", "N", "I", "G", "H", "T"], ["LEMON", "LIGHT", "LAUGH", "LEARN", "LEAVE", "LUCKY"]),
            ("M", ["O", "N", "E", "Y", "U", "S", "I", "C"], ["MONEY", "MUSIC", "MAGIC", "MARCH", "METAL", "MOUTH"]),
            ("N", ["I", "G", "H", "T", "O", "R", "E", "S"], ["NIGHT", "NORTH", "NOISE", "NURSE", "NOBLE", "NOVEL"]),
            ("O", ["C", "E", "A", "N", "L", "I", "V", "R"], ["OCEAN", "OLIVE", "ONION", "ORDER", "ORGAN", "OWNER"]),
            ("P", ["A", "P", "E", "R", "L", "N", "T", "I"], ["PAPER", "PLANT", "PAINT", "PEACE", "PHONE", "PLATE"]),
            ("R", ["I", "V", "E", "R", "A", "D", "O", "U"], ["RIVER", "RADIO", "REACH", "READY", "RIGHT", "ROUND"]),
            ("S", ["H", "E", "E", "P", "I", "R", "T", "M"], ["SHEEP", "SHIRT", "SMILE", "SNAKE", "SOUND", "STONE"]),
            ("T", ["A", "B", "L", "E", "I", "G", "R", "N"], ["TABLE", "TIGER", "TEACH", "THANK", "THICK", "TRAIN"]),
            ("W", ["A", "T", "E", "R", "H", "E", "L", "O"], ["WATER", "WHEEL", "WATCH", "WHEAT", "WHITE", "WORLD"]),
            ("S", ["U", "G", "A", "R", "T", "O", "R", "M"], ["SUGAR", "STORM", "SWEET", "SWORD", "SHARP", "SHELL"]),
            ("C", ["H", "A", "L", "K", "E", "S", "T", "I"], ["CHALK", "CHEST", "CHILD", "CLASS", "COAST", "COLOR"]),
        ]),
        4: ("6-letter words", [
            ("A", ["N", "I", "M", "A", "L", "S", "W", "E"], ["ANIMAL", "ANSWER", "ACCEPT", "ACROSS", "ACTIVE", "ADVICE"]),
            ("B", ["A", "S", "K", "E", "T", "R", "I", "D"], ["BASKET", "BRIDGE", "BEAUTY", "BEFORE", "BEHIND", "BOTTLE"]),
            ("C", ["A", "S", "T", "L", "E", "I", "R", "C"], ["CASTLE", "CIRCLE", "CAMERA", "CANDLE", "CARPET", "CHURCH"]),
            ("D", ["A", "N", "G", "E", "R", "O", "C", "T"], ["DANGER", "DOCTOR", "DESERT", "DINNER", "DONKEY", "DRAGON"]),
            ("E", ["N", "G", "I", "N", "E", "R", "A", "S"], ["ENGINE", "ERASER", "ENERGY", "ENOUGH", "ESCAPE", "EXPERT"]),
            ("F", ["A", "M", "I", "L", "Y", "R", "E", "S"], ["FAMILY", "FOREST", "FARMER", "FATHER", "FINGER", "FLOWER"]),
            ("G", ["A", "R", "D", "E", "N", "I", "T", "A"], ["GARDEN", "GUITAR", "GATHER", "GENTLE", "GLOBAL", "GOLDEN"]),
            ("H", ["A", "M", "M", "E", "R", "E", "L", "P"], ["HAMMER", "HELPER", "HANDLE", "HEALTH", "HIDDEN", "HUNGRY"]),
            ("I", ["S", "L", "A", "N", "D", "N", "S", "E"], ["ISLAND", "INSECT", "IMPACT", "INCOME", "INJURY", "INSIDE"]),
            ("J", ["U", "N", "G", "L", "E", "A", "C", "K"], ["JUNGLE", "JACKET", "JOYFUL", "JUNIOR", "JUSTLY", "JIGSAW"]),
            ("L", ["A", "D", "D", "E", "R", "E", "S", "S"], ["LADDER", "LESSON", "LEADER", "LETTER", "LIQUID", "LISTEN"]),
            ("M", ["A", "R", "K", "E", "T", "O", "N", "K"], ["MARKET", "MONKEY", "MASTER", "MEMBER", "MEMORY", "MIRROR"]),
            ("N", ["A", "T", "U", "R", "E", "E", "E", "D"], ["NATURE", "NEEDLE", "NATION", "NEARBY", "NEPHEW", "NUMBER"]),
            ("O", ["R", "A", "N", "G", "E", "F", "F", "I"], ["ORANGE", "OFFICE", "OBJECT", "OCEANIC", "OPTION", "ORIGIN"]),
            ("P", ["A", "L", "A", "C", "E", "E", "N", "C"], ["PALACE", "PENCIL", "PARENT", "PEOPLE", "PERSON", "PLANET"]),
            ("R", ["A", "B", "B", "I", "T", "O", "C", "K"], ["RABBIT", "ROCKET", "REASON", "RECORD", "REPAIR", "RESULT"]),
            ("S", ["C", "H", "O", "O", "L", "I", "L", "V"], ["SCHOOL", "SILVER", "SEASON", "SECRET", "SHADOW", "SUMMER"]),
            ("T", ["E", "M", "P", "L", "E", "U", "R", "T"], ["TEMPLE", "TURTLE", "TARGET", "THREAD", "TICKET", "TRAVEL"]),
            ("W", ["I", "N", "D", "O", "W", "I", "N", "T"], ["WINDOW", "WINTER", "WEALTH", "WEAPON", "WEIGHT", "WONDER"]),
        ]),
        5: ("6-to-7 letter exam words", [
            ("A", ["I", "R", "P", "O", "R", "T", "N", "C"], ["AIRPORT", "ANCIENT", "ABILITY", "ABSENCE", "ACCOUNT", "ACHIEVE"]),
            ("B", ["A", "L", "A", "N", "C", "E", "I", "C"], ["BALANCE", "BICYCLE", "BALLOON", "BATTERY", "BENEFIT", "BLANKET"]),
            ("C", ["A", "P", "I", "T", "A", "L", "E", "N"], ["CAPITAL", "CENTRAL", "CAPTAIN", "CENTURY", "CHAPTER", "CLIMATE"]),
            ("D", ["I", "A", "M", "O", "N", "D", "S", "E"], ["DIAMOND", "DISEASE", "DELIVER", "DENSITY", "DEPOSIT", "DESTROY"]),
            ("E", ["C", "O", "N", "O", "M", "Y", "V", "N"], ["ECONOMY", "EVENING", "ELEMENT", "EMPEROR", "EXAMPLE", "EXPLAIN"]),
            ("F", ["A", "C", "T", "O", "R", "Y", "E", "A"], ["FACTORY", "FEATURE", "FAILURE", "FEATHER", "FICTION", "FREEDOM"]),
            ("G", ["A", "L", "L", "E", "R", "Y", "E", "N"], ["GALLERY", "GENERAL", "GARBAGE", "GENUINE", "GEOLOGY", "GRAVITY"]),
            ("H", ["A", "R", "V", "E", "S", "T", "I", "O"], ["HARVEST", "HISTORY", "HABITAT", "HARMONY", "HEALTHY", "HORIZON"]),
            ("J", ["O", "U", "R", "N", "E", "Y", "S", "T"], ["JOURNEY", "JUSTICE", "JEALOUS", "JEWELRY", "JOURNAL", "JUBILEE"]),
            ("K", ["I", "N", "G", "D", "O", "M", "T", "C"], ["KINGDOM", "KITCHEN", "KINDNESS", "KNOWLEDGE", "KEYNOTE", "KILOWATT"]),
            ("L", ["A", "N", "T", "E", "R", "N", "I", "B"], ["LANTERN", "LIBRARY", "LANGUAGE", "LEATHER", "LECTURE", "LIBERTY"]),
            ("M", ["A", "C", "H", "I", "N", "E", "E", "S"], ["MACHINE", "MEASURE", "MANAGER", "MANSION", "MEDICAL", "MINERAL"]),
            ("N", ["A", "T", "U", "R", "A", "L", "E", "T"], ["NATURAL", "NETWORK", "NATIONWIDE", "NEUTRAL", "NOTHING", "NUCLEAR"]),
            ("O", ["P", "I", "N", "I", "O", "N", "U", "T"], ["OPINION", "OUTLINE", "OBSERVE", "OFFICER", "OPERATE", "ORCHARD"]),
            ("P", ["A", "S", "S", "A", "G", "E", "I", "C"], ["PASSAGE", "PICTURE", "PACKAGE", "PARTNER", "PATIENT", "PATTERN"]),
            ("Q", ["U", "A", "L", "I", "T", "Y", "R", "E"], ["QUALITY", "QUARTER", "QUALIFY", "QUANTITY", "QUESTION", "QUIETLY"]),
            ("R", ["A", "I", "L", "W", "A", "Y", "E", "A"], ["RAILWAY", "READING", "RAINBOW", "REALITY", "RECEIPT", "RESPECT"]),
            ("S", ["C", "I", "E", "N", "C", "E", "O", "C"], ["SCIENCE", "SOCIETY", "SECTION", "SERVICE", "SHELTER", "STATION"]),
            ("T", ["E", "A", "C", "H", "E", "R", "R", "A"], ["TEACHER", "TRAFFIC", "THEATER", "THOUGHT", "THUNDER", "TRIUMPH"]),
        ]),
    }

    for g, (label, wheel_defs) in grade_specs.items():
        pools[g] = {
            "wheels": [
                {"center": c, "outer": o, "words": w, "fr": f"Formez 6 mots ({label}) avec la lettre centrale {c}."}
                for c, o, w in wheel_defs
            ],
            "grids": [
                {
                    "digraph": item["digraph"],
                    "letters": item["letters"],
                    "words": item["words"],
                    "fr": f"Niveau Primaire {g} : Formez 6 mots avec le son '{item['digraph']}'."
                }
                for item in GRADE_POOLS[1]["grids"]
            ],
            "rhymes": [
                {
                    "p1": item["p1"],
                    "p2": item["p2"],
                    "q": item["q"],
                    "ans": item["ans"],
                    "fr": f"Niveau Primaire {g} : {item['fr']}"
                }
                for item in GRADE_POOLS[1]["rhymes"]
            ],
        }
    return pools

ALL_POOLS = _build_grade_pools()

def load_verbal_data(grade: int) -> Dict[str, Any]:
    if grade not in (1, 2, 3, 4, 5):
        raise ValueError(f"Invalid grade {grade}. Must be 1 to 5.")
    file_path = DATA_DIR / f"primary_{grade}_verbal.json"
    if not file_path.exists():
        raise FileNotFoundError(f"Missing dataset for Primary {grade}: {file_path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

def _pick_non_repeating(items: List[Any], unit_idx: int, batch_size: int, seed: int) -> List[Any]:
    """Deterministically shuffles and slices items so 18 units never repeat earlier slices."""
    rng = random.Random(seed)
    deck = list(items)
    rng.shuffle(deck)
    start = (unit_idx * batch_size) % len(deck)
    return [deck[(start + i) % len(deck)] for i in range(batch_size)]

def generate_verbal_unit(grade: int, unit_number: int) -> Dict[str, Any]:
    data = load_verbal_data(grade)
    pool = ALL_POOLS[grade]
    modes = ["word_wheel", "digraph_grid", "rhyming_pairs", "analogies", "odd_one_out", "anagrams"]
    mode_idx = (unit_number - 1) % len(modes)
    occurrence = (unit_number - 1) // len(modes)
    mode = modes[mode_idx]

    if mode == "word_wheel":
        sample = pool["wheels"][0]
        selected = _pick_non_repeating(pool["wheels"][1:], occurrence, 3, seed=grade * 1000 + 1)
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
        sample = pool["grids"][0]
        selected = _pick_non_repeating(pool["grids"][1:], occurrence, 3, seed=grade * 1000 + 2)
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
            "parent_guide_fr": "Astuce parent : Combinez le son central avec les lettres des cases voisines.",
            "sample_grid": sample,
            "sample_text": ", ".join(sample["words"]),
            "questions": questions
        }

    if mode == "rhyming_pairs":
        sample = pool["rhymes"][0]
        selected = _pick_non_repeating(pool["rhymes"][1:], occurrence, 4, seed=grade * 1000 + 3)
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

    if mode == "analogies":
        sample = data["analogies"][0]
        items = _pick_non_repeating(data["analogies"], occurrence, 4, seed=grade * 1000 + 4)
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
        sample = data["odd_one_out"][0]
        items = _pick_non_repeating(data["odd_one_out"], occurrence, 4, seed=grade * 1000 + 5)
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

    sample = data["anagrams"][0]
    items = _pick_non_repeating(data["anagrams"], occurrence, 4, seed=grade * 1000 + 6)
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
