import sys
import csv
from pathlib import Path
from urllib.parse import urlparse
import requests

# -------------------------------------------------------------------
# HELP
# -------------------------------------------------------------------
HELP_TEXT = """
===========================================================
Conversion Geoportail -> cartes.gouv.fr
===========================================================

USAGE

1. Liste directe
----------------
python convert.py "url1 url2 url3"

2. Fichier TXT
---------------
python convert.py liens.txt

Contenu attendu :
url1 url2 url3

3. Fichier CSV
---------------
python convert.py liens.csv

CSV attendu :
- une URL par ligne
- une seule colonne
- avec ou sans en-tête

Exemple :

permalien_gp
"https://www.geoportail.gouv.fr/carte?c=2.49,46.82..."
"https://www.geoportail.gouv.fr/carte?c=6.12,43.06..."

OPTIONS

help
----
python convert.py help

ou

python convert.py --help

SORTIE

Le script génère :
cartes_gouv_permalinks.csv

Format :
- une colonne
- une URL par ligne

===========================================================
"""

# -------------------------------------------------------------------
# Normalisation permalink Geoportail
# -------------------------------------------------------------------
def normalize_permalink(value):

    if not value:
        return ""

    value = value.strip()

    if value.startswith("?c="):
        return "https://www.geoportail.gouv.fr/carte" + value

    if value.startswith("carte?"):
        return "https://www.geoportail.gouv.fr/" + value

    if value.startswith("c="):
        return "https://www.geoportail.gouv.fr/carte?" + value

    if value.startswith("http://") or value.startswith("https://"):
        return value

    return "https://www.geoportail.gouv.fr/carte?" + value.lstrip("?")

# -------------------------------------------------------------------
# Conversion Geoportail -> cartes.gouv.fr
# -------------------------------------------------------------------
def fetch_cartes_permalink(permalink):

    if not permalink:
        return ""

    try:

        permalink = normalize_permalink(permalink)

        parsed = urlparse(permalink)

        path_and_query = parsed.path

        if parsed.query:
            path_and_query += "?" + parsed.query

        separator = "&" if "?" in path_and_query else "?"

        fetch_url = (
            "https://www.geoportail.gouv.fr"
            + path_and_query
            + separator
            + "i=1"
        )

        response = requests.get(fetch_url, timeout=20)

        if response.status_code != 200:
            print(f"Erreur HTTP {response.status_code} : {fetch_url}")
            return ""

        converted = response.text.strip()

        converted = converted.replace("fromgpp=1", "")

        return converted

    except Exception as e:
        print(f"Erreur conversion permalink : {e}")
        return ""

# -------------------------------------------------------------------
# Lecture des entrées
# Supporte :
#
# 1. Liste directe :
#    "url1 url2 url3"
#
# 2. TXT :
#    url1 url2 url3
#
# 3. CSV :
#    une URL par ligne
# -------------------------------------------------------------------
def load_input(source):

    path = Path(source)

    # ---------------------------------------------------------------
    # FICHIER
    # ---------------------------------------------------------------
    if path.exists():

        suffix = path.suffix.lower()

        # -----------------------------------------------------------
        # TXT
        # -----------------------------------------------------------
        if suffix == ".txt":

            content = path.read_text(encoding="utf-8")

            return [
                x.strip()
                for x in content.split()
                if x.strip()
            ]

        # -----------------------------------------------------------
        # CSV
        # -----------------------------------------------------------
        elif suffix == ".csv":

            values = []

            with open(path, encoding="utf-8") as f:

                lines = f.readlines()

            for line in lines:

                value = line.strip()

                if not value:
                    continue

                # Ignore header
                if value.lower() in [
                    "permalien_gp",
                    "lay_permalien",
                    "permalien_geoportail"
                ]:
                    continue

                # Supprime les guillemets éventuels
                value = value.strip('"')

                values.append(value)

            return values

        else:
            print("Format non supporté.")
            print("Formats autorisés : .txt .csv")
            sys.exit(1)

    # ---------------------------------------------------------------
    # LISTE DIRECTE
    # ---------------------------------------------------------------
    return [
        x.strip()
        for x in source.split()
        if x.strip()
    ]

# -------------------------------------------------------------------
# EXPORT CSV
# -------------------------------------------------------------------
def export_csv(values, output_file):

    with open(output_file, "w", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        # Header
        writer.writerow(["permalink_cartes_gouv"])

        # Une URL par ligne
        for value in values:
            writer.writerow([value])

# -------------------------------------------------------------------
# MAIN
# -------------------------------------------------------------------
if __name__ == "__main__":

    # ---------------------------------------------------------------
    # HELP
    # ---------------------------------------------------------------
    if len(sys.argv) < 2:
        print(HELP_TEXT)
        sys.exit(0)

    arg = sys.argv[1].lower()

    if arg in ["help", "--help", "-h"]:
        print(HELP_TEXT)
        sys.exit(0)

    # ---------------------------------------------------------------
    # SOURCE
    # ---------------------------------------------------------------
    source = sys.argv[1]

    geoportail_urls = load_input(source)

    if not geoportail_urls:
        print("Aucun permalink trouvé.")
        sys.exit(1)

    converted_urls = []

    total = len(geoportail_urls)

    print("")
    print(f"{total} permaliens à convertir")
    print("")

    # ---------------------------------------------------------------
    # CONVERSION
    # ---------------------------------------------------------------
    for index, url in enumerate(geoportail_urls, start=1):

        print(f"[{index}/{total}] Conversion...")

        converted = fetch_cartes_permalink(url)

        converted_urls.append(converted)

    # ---------------------------------------------------------------
    # EXPORT
    # ---------------------------------------------------------------
    output_file = "cartes_gouv_permalinks.csv"

    export_csv(converted_urls, output_file)

    print("")
    print("Conversion terminée.")
    print(f"Fichier généré : {output_file}")
