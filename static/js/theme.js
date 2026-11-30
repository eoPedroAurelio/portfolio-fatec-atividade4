
document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("theme-toggle");

    if (!button) return;

    const root = document.documentElement;

    function updateButton() {
        const dark = root.dataset.theme === "dark";

        button.textContent = dark ? "☀" : "☾";
        button.setAttribute("aria-pressed", String(dark));
        button.setAttribute(
            "aria-label",
            dark ? "Ativar modo claro" : "Ativar modo escuro"
        );
    }

    button.addEventListener("click", () => {
        const next =
            root.dataset.theme === "dark" ? "light" : "dark";

        root.dataset.theme = next;

        try {
            localStorage.setItem("theme", next);
        } catch (error) {
            // O tema continua funcionando na sessão.
        }

        updateButton();
    });

    updateButton();
});

document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("theme-toggle");

    if (!button) return;

    const root = document.documentElement;

    function updateButton() {
        const dark = root.dataset.theme === "dark";

        button.textContent = dark ? "☀" : "☾";
        button.setAttribute("aria-pressed", String(dark));
        button.setAttribute(
            "aria-label",
            dark ? "Ativar modo claro" : "Ativar modo escuro"
        );
    }

    button.addEventListener("click", () => {
        const next =
            root.dataset.theme === "dark" ? "light" : "dark";

        root.dataset.theme = next;

        try {
            localStorage.setItem("theme", next);
        } catch (error) {
            // O tema continua funcionando na sessão.
        }

        updateButton();
    });

    updateButton();
});
