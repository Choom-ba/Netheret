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

// Check the login form before it is sent
const form = document.getElementById("login-form");
const email = document.getElementById("email");
const emailError = document.getElementById("email-error");
const passwordError = document.getElementById("password-error");

if (form) {
    form.addEventListener("submit", (event) => {
        let firstProblem = null;

        // Clear old messages
        emailError.textContent = "";
        passwordError.textContent = "";

        // Email checks 
        const emailValue = email.value.trim();
        if (emailValue === "") {
            emailError.textContent = "Enter your email address";
            firstProblem = email;
        } else if (!emailValue.includes("@") || !emailValue.includes(".") || emailValue.length > 254) {
            emailError.textContent = "Enter an email address like name@company.co.uk";
            firstProblem = email;
        }

        // Password check
        if (password.value.trim().length < 12) {
            passwordError.textContent = "Your password must be at least 12 characters";
            if (firstProblem === null) {
                firstProblem = password;
            }
        }

        // Stop the form being sent and jump to the first problem
        if (firstProblem) {
            event.preventDefault();
            firstProblem.focus();
        }
    });
}