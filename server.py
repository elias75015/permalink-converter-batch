# backend Flask minimal
# server.py

from flask import Flask, render_template, request, send_file
import tempfile
import subprocess
from pathlib import Path

app = Flask(__name__)


# =========================================================
# HOME
# =========================================================

@app.route("/")
def home():

    return render_template("index.html")

# =========================================================
# API CONVERT
# =========================================================

@app.route("/api/convert", methods=["POST"])
def convert():

    uploaded_file = request.files.get("file")

    raw_input = request.form.get("raw_input", "").strip()

    with tempfile.TemporaryDirectory() as tmp:

        tmp = Path(tmp)

        # -----------------------------------------------------
        # INPUT
        # -----------------------------------------------------

        if uploaded_file:

            ext = Path(uploaded_file.filename).suffix

            input_file = tmp / f"input{ext}"

            uploaded_file.save(input_file)

        else:

            input_file = tmp / "input.txt"

            input_file.write_text(
                raw_input,
                encoding="utf-8"
            )

        # -----------------------------------------------------
        # SCRIPT PYTHON
        # -----------------------------------------------------

        import sys

        # dossier du projet
        project_root = Path(__file__).parent.resolve()
        
        # chemin absolu du script
        script_path = project_root / "convert_permalinks_list.py"

        result = subprocess.run(
            [
                sys.executable,
                str(script_path),
                str(input_file)
            ],
            cwd=tmp,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:

            return result.stderr, 500

        # -----------------------------------------------------
        # OUTPUT
        # -----------------------------------------------------

        output_file = tmp / "cartes_gouv_permalinks.csv"

        if not output_file.exists():

            return "CSV de sortie introuvable", 500

        return send_file(
            output_file,
            as_attachment=True,
            download_name="cartes_gouv_permalinks.csv",
            mimetype="text/csv"
        )

import os

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port
    )
