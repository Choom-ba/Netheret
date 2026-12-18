// Checks the forms in the browser, so mistakes show straight away.
// app.py checks everything again, because JavaScript can be switched off.
// This file loads on every page, so each part first checks that its form is there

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
const categoryError = document.getElementById("category-error");
const canWorkError = document.getElementById("can_work-error");
// Only on the staff version of the form
const customer = document.getElementById("customer_id");
const customerError = document.getElementById("customer-error");

if (requestForm) {
    requestForm.addEventListener("submit", (event) => {
        let firstProblem = null;

        // Clear old messages
        categoryError.textContent = "";
        canWorkError.textContent = "";
        titleError.textContent = "";
        descriptionError.textContent = "";

        // Customer check, for staff
        if (customer) {
            customerError.textContent = "";
            if (customer.value === "") {
                customerError.textContent = "Choose the customer";
                firstProblem = customer;
            }
        }

        // Radio button checks: one answer chosen in each group
        if (requestForm.querySelector('input[name="category"]:checked') === null) {
            categoryError.textContent = "Choose what the problem is about";
            if (firstProblem === null) {
                firstProblem = requestForm.querySelector('input[name="category"]');
            }
        }

        if (requestForm.querySelector('input[name="can_work"]:checked') === null) {
            canWorkError.textContent = "Choose Yes, Slowly or No";
            if (firstProblem === null) {
                firstProblem = requestForm.querySelector('input[name="can_work"]');
            }
        }

        // Title check: 5 to 80 characters
        const titleValue = title.value.trim();
        if (titleValue.length < 5 || titleValue.length > 80) {
            titleError.textContent = "Give your request a short title";
            if (firstProblem === null) {
                firstProblem = title;
            }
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