
const input = document.getElementById("number-input");
const baseSelect = document.getElementById("base-select");
const convertButton = document.getElementById("convert-button");
const clearButton = document.getElementById("clear-button");
const errorMessage = document.getElementById("error-message");

const resultElements = {
    binary: document.getElementById("binary"),
    octal: document.getElementById("octal"),
    decimal: document.getElementById("decimal"),
    hexadecimal: document.getElementById("hexadecimal"),
};

function showError(message) {
    errorMessage.textContent = message;
}

function clearError() {
    showError("");
}

function resetResults() {
    Object.values(resultElements).forEach(element => {
        element.textContent = "Waiting...";
        element.classList.add("placeholder");
    });
}

function displayResults(data) {
    Object.entries(resultElements).forEach(([key, element]) => {
        element.textContent = data[key];
        element.classList.remove("placeholder");
    });
}

async function convertNumber() {
    const value = input.value.trim();
    const base = Number(baseSelect.value);

    clearError();

    if (!value) {
        showError("Please enter a number first.");
        input.focus();
        return;
    }

    convertButton.disabled = true;
    convertButton.querySelector("span:first-child").textContent =
        "Converting...";

    try {
        const response = await fetch("/api/convert", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            body: JSON.stringify({
                value,
                base,
            }),
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Conversion failed.");
        }

        displayResults(data);

    } catch (error) {
        resetResults();

        if (error instanceof TypeError) {
            showError("Unable to connect to the conversion server.");
        } else {
            showError(error.message);
        }

    } finally {
        convertButton.disabled = false;
        convertButton.querySelector("span:first-child").textContent =
            "Convert number";
    }
}

convertButton.addEventListener("click", convertNumber);

input.addEventListener("keydown", event => {
    if (event.key === "Enter") {
        convertNumber();
    }
});

clearButton.addEventListener("click", () => {
    input.value = "";
    clearError();
    resetResults();
    input.focus();
});

document.querySelectorAll("[data-copy]").forEach(button => {
    button.addEventListener("click", async () => {
        const key = button.dataset.copy;
        const value = resultElements[key].textContent;

        if (!value || value === "Waiting...") {
            showError("Convert a number before copying.");
            return;
        }

        try {
            await navigator.clipboard.writeText(value);

            const originalText = button.textContent;
            button.textContent = "Copied ✓";

            window.setTimeout(() => {
                button.textContent = originalText;
            }, 1200);

        } catch {
            showError("Clipboard access is unavailable.");
        }
    });
});
