# utils.py - Fonctions partagées
import streamlit as st
from valeurs import valeur_exercice, PRIORITES_EXOS
import json
import os
import hashlib
import secrets
import datetime
import unicodedata
def parse_aliment_key(cle):
    """
    Sépare une clé au format 'Catégorie|Nom' de manière sécurisée.
    Gère les clés sans '|' ou avec plusieurs '|'.
    Retourne toujours un tuple (catégorie, nom).
    """
    if not isinstance(cle, str):
        return ("Autre", str(cle))
    if "|" in cle:
        parts = cle.split("|", 1)  # On sépare seulement au premier '|'
        cat = parts[0].strip()
        nom = parts[1].strip() if len(parts) > 1 else ""
        # Si le nom contient lui-même des '|', on les remplace par ' - '
        nom = nom.replace("|", " - ")
        return (cat, nom)
    return ("Autre", cle.strip())
from pathlib import Path

# ═══════════════════════════════════════════════════════════════
# UTILITAIRES DE BASE
# ═══════════════════════════════════════════════════════════════
def load_json(file):
    if os.path.exists(file):
        try:
            with open(file, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_json(file, data):
    os.makedirs(os.path.dirname(file) or ".", exist_ok=True)
    try:
        with open(file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    except:
        pass

def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    h = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), 200_000).hex()
    return {"salt": salt, "hash": h}

def verify_password(password, stored):
    if isinstance(stored, str):
        return secrets.compare_digest(stored, password)
    try:
        h = hash_password(password, stored["salt"])["hash"]
        return secrets.compare_digest(h, stored["hash"])
    except:
        return False

def normaliser(texte):
    texte = str(texte).lower().replace("œ", "oe").replace("æ", "ae")
    return "".join(c for c in unicodedata.normalize("NFD", texte) if unicodedata.category(c) != "Mn")

def lbs_to_kg(lbs):
    return round(lbs / 2.20462, 1)

# ═══════════════════════════════════════════════════════════════
# CHEMINS DES FICHIERS
# ═══════════════════════════════════════════════════════════════
USERS_FILE = "data/users.json"
DATA_FILE = "data/user_data.json"
WORKOUTS_FILE = "data/workouts.json"
WEIGHT_FILE = "data/weight_log.json"
CUSTOM_FOODS_FILE = "data/custom_foods.json"
CUSTOM_EXOS_FILE = "data/custom_exercises.json"
PHOTOS_DIR = "uploads/photos"
VIDEOS_DIR = "uploads/videos"

os.makedirs("data", exist_ok=True)
os.makedirs(PHOTOS_DIR, exist_ok=True)
os.makedirs(VIDEOS_DIR, exist_ok=True)
# ============================================================
# VALEUR / PRIORITÉ PAR EXERCICE
# Plus la valeur est haute, plus l'exercice est choisi en priorité.
# Laisse 5 (valeur par défaut) pour les exercices normaux.
# Monte à 8-10 pour tes exercices préférés, descends à 1-2 pour ceux
# que tu veux voir rarement.
# La clé = le NOM de l'exercice (sans le "Muscle|" devant).
# ============================================================
PRIORITES_EXOS = {
    "Pectoraux|Développé couché barre": 6,
    "Pectoraux|Développé couché haltères": 7,
    "Pectoraux|Développé incliné barre": 6,
    "Pectoraux|Développé incliné haltères": 7,
    "Pectoraux|Développé décliné barre": 2,
    "Pectoraux|Développé décliné haltères": 2,
    "Pectoraux|Écarté couché haltères": 3,
    "Pectoraux|Écarté incliné haltères": 3,
    "Pectoraux|Écarté poulie vis-à-vis": 7,
    "Pectoraux|Écarté poulie haute": 7,
    "Pectoraux|Pec deck": 38,
    "Pectoraux|Développé machine convergente": 10,
    "Pectoraux|Pompes": 2,
    "Pectoraux|Pompes lestées": 3,
    "Pectoraux|Pompes inclinées": 3,
    "Pectoraux|Pompes déclinées": 3,
    "Pectoraux|Dips": 6,
    "Pectoraux|Dips lestés": 6,
    "Pectoraux|Développé couché prise serrée": 4,
    "Pectoraux|Pull-over haltère": 3,
    "Pectoraux|Pull-over barre": 3,
    "Pectoraux|Svend press": 3,
    "Pectoraux|Pompes diamant": 6,
    "Pectoraux|Développé avec élastique": 6,
    "Pectoraux|Landmine press": 6,

    # ═══════════════════ DOS (25) ═══════════════════
    "Dos|Tractions pronation": 6,
    "Dos|Tractions supination": 6,
    "Dos|Tractions neutres": 6,
    "Dos|Tractions lestées": 6,
    "Dos|Tirage vertical poitrine": 8,
    "Dos|Tirage vertical nuque": 1,
    "Dos|Tirage vertical prise serrée": 8,
    "Dos|Tirage horizontal": 6,
    "Dos|Tirage horizontal prise serrée": 9,
    "Dos|Rowing barre": 5,
    "Dos|Rowing barre supination": 5,
    "Dos|Rowing haltère unilatéral": 4,
    "Dos|Rowing T-bar": 9,
    "Dos|Rowing machine": 9,
    "Dos|Rowing poulie basse": 5,
    "Dos|Pull-over poulie haute": 5,
    "Dos|Soulevé de terre": 3,
    "Dos|Soulevé de terre sumo": 3,
    "Dos|Soulevé de terre roumain": 6,
    "Dos|Hyperextensions lombaires": 8,
    "Dos|Shrug barre": 3,
    "Dos|Shrug haltères": 3,
    "Dos|Face pull": 3,
    "Dos|Tirage bras tendus": 3,
    "Dos|Superman": 3,

    # ═══════════════════ ÉPAULES (25) ═══════════════════
    "Épaules|Développé militaire barre": 6,
    "Épaules|Développé militaire haltères": 7,
    "Épaules|Développé Arnold": 3,
    "Épaules|Développé machine": 10,
    "Épaules|Développé nuque haltères": 4,
    "Épaules|Développé push-press": 6,
    "Épaules|Élévations latérales haltères": 7,
    "Épaules|Élévations latérales poulie": 8,
    "Épaules|Élévations latérales penché": 7,
    "Épaules|Élévations frontales haltères": 3,
    "Épaules|Élévations frontales barre": 3,
    "Épaules|Élévations frontales poulie": 3,
    "Épaules|Oiseau haltères": 3,
    "Épaules|Oiseau poulie": 3,
    "Épaules|Oiseau machine": 5,
    "Épaules|Rowing menton barre": 3,
    "Épaules|Rowing menton haltères": 3,
    "Épaules|Rowing menton poulie": 3,
    "Épaules|Handstand push-up": 5,
    "Épaules|Pike push-up": 4,
    "Épaules|L-fly poulie": 3,
    "Épaules|Cuban press": 3,
    "Épaules|Face pull élastique": 3,
    "Épaules|Développé avec élastique": 3,
    "Épaules|Développé kettlebells": 4,

    # ═══════════════════ BICEPS (20) ═══════════════════
    "Biceps|Curl barre": 5,
    "Biceps|Curl barre EZ": 6,
    "Biceps|Curl haltères supination": 6,
    "Biceps|Curl haltères marteau": 4,
    "Biceps|Curl haltères incliné": 6,
    "Biceps|Curl pupitre": 8,
    "Biceps|Curl concentré": 3,
    "Biceps|Curl câble": 6,
    "Biceps|Curl câble corde": 3,
    "Biceps|Curl inversé barre": 3,
    "Biceps|Curl marteau corde": 3,
    "Biceps|Curl Spider": 5,
    "Biceps|Curl 21s": 3,
    "Biceps|Curl avec élastique": 3,
    "Biceps|Tractions supination": 3,
    "Biceps|Chin-up lesté": 4,
    "Biceps|Curl haltères en pronation": 3,
    "Biceps|Curl barre au mur": 7,
    "Biceps|Curl drag": 3,
    "Biceps|Curl poulie unilatéral": 6,

    # ═══════════════════ TRICEPS (20) ═══════════════════
    "Triceps|Extensions poulie corde": 8,
    "Triceps|Extensions poulie barre": 7,
    "Triceps|Extension poulie unilatérale": 9,
    "Triceps|Extensions poulie inversée": 5,
    "Triceps|Dips entre bancs": 2,
    "Triceps|Dips lestés": 4,
    "Triceps|Barre au front": 4,
    "Triceps|Extension nuque haltère": 2,
    "Triceps|Extension nuque corde": 6,
    "Triceps|Kickback haltère": 1,
    "Triceps|Kickback poulie": 4,
    "Triceps|JM Press": 8,
    "Triceps|Pompes diamant": 2,
    "Triceps|Pompes prise serrée": 2,
    "Triceps|Extensions avec élastique": 3,
    "Triceps|Dips prise serrée": 4,
    "Triceps|Extension poulie corde unilatérale": 7,
    "Triceps|Barre au front EZ": 3,
    "Triceps|Tate press": 3,
    "Triceps|Dips": 4,
    "Triceps|Dips lestés": 5,

    # ═══════════════════ QUADRICEPS (30) ═══════════════════
    "Quadriceps|Squat barre": 4,
    "Quadriceps|Squat avant (front squat)": 5,
    "Quadriceps|Squat haltères": 3,
    "Quadriceps|Squat gobelet": 1,
    "Quadriceps|Squat sumo": 2,
    "Quadriceps|Squat bulgare": 3,
    "Quadriceps|Squat jump": 2,
    "Quadriceps|Pistol squat": 4,
    "Quadriceps|Presse à cuisses": 7,
    "Quadriceps|Presse à cuisses unilatérale": 6,
    "Quadriceps|Hack squat": 8,
    "Quadriceps|Fentes marchées haltères": 2,
    "Quadriceps|Fentes bulgares": 4,
    "Quadriceps|Fentes avant": 4,
    "Quadriceps|Fentes reculées": 4,
    "Quadriceps|Fentes latérales": 3,
    "Quadriceps|Step-up sur banc": 2,
    "Quadriceps|Leg extension": 10,
    "Quadriceps|Leg extension unilatérale": 10,
    "Quadriceps|Sissy squat": 3,
    "Quadriceps|Wall sit": 3,
    "Quadriceps|Box squat": 3,
    "Quadriceps|Squat Zercher": 5,
    "Quadriceps|Squat avec élastique": 2,
    "Quadriceps|Squat pistolet assisté": 3,
    "Quadriceps|Fente avec kettlebell": 4,
    "Quadriceps|Squat kettlebell": 4,
    "Quadriceps|Air squat": 1,
    "Quadriceps|Jump squat": 1,
    "Quadriceps|Split squat": 2,

    # ═══════════════════ ISCHIOS (20) ═══════════════════
    "Ischios|Leg curl allongé": 9,
    "Ischios|Leg curl assis": 10,
    "Ischios|Leg curl unilatéral": 6,
    "Ischios|Leg curl debout": 4,
    "Ischios|Soulevé de terre Quadriceps tendues": 9,
    "Ischios|Soulevé de terre roumain": 6,
    "Ischios|Hip hinge haltère": 7,
    "Ischios|Nordic curl": 4,
    "Ischios|Good morning": 3,
    "Ischios|Glute-ham raise": 2,
    "Ischios|Leg curl avec élastique": 4,
    "Ischios|Soulevé de terre unilatéral": 3,
    "Ischios|Hip thrust unilatéral": 4,
    "Ischios|RDL avec haltères": 6,
    "Ischios|RDL avec kettlebell": 4,
    "Ischios|Swiss ball leg curl": 2,
    "Ischios|Leg curl poulie": 2,
    "Ischios|Soulevé de terre roumain unilatéral": 4,
    "Ischios|Romanian deadlift sumo": 3,
    "Ischios|Leg curl sur banc": 3,

    # ═══════════════════ FESSIERS (20) ═══════════════════
    "Fessiers|Hip thrust barre": 9,
    "Fessiers|Hip thrust haltère": 6,
    "Fessiers|Hip thrust machine": 10,
    "Fessiers|Hip thrust unilatéral": 5,
    "Fessiers|Pont fessier": 4,
    "Fessiers|Pont fessier lesté": 5,
    "Fessiers|Kickback poulie": 6,
    "Fessiers|Kickback machine": 7,
    "Fessiers|Donkey kick": 4,
    "Fessiers|Bulgarian split squat": 7,
    "Fessiers|Fentes marchées": 3,
    "Fessiers|Step-up haut": 3,
    "Fessiers|Abduction machine": 9,
    "Fessiers|Abduction poulie": 6,
    "Fessiers|Clamshell": 7,
    "Fessiers|Side-lying leg lift": 5,
    "Fessiers|Frog pump": 3,
    "Fessiers|Cable pull-through": 6,
    "Fessiers|Sumo deadlift": 4,
    "Fessiers|Hip thrust avec élastique": 4,

    # ═══════════════════ MOLLETS (10) ═══════════════════
    "Mollets|Mollets debout": 8,
    "Mollets|Mollets assis": 3,
    "Mollets|Mollets à la presse": 10,
    "Mollets|Mollets haltère unilatéral": 4,
    "Mollets|Mollets debout barre": 8,
    "Mollets|Mollets avec élastique": 3,
    "Mollets|Mollets sur step": 2,
    "Mollets|Mollets sautés": 2,
    "Mollets|Donkey calf raise": 3,
    "Mollets|Mollets unilatéral poulie": 3,

    # ═══════════════════ ABDOMINAUX (25) ═══════════════════
    "Abdominaux|Crunch sol": 3,
    "Abdominaux|Crunch câble": 8,
    "Abdominaux|Crunch machine": 10,
    "Abdominaux|Crunch lesté": 6,
    "Abdominaux|Relevé de Quadriceps suspendu": 4,
    "Abdominaux|Relevé de Quadriceps au sol": 3,
    "Abdominaux|Relevé de genoux suspendu": 3,
    "Abdominaux|V-up": 3,
    "Abdominaux|Roue abdominale": 3,
    "Abdominaux|Planche": 3,
    "Abdominaux|Planche latérale": 3,
    "Abdominaux|Planche avec poids": 3,
    "Abdominaux|Mountain climbers": 4,
    "Abdominaux|Russian twist": 3,
    "Abdominaux|Russian twist poulie": 3,
    "Abdominaux|Bicyclette": 3,
    "Abdominaux|Hollow body": 3,
    "Abdominaux|Dead bug": 3,
    "Abdominaux|Crunch inversé": 3,
    "Abdominaux|Dragon flag": 3,
    "Abdominaux|L-sit": 3,
    "Abdominaux|Toes to bar": 3,
    "Abdominaux|Gainage avec élastique": 3,
    "Abdominaux|Crunch poulie unilatéral": 3,
    "Abdominaux|Side crunch": 3,

    # ═══════════════════ AVANT-BRAS (10) ═══════════════════
    "Avant-bras|Extension poignet": 5,
    "Avant-bras|Curl poignet barre": 4,
    "Avant-bras|Curl poignet haltères": 5,
    "Avant-bras|Extension poignet haltères": 8,
    "Avant-bras|Farmer's walk": 2,
    "Avant-bras|Curl inversé barre": 5,
    "Avant-bras|Curl poignet poulie": 8,
    "Avant-bras|Curl poignet avec élastique": 3,
    "Avant-bras|Wrist roller": 3,
    "Avant-bras|Pince de force": 3,

    # ═══════════════════ CARDIO (15) ═══════════════════
    "Cardio|Course à pied": 4,
    "Cardio|Vélo stationnaire": 4,
    "Cardio|Rameur": 4,
    "Cardio|Corde à sauter": 4,
    "Cardio|Natation": 4,
    "Cardio|Elliptique": 4,
    "Cardio|Tapis de course": 4,
    "Cardio|Marche rapide": 4,
    "Cardio|Burpees": 4,
    "Cardio|Jumping jacks": 4,
    "Cardio|Battle rope": 4,
    "Cardio|Kettlebell swing": 4,
    "Cardio|Box jump": 4,
    "Cardio|Sprint": 4,
    "Cardio|HIIT": 4,
}

VALEUR_DEFAUT = 5  # utilisée pour tout exercice absent du dict ci-dessus
# ═══════════════════════════════════════════════════════════════
# EXERCICES DE BASE
# ═══════════════════════════════════════════════════════════════
EXERCICES = {
    # ═══════════════════ PECTORAUX (25) ═══════════════════
    "Pectoraux|Développé couché barre": ("Pectoraux", "Barre", "Composé", "adduction"),
    "Pectoraux|Développé couché haltères": ("Pectoraux", "Haltères", "Composé", "adduction"),
    "Pectoraux|Développé incliné barre": ("Pectoraux", "Barre", "Composé", "tucked"),
    "Pectoraux|Développé incliné haltères": ("Pectoraux", "Haltères", "Composé", "tucked"),
    "Pectoraux|Développé décliné barre": ("Pectoraux", "Barre", "Composé", "adduction"),
    "Pectoraux|Développé décliné haltères": ("Pectoraux", "Haltères", "Composé", "adduction"),
    "Pectoraux|Écarté couché haltères": ("Pectoraux", "Haltères", "Isolation", "adduction"),
    "Pectoraux|Écarté incliné haltères": ("Pectoraux", "Haltères", "Isolation", "adduction"),
    "Pectoraux|Écarté poulie vis-à-vis": ("Pectoraux", "Poulie", "Isolation", "adduction"),
    "Pectoraux|Écarté poulie haute": ("Pectoraux", "Poulie", "Isolation", "adduction"),
    "Pectoraux|Pec deck": ("Pectoraux", "Machine", "Isolation", "adduction"),
    "Pectoraux|Développé machine convergente": ("Pectoraux", "Machine", "Composé", "adduction"),
    "Pectoraux|Pompes": ("Pectoraux", "Pas de matériel", "Composé", "tucked"),
    "Pectoraux|Pompes lestées": ("Pectoraux", "Poids du corps", "Composé", "tucked"),
    "Pectoraux|Pompes inclinées": ("Pectoraux", "Pas de matériel", "Composé", "tucked"),
    "Pectoraux|Pompes déclinées": ("Pectoraux", "Pas de matériel", "Composé", "tucked"),
    "Pectoraux|Dips": ("Pectoraux", "Poids du corps", "Composé", "tucked"),
    "Pectoraux|Dips lestés": ("Pectoraux", "Poids du corps", "Composé", "tucked"),
    "Pectoraux|Développé couché prise serrée": ("Pectoraux", "Barre", "Composé", "tucked"),
    "Pectoraux|Pull-over haltère": ("Pectoraux", "Haltères", "Isolation", "adduction"),
    "Pectoraux|Pull-over barre": ("Pectoraux", "Barre", "Isolation", "adduction"),
    "Pectoraux|Svend press": ("Pectoraux", "Haltères", "Isolation", "adduction"),
    "Pectoraux|Pompes diamant": ("Pectoraux", "Pas de matériel", "Composé", "tucked"),
    "Pectoraux|Développé avec élastique": ("Pectoraux", "Élastique", "Composé", "adduction"),
    "Pectoraux|Landmine press": ("Pectoraux", "Barre", "Composé", "adduction"),
    "Pectoraux|Développé couché prise serrée": ("Pectoraux", "Barre", "Composé", "extension"),

    # ═══════════════════ DOS (25) ═══════════════════
    "Dos|Tractions pronation": ("Dos", "Poids du corps", "Composé", "tirage_frontal"),
    "Dos|Tractions supination": ("Dos", "Poids du corps", "Composé", "tirage_frontal"),
    "Dos|Tractions neutres": ("Dos", "Poids du corps", "Composé", "tirage_sagittal"),
    "Dos|Tractions lestées": ("Dos", "Poids du corps", "Composé", "tirage_frontal"),
    "Dos|Tirage vertical poitrine": ("Dos", "Machine", "Composé", "tirage_frontal"),
    "Dos|Tirage vertical nuque": ("Dos", "Machine", "poulie", "tirage_frontal"),
    "Dos|Tirage vertical prise serrée": ("Dos", "Machine", "Composé", "tirage_sagittal"),
    "Dos|Tirage horizontal": ("Dos", "Machine", "Composé", "tirage_scapula"),
    "Dos|Tirage horizontal prise serrée": ("Dos", "Machine", "Composé", "tirage_sagittal"),
    "Dos|Rowing barre": ("Dos", "Barre", "Composé", "tirage_sagittal"),
    "Dos|Rowing barre supination": ("Dos", "Barre", "Composé", "tirage_sagittal"),
    "Dos|Rowing haltère unilatéral": ("Dos", "Haltères", "Composé", "tirage_sagittal"),
    "Dos|Rowing T-bar": ("Dos", "Barre", "Composé", "tirage_scapula"),
    "Dos|Rowing machine": ("Dos", "Machine", "Composé", "tirage_scapula"),
    "Dos|Rowing poulie basse": ("Dos", "Poulie", "Composé", "tirage_sagittal"),
    "Dos|Pull-over poulie haute": ("Dos", "Poulie", "Isolation", "tirage_sagittal"),
    "Dos|Soulevé de terre": ("Dos", "Barre", "Composé", "tirage_lombaire"),
    "Dos|Soulevé de terre sumo": ("Dos", "Barre", "Composé", "tirage_lombaire"),
    "Dos|Soulevé de terre roumain": ("Dos", "Barre", "Composé", "tirage_lombaire"),
    "Dos|Hyperextensions lombaires": ("Dos", "Poids du corps", "Isolation", "tirage_lombaire"),
    "Dos|Shrug barre": ("Dos", "Barre", "Isolation", "tirage_scapula"),
    "Dos|Shrug haltères": ("Dos", "Haltères", "Isolation", "tirage_scapula"),
    "Dos|Face pull": ("Dos", "Poulie", "Isolation", "tirage_scapula"),
    "Dos|Tirage bras tendus": ("Dos", "Poulie", "Isolation", "tirage_frontal"),
    "Dos|Superman": ("Dos", "Pas de matériel", "Isolation", "tirage_sagittal"),

    # ═══════════════════ ÉPAULES (25) ═══════════════════
    "Épaules|Développé militaire barre": ("Épaules", "Barre", "Composé", "press_epaule"),
    "Épaules|Développé militaire haltères": ("Épaules", "Haltères", "Composé", "press_epaule"),
    "Épaules|Développé Arnold": ("Épaules", "Haltères", "Composé", "press_epaule"),
    "Épaules|Développé machine": ("Épaules", "Machine", "Composé", "press_epaule"),
    "Épaules|Développé nuque haltères": ("Épaules", "Haltères", "Composé", "press_epaule"),
    "Épaules|Développé push-press": ("Épaules", "Barre", "Composé", "press_epaule"),
    "Épaules|Élévations latérales haltères": ("Épaules", "Haltères", "Isolation", "elevation_laterale"),
    "Épaules|Élévations latérales poulie": ("Épaules", "Poulie", "Isolation", "elevation_laterale"),
    "Épaules|Élévations latérales penché": ("Épaules", "Haltères", "Isolation", "elevation_laterale"),
    "Épaules|Élévations frontales haltères": ("Épaules", "Haltères", "Isolation", "elevation_laterale"),
    "Épaules|Élévations frontales barre": ("Épaules", "Barre", "Isolation", "elevation_laterale"),
    "Épaules|Élévations frontales poulie": ("Épaules", "Poulie", "Isolation", "elevation_laterale"),
    "Épaules|Oiseau haltères": ("Épaules", "Haltères", "Isolation", "elevation_laterale"),
    "Épaules|Oiseau poulie": ("Épaules", "Poulie", "Isolation", "elevation_laterale"),
    "Épaules|Oiseau machine": ("Épaules", "Machine", "Isolation", "elevation_laterale"),
    "Épaules|Rowing menton barre": ("Épaules", "Barre", "Composé", "press_epaule"),
    "Épaules|Rowing menton haltères": ("Épaules", "Haltères", "Composé", "press_epaule"),
    "Épaules|Rowing menton poulie": ("Épaules", "Poulie", "Composé", "press_epaule"),
    "Épaules|Handstand push-up": ("Épaules", "Poids du corps", "Composé", "press_epaule"),
    "Épaules|Pike push-up": ("Épaules", "Pas de matériel", "Composé", "press_epaule"),
    "Épaules|L-fly poulie": ("Épaules", "Poulie", "Isolation", "elevation_laterale"),
    "Épaules|Cuban press": ("Épaules", "Haltères", "Isolation", "elevation_laterale"),
    "Épaules|Face pull élastique": ("Épaules", "Élastique", "Isolation", "elevation_laterale"),
    "Épaules|Développé avec élastique": ("Épaules", "Élastique", "Composé", "press_epaule"),
    "Épaules|Développé kettlebells": ("Épaules", "Kettlebell", "Composé", "press_epaule"),

    # ═══════════════════ BICEPS (20) ═══════════════════
    "Biceps|Curl barre": ("Biceps", "Barre", "Isolation", "curl_variant"),
    "Biceps|Curl barre EZ": ("Biceps", "Barre", "Isolation", "curl_variant"),
    "Biceps|Curl haltères supination": ("Biceps", "Haltères", "Isolation", "curl_variant"),
    "Biceps|Curl haltères marteau": ("Biceps", "Haltères", "Isolation", "curl_variant"),
    "Biceps|Curl haltères incliné": ("Biceps", "Haltères", "Isolation", "curl_variant"),
    "Biceps|Curl pupitre": ("Biceps", "Barre", "Isolation", "curl_variant"),
    "Biceps|Curl concentré": ("Biceps", "Haltères", "Isolation", "curl_variant"),
    "Biceps|Curl câble": ("Biceps", "Poulie", "Isolation", "curl_variant"),
    "Biceps|Curl câble corde": ("Biceps", "Poulie", "Isolation", "curl_variant"),
    "Biceps|Curl inversé barre": ("Biceps", "Barre", "Isolation", "curl_variant"),
    "Biceps|Curl marteau corde": ("Biceps", "Poulie", "Isolation", "curl_variant"),
    "Biceps|Curl Spider": ("Biceps", "Haltères", "Isolation", "curl_variant"),
    "Biceps|Curl 21s": ("Biceps", "Barre", "Isolation", "curl_variant"),
    "Biceps|Curl avec élastique": ("Biceps", "Élastique", "Isolation", "curl_variant"),
    "Biceps|Tractions supination": ("Biceps", "Poids du corps", "Composé", "curl_variant"),
    "Biceps|Chin-up lesté": ("Biceps", "Poids du corps", "Composé", "curl_variant"),
    "Biceps|Curl haltères en pronation": ("Biceps", "Haltères", "Isolation", "curl_variant"),
    "Biceps|Curl barre au mur": ("Biceps", "Barre", "Isolation", "curl_variant"),
    "Biceps|Curl drag": ("Biceps", "Barre", "Isolation", "curl_variant"),
    "Biceps|Curl poulie unilatéral": ("Biceps", "Poulie", "Isolation", "curl_variant"),

    # ═══════════════════ TRICEPS (20) ═══════════════════
    "Triceps|Extensions poulie corde": ("Triceps", "Poulie", "Isolation", "pushdown"),
    "Triceps|Extensions poulie barre": ("Triceps", "Poulie", "Isolation", "pushdown"),
    "Triceps|Extension poulie unilatérale": ("Triceps", "Poulie", "Isolation", "pushdown"),
    "Triceps|Extensions poulie inversée": ("Triceps", "Poulie", "Isolation", "pushdown"),
    "Triceps|Dips entre bancs": ("Triceps", "Poids du corps", "Composé", "pushdown"),
    "Triceps|Dips lestés": ("Triceps", "Poids du corps", "Composé", "pushdown"),
    "Triceps|Barre au front": ("Triceps", "Barre", "Isolation", "extension"),
    "Triceps|Extension nuque haltère": ("Triceps", "Haltères", "Isolation", "extension"),
    "Triceps|Extension nuque corde": ("Triceps", "Poulie", "Isolation", "extension"),
    "Triceps|Kickback haltère": ("Triceps", "Haltères", "Isolation", "extension"),
    "Triceps|Kickback poulie": ("Triceps", "Poulie", "Isolation", "extension"),
    "Triceps|JM Press": ("Triceps", "Barre", "Composé", "extension"),
    "Triceps|Pompes diamant": ("Triceps", "Pas de matériel", "Composé", "pushdown"),
    "Triceps|Pompes prise serrée": ("Triceps", "Pas de matériel", "Composé", "pushdown"),
    "Triceps|Extensions avec élastique": ("Triceps", "Élastique", "Isolation", "pushdown"),
    "Triceps|Dips prise serrée": ("Triceps", "Poids du corps", "Composé", "pushdown"),
    "Triceps|Extension poulie corde unilatérale": ("Triceps", "Poulie", "Isolation", "pushdown"),
    "Triceps|Barre au front EZ": ("Triceps", "Barre", "Isolation", "extension"),
    "Triceps|Tate press": ("Triceps", "Haltères", "Isolation", "extension"),
    "Triceps|Dips": ("Triceps", "Poids du corps", "Composé", "pushdown"),
    "Triceps|Dips lestés": ("Triceps", "Poids du corps", "Composé", "pushdown"),

    # ═══════════════════ Quadriceps / QUADRICEPS (30) ═══════════════════
    "Quadriceps|Squat barre": ("Quadriceps", "Barre", "Composé", "squat_pattern"),
    "Quadriceps|Squat avant (front squat)": ("Quadriceps", "Barre", "Composé", "squat_pattern"),
    "Quadriceps|Squat haltères": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),
    "Quadriceps|Squat gobelet": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),
    "Quadriceps|Squat sumo": ("Quadriceps", "Barre", "Composé", "squat_pattern"),
    "Quadriceps|Squat bulgare": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),
    "Quadriceps|Squat jump": ("Quadriceps", "Pas de matériel", "Pliométrique", "squat_pattern"),
    "Quadriceps|Pistol squat": ("Quadriceps", "Pas de matériel", "Composé", "squat_pattern"),
    "Quadriceps|Presse à cuisses": ("Quadriceps", "Machine", "Composé", "squat_pattern"),
    "Quadriceps|Presse à cuisses unilatérale": ("Quadriceps", "Machine", "Composé", "squat_pattern"),
    "Quadriceps|Hack squat": ("Quadriceps", "Machine", "Composé", "squat_pattern"),
    "Quadriceps|Fentes marchées haltères": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),
    "Quadriceps|Fentes bulgares": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),
    "Quadriceps|Fentes avant": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),
    "Quadriceps|Fentes reculées": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),
    "Quadriceps|Fentes latérales": ("Quadriceps", "Haltères", "Isolation", "squat_pattern"),
    "Quadriceps|Step-up sur banc": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),
    "Quadriceps|Leg extension": ("Quadriceps", "Machine", "Isolation", "extension_Quadriceps"),
    "Quadriceps|Leg extension unilatérale": ("Quadriceps", "Machine", "Isolation", "extension_Quadriceps"),
    "Quadriceps|Sissy squat": ("Quadriceps", "Pas de matériel", "Isolation", "extension_Quadriceps"),
    "Quadriceps|Wall sit": ("Quadriceps", "Pas de matériel", "Isolation", "extension_Quadriceps"),
    "Quadriceps|Box squat": ("Quadriceps", "Barre", "Composé", "squat_pattern"),
    "Quadriceps|Squat Zercher": ("Quadriceps", "Barre", "Composé", "squat_pattern"),
    "Quadriceps|Squat avec élastique": ("Quadriceps", "Élastique", "Composé", "squat_pattern"),
    "Quadriceps|Squat pistolet assisté": ("Quadriceps", "Pas de matériel", "Composé", "squat_pattern"),
    "Quadriceps|Fente avec kettlebell": ("Quadriceps", "Kettlebell", "Composé", "squat_pattern"),
    "Quadriceps|Squat kettlebell": ("Quadriceps", "Kettlebell", "Composé", "squat_pattern"),
    "Quadriceps|Air squat": ("Quadriceps", "Pas de matériel", "Composé", "squat_pattern"),
    "Quadriceps|Jump squat": ("Quadriceps", "Pas de matériel", "Pliométrique", "squat_pattern"),
    "Quadriceps|Split squat": ("Quadriceps", "Haltères", "Composé", "squat_pattern"),

    # ═══════════════════ ISCHIOS (20) ═══════════════════
    "Ischios|Leg curl allongé": ("Ischios", "Machine", "Isolation", "leg_curl"),
    "Ischios|Leg curl assis": ("Ischios", "Machine", "Isolation", "leg_curl"),
    "Ischios|Leg curl unilatéral": ("Ischios", "Machine", "Isolation", "leg_curl"),
    "Ischios|Leg curl debout": ("Ischios", "Machine", "Isolation", "leg_curl"),
    "Ischios|Soulevé de terre Quadriceps tendues": ("Ischios", "Barre", "Composé", "sldl_rdl"),
    "Ischios|Soulevé de terre roumain": ("Ischios", "Barre", "Composé", "sldl_rdl"),
    "Ischios|Hip hinge haltère": ("Ischios", "Haltères", "Composé", "sldl_rdl"),
    "Ischios|Nordic curl": ("Ischios", "Pas de matériel", "Isolation", "leg_curl"),
    "Ischios|Good morning": ("Ischios", "Barre", "Composé", "sldl_rdl"),
    "Ischios|Glute-ham raise": ("Ischios", "Machine", "Isolation", "leg_curl"),
    "Ischios|Leg curl avec élastique": ("Ischios", "Élastique", "Isolation", "leg_curl"),
    "Ischios|Soulevé de terre unilatéral": ("Ischios", "Haltères", "Composé", "sldl_rdl"),
    "Ischios|Hip thrust unilatéral": ("Ischios", "Haltères", "Composé", "sldl_rdl"),
    "Ischios|RDL avec haltères": ("Ischios", "Haltères", "Composé", "sldl_rdl"),
    "Ischios|RDL avec kettlebell": ("Ischios", "Kettlebell", "Composé", "sldl_rdl"),
    "Ischios|Swiss ball leg curl": ("Ischios", "Accessoire", "Isolation", "leg_curl"),
    "Ischios|Leg curl poulie": ("Ischios", "Poulie", "Isolation", "leg_curl"),
    "Ischios|Soulevé de terre roumain unilatéral": ("Ischios", "Haltères", "Composé", "sldl_rdl"),
    "Ischios|Romanian deadlift sumo": ("Ischios", "Barre", "Composé", "sldl_rdl"),
    "Ischios|Leg curl sur banc": ("Ischios", "Haltères", "Isolation", "leg_curl"),

    # ═══════════════════ FESSIERS (20) ═══════════════════
    "Fessiers|Hip thrust barre": ("Fessiers", "Barre", "Composé", "hip_thrust"),
    "Fessiers|Hip thrust haltère": ("Fessiers", "Haltères", "Composé", "hip_thrust"),
    "Fessiers|Hip thrust machine": ("Fessiers", "Machine", "Composé", "hip_thrust"),
    "Fessiers|Hip thrust unilatéral": ("Fessiers", "Haltères", "Composé", "hip_thrust"),
    "Fessiers|Pont fessier": ("Fessiers", "Pas de matériel", "Isolation", "hip_thrust"),
    "Fessiers|Pont fessier lesté": ("Fessiers", "Haltères", "Isolation", "hip_thrust"),
    "Fessiers|Kickback poulie": ("Fessiers", "Poulie", "Isolation", "hip_thrust"),
    "Fessiers|Kickback machine": ("Fessiers", "Machine", "Isolation", "hip_thrust"),
    "Fessiers|Donkey kick": ("Fessiers", "Pas de matériel", "Isolation", "hip_thrust"),
    "Fessiers|Bulgarian split squat": ("Fessiers", "Haltères", "Composé", "hip_thrust"),
    "Fessiers|Fentes marchées": ("Fessiers", "Haltères", "Composé", "hip_thrust"),
    "Fessiers|Step-up haut": ("Fessiers", "Haltères", "Composé", "hip_thrust"),
    "Fessiers|Abduction machine": ("Fessiers", "Machine", "Isolation", "abduction"),
    "Fessiers|Abduction poulie": ("Fessiers", "Poulie", "Isolation", "abduction"),
    "Fessiers|Clamshell": ("Fessiers", "Élastique", "Isolation", "abduction"),
    "Fessiers|Side-lying leg lift": ("Fessiers", "Pas de matériel", "Isolation", "abduction"),
    "Fessiers|Frog pump": ("Fessiers", "Pas de matériel", "Isolation", "hip_thrust"),
    "Fessiers|Cable pull-through": ("Fessiers", "Poulie", "Composé", "hip_thrust"),
    "Fessiers|Sumo deadlift": ("Fessiers", "Barre", "Composé", "hip_thrust"),
    "Fessiers|Hip thrust avec élastique": ("Fessiers", "Élastique", "Isolation", "hip_thrust"),

    # ═══════════════════ MOLLETS (10) ═══════════════════
    "Mollets|Mollets debout": ("Mollets", "Machine", "Isolation", "mollet"),
    "Mollets|Mollets assis": ("Mollets", "Machine", "Isolation", "mollet"),
    "Mollets|Mollets à la presse": ("Mollets", "Machine", "Isolation", "mollet"),
    "Mollets|Mollets haltère unilatéral": ("Mollets", "Haltères", "Isolation", "mollet"),
    "Mollets|Mollets debout barre": ("Mollets", "Barre", "Isolation", "mollet"),
    "Mollets|Mollets avec élastique": ("Mollets", "Élastique", "Isolation", "mollet"),
    "Mollets|Mollets sur step": ("Mollets", "Pas de matériel", "Isolation", "mollet"),
    "Mollets|Mollets sautés": ("Mollets", "Pas de matériel", "Pliométrique", "mollet"),
    "Mollets|Donkey calf raise": ("Mollets", "Machine", "Isolation", "mollet"),
    "Mollets|Mollets unilatéral poulie": ("Mollets", "Poulie", "Isolation", "mollet"),

    # ═══════════════════ ABDOMINAUX (25) ═══════════════════
    "Abdominaux|Crunch sol": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Crunch câble": ("Abdominaux", "Poulie", "Isolation", "flexion_colonne"),
    "Abdominaux|Crunch machine": ("Abdominaux", "Machine", "Isolation", "flexion_colonne"),
    "Abdominaux|Crunch lesté": ("Abdominaux", "Haltères", "Isolation", "flexion_colonne"),
    "Abdominaux|Relevé de Quadriceps suspendu": ("Abdominaux", "Poids du corps", "Isolation", "flexion_colonne"),
    "Abdominaux|Relevé de Quadriceps au sol": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Relevé de genoux suspendu": ("Abdominaux", "Poids du corps", "Isolation", "flexion_colonne"),
    "Abdominaux|V-up": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Roue abdominale": ("Abdominaux", "Accessoire", "Isolation", "flexion_colonne"),
    "Abdominaux|Planche": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Planche latérale": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Planche avec poids": ("Abdominaux", "Haltères", "Isolation", "flexion_colonne"),
    "Abdominaux|Mountain climbers": ("Abdominaux", "Pas de matériel", "Pliométrique", "flexion_colonne"),
    "Abdominaux|Russian twist": ("Abdominaux", "Haltères", "Isolation", "flexion_colonne"),
    "Abdominaux|Russian twist poulie": ("Abdominaux", "Poulie", "Isolation", "flexion_colonne"),
    "Abdominaux|Bicyclette": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Hollow body": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Dead bug": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Crunch inversé": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Dragon flag": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|L-sit": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),
    "Abdominaux|Toes to bar": ("Abdominaux", "Poids du corps", "Isolation", "flexion_colonne"),
    "Abdominaux|Gainage avec élastique": ("Abdominaux", "Élastique", "Isolation", "flexion_colonne"),
    "Abdominaux|Crunch poulie unilatéral": ("Abdominaux", "Poulie", "Isolation", "flexion_colonne"),
    "Abdominaux|Side crunch": ("Abdominaux", "Pas de matériel", "Isolation", "flexion_colonne"),

    # ═══════════════════ AVANT-BRAS (10) ═══════════════════
    "Avant-bras|Extension poignet": ("Avant-bras", "Barre", "Isolation", "curl_poignet_bas"),
    "Avant-bras|Curl poignet barre": ("Avant-bras", "Barre", "Isolation", "curl_avant_bras"),
    "Avant-bras|Curl poignet haltères": ("Avant-bras", "Haltères", "Isolation", "curl_avant_bras"),
    "Avant-bras|Extension poignet haltères": ("Avant-bras", "Haltères", "Isolation", "curl_poignet_bas"),
    "Avant-bras|Farmer's walk": ("Avant-bras", "Haltères", "Composé", "curl_avant_bras"),
    "Avant-bras|Curl inversé barre": ("Avant-bras", "Barre", "Isolation", "curl_avant_bras"),
    "Avant-bras|Curl poignet poulie": ("Avant-bras", "Poulie", "Isolation", "curl_avant_bras"),
    "Avant-bras|Curl poignet avec élastique": ("Avant-bras", "Élastique", "Isolation", "curl_avant_bras"),
    "Avant-bras|Wrist roller": ("Avant-bras", "Accessoire", "Isolation", "curl_avant_bras"),
    "Avant-bras|Pince de force": ("Avant-bras", "Accessoire", "Isolation", "curl_avant_bras"),

    # ═══════════════════ CARDIO (15) ═══════════════════
    "Cardio|Course à pied": ("Cardio", "Pas de matériel", "Cardio", "endurance"),
    "Cardio|Vélo stationnaire": ("Cardio", "Machine", "Cardio", "endurance"),
    "Cardio|Rameur": ("Cardio", "Machine", "Cardio", "endurance"),
    "Cardio|Corde à sauter": ("Cardio", "Accessoire", "Cardio", "explosivité"),
    "Cardio|Natation": ("Cardio", "Pas de matériel", "Cardio", "endurance"),
    "Cardio|Elliptique": ("Cardio", "Machine", "Cardio", "endurance"),
    "Cardio|Tapis de course": ("Cardio", "Machine", "Cardio", "endurance"),
    "Cardio|Marche rapide": ("Cardio", "Pas de matériel", "Cardio", "endurance"),
    "Cardio|Burpees": ("Cardio", "Pas de matériel", "Cardio", "explosivité"),
    "Cardio|Jumping jacks": ("Cardio", "Pas de matériel", "Cardio", "explosivité"),
    "Cardio|Battle rope": ("Cardio", "Accessoire", "Cardio", "explosivité"),
    "Cardio|Kettlebell swing": ("Cardio", "Kettlebell", "Cardio", "explosivité"),
    "Cardio|Box jump": ("Cardio", "Accessoire", "Cardio", "explosivité"),
    "Cardio|Sprint": ("Cardio", "Pas de matériel", "Cardio", "explosivité"),
    "Cardio|HIIT": ("Cardio", "Pas de matériel", "Cardio", "explosivité"),
}
MUSCLES = sorted(set(k.split("|")[0] for k in EXERCICES.keys()))
TYPES_EXO = ["Composé", "Isolation", "Pliométrique", "Cardio", "Mobilité"]
MATERIELS = ["Pas de matériel", "Barre", "Haltères", "Poulie", "Machine", "Kettlebell", "Élastique", "Poids du corps"]
EMOJI_EXO = {"Pectoraux": "🫁", "Dos": "🔙", "Épaules": "🦾", "Biceps": "💪", "Triceps": "🔨", "Quadriceps": "🦵", "Fessiers": "🍑", "Cardio": "❤️"}

# ═══════════════════════════════════════════════════════════════
# ALIMENTS
# ═══════════════════════════════════════════════════════════════
ALIMENTS_SECOURS = {
    "Viandes|Poulet blanc cuit": (165, 31, 0, 3.6, 0, 0, 74, 256, 15, 1.0, 29, 1.0, 0, 0.1),
    "Viandes|Bœuf haché 5% cuit": (155, 27, 0, 5, 0, 0, 75, 350, 18, 2.5, 25, 5.0, 0, 0.1),
    "Poissons|Saumon frais": (208, 20, 0, 13, 0, 0, 60, 380, 15, 0.8, 30, 0.6, 0, 10),
    "Poissons|Thon naturel": (110, 25, 0, 1, 0, 0, 300, 280, 15, 1.0, 30, 0.8, 0, 2),
    "Œufs & Laitiers|Œuf entier": (143, 12.5, 0.7, 10, 0, 0.4, 140, 130, 50, 1.7, 12, 1.3, 0, 2),
    "Œufs & Laitiers|Fromage blanc 0%": (45, 7.5, 4, 0.2, 0, 4, 50, 130, 90, 0.1, 10, 0.5, 1, 0),
    "Féculents|Riz blanc cuit": (130, 2.7, 28, 0.3, 0.4, 0.1, 1, 35, 10, 0.2, 12, 0.5, 0, 0),
    "Féculents|Flocons d'avoine": (370, 13, 60, 7, 10.0, 1.0, 6, 350, 55, 4.5, 130, 3.5, 0, 0),
    "Féculents|Pain complet": (250, 9, 46, 3, 6.0, 4.0, 450, 200, 50, 2.0, 60, 1.5, 0, 0),
    "Fruits|Banane": (90, 1.1, 20, 0.3, 2.6, 12.2, 1, 358, 5, 0.3, 27, 0.2, 8.7, 0),
    "Fruits|Pomme": (52, 0.3, 14, 0.2, 2.4, 10.4, 1, 107, 6, 0.1, 5, 0.1, 4.6, 0),
    "Matières grasses|Huile d'olive": (884, 0, 0, 100, 0, 0, 2, 1, 1, 0.6, 0, 0, 0, 0),
    "Matières grasses|Amandes": (580, 21, 9, 51, 12.5, 4.4, 1, 733, 269, 3.7, 270, 3.1, 0, 0),
    "Légumes|Brocoli cuit": (35, 2.4, 4, 0.4, 3.3, 1.5, 41, 293, 40, 0.7, 20, 0.4, 65, 0),
    "Légumes|Tomate": (18, 0.9, 3.5, 0.2, 1.2, 2.6, 5, 237, 10, 0.3, 11, 0.2, 14, 0),
}

def get_aliments_avec_persos(username):
    customs = load_json(CUSTOM_FOODS_FILE).get(username, {})
    base = dict(ALIMENTS_SECOURS)
    for cle, vals in customs.items():
        if cle not in base:
            v = tuple(float(x) if x else 0.0 for x in vals)
            while len(v) < 14:
                v = v + (0.0,)
            base[cle] = v[:14]
    return dict(sorted(base.items()))

def rechercher_aliment_dict(nom_aliment):
    if not nom_aliment or not nom_aliment.strip():
        return {}
    resultats = {}
    nom_norm = normaliser(nom_aliment)
    for cle, vals in ALIMENTS_SECOURS.items():
        # Sécurité : on vérifie qu'il y a bien un "|" dans la clé
        if "|" not in cle:
            continue
        try:
            cat, nom = cle.split("|", 1)
        except ValueError:
            continue
        if nom_norm in normaliser(nom):
            resultats[f"{cat} — {nom}"] = (vals, "Secours")
    return resultats

# ═══════════════════════════════════════════════════════════════
# CALCULS
# ═══════════════════════════════════════════════════════════════
def calculate_macros(weight, height, age, gender, heures_sport, goal):
    bmr = (10 * weight) + (6.25 * height) - (5 * age) + (5 if gender == "Homme" else -161)
    mult = 1.2 if heures_sport == 0 else 1.375 if heures_sport <= 2 else 1.55 if heures_sport <= 5 else 1.725 if heures_sport <= 10 else 1.9
    tdee = bmr * mult
    target = tdee - 500 if goal == "Perte de poids" else tdee + 300 if goal == "Prise de masse" else tdee
    prot_g = weight * 2.0
    lip_g = (target * 0.25) / 9
    gluc_g = max(0, (target - (prot_g * 4) - (lip_g * 9)) / 4)
    micros = {"fibres": 30, "sucres": 50, "sodium": 2000, "potassium": 3500, "calcium": 900, "fer": 14, "magnesium": 375, "zinc": 11, "vitamine_c": 110, "vitamine_d": 15}
    return {"calories": round(target), "proteines": round(prot_g), "glucides": round(gluc_g), "lipides": round(lip_g), "micros": micros}

def calculate_sleep_score(bedtime, wake_time):
    bed_dt = datetime.datetime.combine(datetime.date.today(), bedtime)
    wake_dt = datetime.datetime.combine(datetime.date.today(), wake_time)
    if wake_dt < bed_dt:
        wake_dt += datetime.timedelta(days=1)
    dur_min = (wake_dt - bed_dt).total_seconds() / 60
    sd = 60 if 540 <= dur_min <= 600 else 55 if 600 < dur_min <= 660 else max(0, 55 - ((dur_min - 660) / 2)) if dur_min > 660 else max(0, 50 + (dur_min - 480) / 6) if dur_min >= 480 else max(0, 35 + (dur_min - 420) / 4) if dur_min >= 420 else max(0, dur_min / 30)
    sc = 20 if 20 <= bedtime.hour <= 21 else 18 if bedtime.hour == 22 else 12 if bedtime.hour == 23 else 8 if bedtime.hour == 0 else 5
    sl = 20 if 6 <= wake_time.hour <= 8 else 18 if wake_time.hour == 9 else 14 if wake_time.hour == 10 else 10 if wake_time.hour == 5 else 8 if wake_time.hour == 11 else 4
    score = round(sd + sc + sl, 1)
    if 540 <= dur_min <= 660 and 20 <= bedtime.hour <= 22 and 6 <= wake_time.hour <= 9:
        score = 100.0
    return round(dur_min), round(max(0, min(100, score)))

def journal_vide():
    """Retourne un journal vide avec une liste d'aliments."""
    return {
        "aliments": [],  # Liste des aliments ajoutés
        "calories": 0, "proteines": 0, "glucides": 0, "lipides": 0,
        "fibres": 0, "sucres": 0, "sodium": 0, "potassium": 0,
        "calcium": 0, "fer": 0, "magnesium": 0, "zinc": 0,
        "vitamine_c": 0, "vitamine_d": 0, "vitamine_a": 0,
        "vitamine_e": 0, "vitamine_b12": 0, "selenium": 0,
        "cuivre": 0, "manganese": 0,
    }


def recalculer_totaux_jour(journal_jour):
    VALEUR_DEFAUT = 5  # priorité par défaut pour tout exo absent de PRIORITES_EXOS
    """Recalcule les totaux à partir de la liste d'aliments."""
    totaux = journal_vide()
    totaux["aliments"] = journal_jour.get("aliments", [])
    
    for alim in totaux["aliments"]:
        for key in totaux:
            if key != "aliments":
                totaux[key] += alim.get(key, 0)
    
    # Arrondir
    for key in totaux:
        if key != "aliments":
            totaux[key] = round(totaux[key], 2)
    
    return totaux
def ajouter_aliment_journal(journal_jour, nom_aliment, qte, data_al, ratio):
    """Ajoute un aliment au journal et recalcule les totaux."""
    alim = {
        "nom": nom_aliment,
        "qte": qte,
        "calories": round(data_al[0] * ratio, 2),
        "proteines": round(data_al[1] * ratio, 2),
        "glucides": round(data_al[2] * ratio, 2),
        "lipides": round(data_al[3] * ratio, 2),
        "fibres": round(data_al[4] * ratio, 2) if len(data_al) > 4 else 0,
        "sucres": round(data_al[5] * ratio, 2) if len(data_al) > 5 else 0,
        "sodium": round(data_al[6] * ratio, 2) if len(data_al) > 6 else 0,
        "potassium": round(data_al[7] * ratio, 2) if len(data_al) > 7 else 0,
        "calcium": round(data_al[8] * ratio, 2) if len(data_al) > 8 else 0,
        "fer": round(data_al[9] * ratio, 2) if len(data_al) > 9 else 0,
        "magnesium": round(data_al[10] * ratio, 2) if len(data_al) > 10 else 0,
        "zinc": round(data_al[11] * ratio, 2) if len(data_al) > 11 else 0,
        "vitamine_c": round(data_al[12] * ratio, 2) if len(data_al) > 12 else 0,
        "vitamine_d": round(data_al[13] * ratio, 2) if len(data_al) > 13 else 0,
        "vitamine_a": round(data_al[14] * ratio, 2) if len(data_al) > 14 else 0,
        "vitamine_e": round(data_al[15] * ratio, 2) if len(data_al) > 15 else 0,
        "vitamine_b12": round(data_al[16] * ratio, 2) if len(data_al) > 16 else 0,
        "selenium": round(data_al[17] * ratio, 2) if len(data_al) > 17 else 0,
        "cuivre": round(data_al[18] * ratio, 2) if len(data_al) > 18 else 0,
        "manganese": round(data_al[19] * ratio, 2) if len(data_al) > 19 else 0,
    }
    
    if "aliments" not in journal_jour:
        journal_jour["aliments"] = []
    journal_jour["aliments"].append(alim)
    
    return recalculer_totaux_jour(journal_jour)

def barre_coloree(actuel, objectif, label, unite="", emoji=""):
    ratio = min(actuel / objectif, 1.0) if objectif > 0 else 0
    pct = (actuel / objectif * 100) if objectif > 0 else 0
    couleur = "#4A90E2" if ratio < 0.95 else "#22C55E" if ratio <= 1.2 else "#EAB308" if ratio <= 1.5 else "#EF4444"
    st.markdown(f"**{emoji} {label}** : `{round(actuel, 1)}` / `{objectif}` {unite} ({pct:.0f}%)")
    st.markdown(f'<div style="background:#333;border-radius:10px;height:14px;overflow:hidden;"><div style="background:{couleur};width:{ratio*100}%;height:100%;"></div></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# EXERCICES CUSTOM & WORKOUTS
# ═══════════════════════════════════════════════════════════════

def load_workouts(username):
    return load_json(WORKOUTS_FILE).get(username, {})

def save_workouts(username, workouts):
    all_w = load_json(WORKOUTS_FILE)
    all_w[username] = workouts
    save_json(WORKOUTS_FILE, all_w)

def load_weight_log(username):
    return load_json(WEIGHT_FILE).get(username, {})

def save_weight_log(username, weight_log):
    all_w = load_json(WEIGHT_FILE)
    all_w[username] = weight_log
    save_json(WEIGHT_FILE, all_w)
# ═══════════════════════════════════════════════════════════════
# FONCTIONS BIOMÉCANIQUES REQUISES PAR MUSCLE
# ═══════════════════════════════════════════════════════════════
FONCTIONS_REQUISES = {
    "Pectoraux": ["adduction", "tucked"],
    "Dos": ["tirage_scapula", "tirage_sagittal", "tirage_frontal", "tirage_lombaire"],
    "Épaules": ["press_epaule", "elevation_laterale"],
    "Biceps": ["curl_variant"],
    "Triceps": ["pushdown", "extension"],
    "Quadriceps": ["squat_pattern", "extension_jambes"],
    "Jambes": ["squat_pattern", "extension_jambes"],
    "Ischios": ["sldl_rdl", "leg_curl"],
    "Fessiers": ["hip_thrust"],
    "Mollets": ["mollet"],
    "Abdominaux": ["flexion_colonne"],
    "Avant-bras": ["curl_avant_bras", "curl_poignet_bas"],
    "Cardio": ["endurance"],
}

STABILITE = {
    "Machine": 10,
    "Barre": 8,
    "Poulie": 7,
    "Haltères": 5,
    "Kettlebell": 4,
    "Poids du corps": 3,
    "Élastique": 2,
    "Pas de matériel": 1,
    "Accessoire": 1,
}




def generer_programme_biomecanique(username, duree_min, materiel_dispo, muscles_choisis, muscles_prioritaires=None, cardio_params=None):
    """Génère un programme en sélectionnant le meilleur exercice pour chaque fonction requise."""
    muscles_prioritaires = muscles_prioritaires or []
    tous_exos = get_all_exercises(username)
    
    if "Full Body" in muscles_choisis:
        muscles_choisis = [
            "Pectoraux", "Dos", "Épaules", "Quadriceps",
            "Ischios", "Fessiers", "Abdominaux", "Biceps", "Triceps"
        ]
    
    # 1. Filtrer les exercices par matériel disponible
    exos_dispo = {}
    print(f"Muscles: {muscles_choisis}")
    print(f"Matériel: {materiel_dispo}")
    print(f"Nb total exercices: {len(tous_exos)}")
    for cle, data in tous_exos.items():
        muscle, equip, typ, fonction = data
        if muscle not in muscles_choisis:
            continue
        if equip not in materiel_dispo and equip != "Pas de matériel":
            continue
        
        if muscle not in exos_dispo:
            exos_dispo[muscle] = {}
        if fonction not in exos_dispo[muscle]:
            exos_dispo[muscle][fonction] = []
        
        valeur_exo = valeur_exercice(cle, typ, equip)
        prioritaire = muscle in muscles_prioritaires
        
        exos_dispo[muscle][fonction].append({
            "cle": cle,
            "nom": cle.split("|", 1)[1],
            "muscle": muscle,
            "equip": equip,
            "type": typ,
            "fonction": fonction,
            "score": valeur_exo * 10 + (5 if prioritaire else 0),
            "valeur": valeur_exo,
        })
    
    # Trier chaque fonction : meilleur score en premier
    for muscle in exos_dispo:
        for fonction in exos_dispo[muscle]:
            exos_dispo[muscle][fonction].sort(key=lambda x: -x["score"])
    
    # 2. Sélectionner UN exercice par fonction requise
    selection = []
    for muscle in muscles_choisis:
        fonctions_req = FONCTIONS_REQUISES.get(muscle, [])
        for fonction in fonctions_req:
            if muscle in exos_dispo and fonction in exos_dispo[muscle]:
                if exos_dispo[muscle][fonction]:
                    # Cas spécial : cardio → choisir l'exercice selon la préférence
                    if muscle == "Cardio" and cardio_params and "type" in cardio_params:
                        type_pref = cardio_params["type"].lower()
                        candidats = exos_dispo[muscle][fonction]
                        match_pref = None

                        for c in candidats:
                            nom_lower = c["nom"].lower()
                            if "course" in type_pref or "hiit" in type_pref or "sprint" in type_pref:
                                if "course" in nom_lower or "sprint" in nom_lower or "corde" in nom_lower:
                                    match_pref = c
                                    break
                            elif "vélo" in type_pref or "velo" in type_pref:
                                if "vélo" in nom_lower or "velo" in nom_lower:
                                    match_pref = c
                                    break
                            elif "rameur" in type_pref or "rame" in type_pref:
                                if "rameur" in nom_lower or "rame" in nom_lower:
                                    match_pref = c
                                    break
                            elif "natation" in type_pref:
                                if "natation" in nom_lower or "nage" in nom_lower:
                                    match_pref = c
                                    break
                            elif "marche" in type_pref:
                                if "marche" in nom_lower or "course" in nom_lower:
                                    match_pref = c
                                    break
                            elif "elliptique" in type_pref:
                                if "elliptique" in nom_lower:
                                    match_pref = c
                                    break

                        if match_pref:
                            selection.append(match_pref.copy())
                        else:
                            selection.append(candidats[0].copy())
                    else:
                        best = exos_dispo[muscle][fonction][0]
                        selection.append(best.copy())
    if not selection:
        return {
            "exercices": [],
            "duree_demandee": duree_min,
            "duree_estimee": 0,
            "nb_series": 0,
        }
    
    # 3. Estimer le temps
    def estimer_temps(exos, nb_series):
        temps = 0
        for ex in exos:
            if ex["muscle"] == "Cardio":
                duree_cardio = 20
                if cardio_params and "duree" in cardio_params:
                    duree_cardio = cardio_params["duree"]
                temps += duree_cardio
            else:
                repos = 180 if ex["type"] == "Composé" else 90
                temps += nb_series * (45 + repos) / 60
        return temps
    
    # 4. Essayer 3 séries, puis 2, puis 1
    for nb_series in [3, 2, 1]:
        temps = estimer_temps(selection, nb_series)
        if temps <= duree_min:
            for ex in selection:
                ex["series"] = 1 if ex["muscle"] == "Cardio" else nb_series
                if ex["muscle"] == "Cardio":
                    duree_cardio = 20
                    if cardio_params and "duree" in cardio_params:
                        duree_cardio = cardio_params["duree"]
                    ex["reps"] = duree_cardio
                else:
                    ex["reps"] = 6 if ex["type"] == "Composé" else 8
                ex["repos"] = 0 if ex["muscle"] == "Cardio" else (180 if ex["type"] == "Composé" else 90)
                ex["poids"] = 0.0
                ex["is_cardio"] = (ex["muscle"] == "Cardio")
                ex["cardio_params"] = cardio_params if ex["muscle"] == "Cardio" else None
            return {
                "exercices": selection,
                "duree_demandee": duree_min,
                "duree_estimee": round(temps),
                "nb_series": nb_series,
            }
    
    # 5. Si même avec 1 série c'est trop long, retirer les non prioritaires
    while len(selection) > 1:
        temps = estimer_temps(selection, 1)
        if temps <= duree_min:
            break
        non_prio = [e for e in selection if e["muscle"] not in muscles_prioritaires]
        if not non_prio:
            break
        non_prio.sort(key=lambda x: x["score"])
        selection.remove(non_prio[0])
        for ex in selection:
            ex["series"] = 1 if ex["muscle"] == "Cardio" else nb_series
            if ex["muscle"] == "Cardio":
                duree_cardio = 20
                if cardio_params and "duree" in cardio_params:
                    duree_cardio = cardio_params["duree"]
                ex["reps"] = duree_cardio
            else:
                ex["reps"] = 6 if ex["type"] == "Composé" else 8
            ex["repos"] = 0 if ex["muscle"] == "Cardio" else (180 if ex["type"] == "Composé" else 90)
            ex["poids"] = 0.0
            ex["is_cardio"] = (ex["muscle"] == "Cardio")
            ex["cardio_params"] = cardio_params if ex["muscle"] == "Cardio" else None
    return {
        "exercices": selection,
        "duree_demandee": duree_min,
        "duree_estimee": round(temps),
        "nb_series": 1,
    }

# ═══════════════════════════════════════════════════════════════
# CSS GLOBAL (thème sombre)
# ═══════════════════════════════════════════════════════════════
# ═══════════════════════════════════════════════════════════════
# RECHERCHE ANSES (Ciqual)
# ═══════════════════════════════════════════════════════════════
import sqlite3
from pathlib import Path

CIQUAL_DB_PATH = Path.home() / ".ciqual" / "ciqual.db"

def initialiser_ciqual():
    """Télécharge/met à jour la base ANSES si nécessaire."""
    try:
        from ciqual_mcp.data_loader import initialize_database
        initialize_database()
        return True
    except ImportError:
        return False
    except Exception:
        return False


# Initialiser au démarrage
if "ciqual_initialized" not in st.session_state:
    st.session_state["ciqual_initialized"] = initialiser_ciqual()
# ═══════════════════════════════════════════════════════════════
# RECHERCHE ANSES (via fichier Excel Ciqual)
# ═══════════════════════════════════════════════════════════════
import pandas as pd

CIQUAL_EXCEL_PATH = "data/Table Ciqual 2025_FR_2025_11_03.xlsx"

@st.cache_data(ttl=3600)
def charger_ciqual():
    """Charge le fichier Excel Ciqual et normalise les noms de colonnes."""
    if not os.path.exists(CIQUAL_EXCEL_PATH):
        return None
    try:
        df = pd.read_excel(CIQUAL_EXCEL_PATH, sheet_name="composition nutritionnelle")
        # Normaliser les noms de colonnes : remplacer \n par espace, écraser espaces multiples
        df.columns = [
            " ".join(str(c).replace("\n", " ").split()) for c in df.columns
        ]
        return df
    except Exception as e:
        print(f"Erreur lecture Excel: {e}")
        return None


def rechercher_anses(nom_aliment, limite=15):
    """Cherche dans le fichier Excel Ciqual avec tolérance aux fautes de frappe."""
    df = charger_ciqual()
    if df is None or not nom_aliment.strip():
        return []
    
    from rapidfuzz import process, fuzz
    
    nom_norm = normaliser(nom_aliment)
    
    # Liste de tous les noms d'aliments (normalisés pour la comparaison)
    tous_les_noms = df['alim_nom_fr'].dropna().tolist()
    noms_normalises = [normaliser(str(n)) for n in tous_les_noms]
    
    # Recherche floue : trouve les noms les plus proches
    resultats_fuzzy = process.extract(
        nom_norm,
        noms_normalises,
        scorer=fuzz.partial_ratio,  # partial_ratio = tolère les sous-chaînes
        limit=limite,
        score_cutoff=65  # seuil de similarité (65% = tolère les petites fautes)
    )
    
    resultats = []
    for nom_match, score, idx in resultats_fuzzy:
        row = df.iloc[idx]
        
        def get_valeur(mots_cles, default=0.0):
            for col in df.columns:
                col_lower = col.lower()
                if all(mc.lower() in col_lower for mc in mots_cles):
                    try:
                        val = row[col]
                        if pd.isna(val):
                            continue
                        if isinstance(val, str):
                            val = val.replace(",", ".").replace("<", "").strip()
                        return float(val)
                    except (TypeError, ValueError):
                        continue
            return default
        
        valeurs = (
            get_valeur(["energie", "kcal"]),
            get_valeur(["protéines", "6.25"]),
            get_valeur(["glucides"]),
            get_valeur(["lipides"]),
            get_valeur(["fibres alimentaires"]),
            get_valeur(["sucres"]),
            get_valeur(["sodium"]),
            get_valeur(["potassium"]),
            get_valeur(["calcium"]),
            get_valeur(["fer (mg"]),
            get_valeur(["magnésium"]),
            get_valeur(["zinc"]),
            get_valeur(["vitamine c"]),
            get_valeur(["vitamine d (µg"]),
        )
        
        resultats.append({
            "nom": str(row.get("alim_nom_fr", "Inconnu")).replace("\n", " "),
            "valeurs": valeurs,
            "source": "ANSES",
            "score_fuzzy": round(score, 1),  # utile pour le debug
        })
    
    return resultats
# ═══════════════════════════════════════════════════════════════
# GESTION DES EXERCICES ET WORKOUTS
# ═══════════════════════════════════════════════════════════════
def load_custom_exercises(username):
    """Charge les exercices personnalisés de l'utilisateur."""
    all_ex = load_json(CUSTOM_EXOS_FILE)
    return all_ex.get(username, {})


def save_custom_exercises(username, exercises):
    """Sauvegarde les exercices personnalisés."""
    all_ex = load_json(CUSTOM_EXOS_FILE)
    all_ex[username] = exercises
    save_json(CUSTOM_EXOS_FILE, all_ex)


def get_all_exercises(username):
    """Retourne tous les exercices (base + persos) triés."""
    base = dict(EXERCICES)
    custom = load_custom_exercises(username)
    for cle, data in custom.items():
        if isinstance(data, dict):
            base[cle] = (
                data.get("muscle", cle.split("|")[0]),
                data.get("equip", "Autre"),
                data.get("type", "Composé"),
                data.get("fonction", "global"),
            )
    return dict(sorted(base.items(), key=lambda x: parse_aliment_key(x[0])))


def calculer_totaux_jour(user_data, date_str):
    """Retourne les totaux du jour (calories, macros, micros) à partir du journal."""
    journal = user_data.get('journal', {})
    jour = journal.get(date_str, {})
    return {k: jour.get(k, 0) for k in journal_vide().keys() if k != "aliments"}
