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
        if (password.value.length < 12) {
            passwordError.textContent = "Your password must be at least 12 characters";
            if (firstProblem === null) {
                firstProblem = password;
            }
        }

        // Stop the form being sent and jump to the first problem
        markErrors();
        if (firstProblem) {
            event.preventDefault();
            firstProblem.focus();
        }
    });
}

// Check the new request form before it is sent
const requestForm = document.getElementById("request-form");
const title = document.getElementById("title");
const description = document.getElementById("description");
const titleError = document.getElementById("title-error");
const descriptionError = document.getElementById("description-error");

if (requestForm) {
    requestForm.addEventListener("submit", (event) => {
        let firstProblem = null;

        // Clear old messages
        titleError.textContent = "";
        descriptionError.textContent = "";

        // Title check: 5 to 80 characters
        const titleValue = title.value.trim();
        if (titleValue.length < 5 || titleValue.length > 80) {
            titleError.textContent = "Give your request a short title";
            firstProblem = title;
        }

        // Description check: 20 to 2000 characters
        const descriptionValue = description.value.trim();
        if (descriptionValue.length < 20) {
            descriptionError.textContent = "Please add a little more detail (at least 20 characters)";
            if (firstProblem === null) {
                firstProblem = description;
            }
        } else if (descriptionValue.length > 2000) {
            descriptionError.textContent = "Your description must be 2000 characters or fewer";
            if (firstProblem === null) {
                firstProblem = description;
            }
        }
        // Stop the form being sent and jump to the first problem
        markErrors();
        if (firstProblem) {
            event.preventDefault();
            firstProblem.focus();
        }
    });
}

// Give every field with an error message a red border
function markErrors() {
    document.querySelectorAll(".field-error").forEach((message) => {
        const field = document.querySelector('[aria-describedby="' + message.id + '"]');

        if (field && message.textContent.trim() !== "") {
            field.setAttribute("aria-invalid", "true");
        } else if (field) {
            field.removeAttribute("aria-invalid");
        }
    });
}

markErrors();