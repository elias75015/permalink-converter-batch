// app.js

const form = document.getElementById("convertForm");

const statusBox = document.getElementById("status");

const csvBlock = document.getElementById("csvBlock");

const txtBlock = document.getElementById("txtBlock");

const rawBlock = document.getElementById("rawBlock");

const csvInput = document.getElementById("csvInput");

const txtInput = document.getElementById("txtInput");

const rawInput = document.getElementById("rawInput");

const radioInputs = document.querySelectorAll(
    'input[name="inputType"]'
);

// =========================================================
// AFFICHAGE DYNAMIQUE
// =========================================================

radioInputs.forEach(radio => {

    radio.addEventListener("change", () => {

        csvBlock.classList.add("hidden");

        txtBlock.classList.add("hidden");

        rawBlock.classList.add("hidden");

        if (radio.value === "csv") {

            csvBlock.classList.remove("hidden");
        }

        if (radio.value === "txt") {

            txtBlock.classList.remove("hidden");
        }

        if (radio.value === "raw") {

            rawBlock.classList.remove("hidden");
        }
    });
});

// =========================================================
// SUBMIT
// =========================================================

form.addEventListener("submit", async (e) => {

    e.preventDefault();

    statusBox.innerHTML = "";

    // -----------------------------------------------------
    // TYPE CHOISI
    // -----------------------------------------------------

    const selected = document.querySelector(
        'input[name="inputType"]:checked'
    );

    if (!selected) {

        statusBox.innerHTML =
            `<div class="error">
                Veuillez choisir un format d'entrée.
            </div>`;

        return;
    }

    const type = selected.value;

    const formData = new FormData();

    // -----------------------------------------------------
    // CSV
    // -----------------------------------------------------

    if (type === "csv") {

        const file = csvInput.files[0];

        if (!file) {

            statusBox.innerHTML =
                `<div class="error">
                    Veuillez sélectionner un fichier CSV.
                </div>`;

            return;
        }

        formData.append("file", file);
    }

    // -----------------------------------------------------
    // TXT
    // -----------------------------------------------------

    if (type === "txt") {

        const file = txtInput.files[0];

        if (!file) {

            statusBox.innerHTML =
                `<div class="error">
                    Veuillez sélectionner un fichier TXT.
                </div>`;

            return;
        }

        formData.append("file", file);
    }

    // -----------------------------------------------------
    // RAW
    // -----------------------------------------------------

    if (type === "raw") {

        const text = rawInput.value.trim();

        if (!text) {

            statusBox.innerHTML =
                `<div class="error">
                    Veuillez saisir les permaliens.
                </div>`;

            return;
        }

        formData.append("raw_input", text);
    }

    // -----------------------------------------------------
    // LOADING
    // -----------------------------------------------------

    const button = form.querySelector("button");

    button.disabled = true;

    button.innerText = "Conversion...";

    statusBox.innerHTML =
        `<div>
            Conversion en cours...
        </div>`;

    // -----------------------------------------------------
    // API CALL
    // -----------------------------------------------------

    try {

        const response = await fetch(
            "/api/convert",
            {
                method: "POST",
                body: formData
            }
        );

        if (!response.ok) {

            const errorText = await response.text();

            throw new Error(errorText);
        }

        // -------------------------------------------------
        // DOWNLOAD CSV
        // -------------------------------------------------

        const blob = await response.blob();

        const url = window.URL.createObjectURL(blob);

        const a = document.createElement("a");

        a.href = url;

        a.download = "cartes_gouv_permalinks.csv";

        document.body.appendChild(a);

        a.click();

        a.remove();

        window.URL.revokeObjectURL(url);

        statusBox.innerHTML =
            `<div class="success">
                Conversion terminée.
            </div>`;

    } catch (err) {

        statusBox.innerHTML =
            `<div class="error">
                ${err.message}
            </div>`;
    }

    // -----------------------------------------------------
    // RESET BUTTON
    // -----------------------------------------------------

    button.disabled = false;

    button.innerText = "Convertir";
});
