// Show / hide password button
const password = document.getElementById("password"); 
const showButton = document.getElementById("show-password"); 

if (showButton) {
    showButton.addEventListener("click", () => {
        if (password.type === "password") {
            password.type = "text";
            showButton.textContent = "Hide";
            showButton.setAttribute("aria-pressed", "true");
        } else {
            password.type = "password";
            showButton.textContent = "Show";
            showButton.setAttribute("aria-pressed", "false");
        }
    });
}