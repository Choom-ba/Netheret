// Phone menu: the Menu button shows and hides the menus on small screens
const menuButton = document.getElementById("menu-button");
const page = document.documentElement;

// Tell the CSS that JavaScript works. Without it the menus just stay open
page.classList.add("menu-ready");

// aria-expanded tells screen readers if the menu is open or closed
function setMenu(open) {
    page.classList.toggle("menu-open", open);
    menuButton.setAttribute("aria-expanded", open);
}

menuButton.addEventListener("click", () => {
    setMenu(!page.classList.contains("menu-open"));
});

// The Escape key closes the menu and goes back to the button
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && page.classList.contains("menu-open")) {
        setMenu(false);
        menuButton.focus();
    }
});
