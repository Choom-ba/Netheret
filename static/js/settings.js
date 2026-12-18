// Accessibility settings: saved on this device and applied on every page
const SETTINGS = ["large-text", "high-contrast", "reduce-motion", "dyslexia-font"];   // the 4 checkbox ids

for (const name of SETTINGS) {
    // localStorage only saves text, so "on" is saved as the word "true"
    // Every page: switch the class on <html> if this setting was saved as on
    const on = localStorage.getItem(name) === "true";
    document.documentElement.classList.toggle(name, on);

    // Settings page only: show the saved choice, and save changes
    const box = document.getElementById(name);
    if (box) {
        box.checked = on;
        box.addEventListener("change", function () {
            localStorage.setItem(name, box.checked);
            document.documentElement.classList.toggle(name, box.checked);
        });
    }
}