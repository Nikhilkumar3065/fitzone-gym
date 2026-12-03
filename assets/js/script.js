// ========================================
// FitZone Gym - JavaScript
// ========================================

document.addEventListener("DOMContentLoaded", function () {

    // Mobile Navigation

    const toggle = document.querySelector(".menu-toggle");
    const nav = document.querySelector("#navigation");

    if (toggle && nav) {

        function closeMenu() {
            nav.classList.remove("open");
            toggle.setAttribute("aria-expanded", "false");
            toggle.innerHTML = "&#9776;";
        }

        toggle.addEventListener("click", function () {

            const isOpen = nav.classList.toggle("open");

            toggle.setAttribute(
                "aria-expanded",
                String(isOpen)
            );

            toggle.innerHTML = isOpen
                ? "&times;"
                : "&#9776;";

        });

        nav.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", closeMenu);
        });

        document.addEventListener("click", function (event) {

            if (
                !nav.contains(event.target) &&
                !toggle.contains(event.target)
            ) {
                closeMenu();
            }

        });

        document.addEventListener("keydown", function (event) {

            if (event.key === "Escape") {
                closeMenu();
            }

        });

        window.addEventListener("resize", function () {

            if (window.innerWidth > 800) {
                closeMenu();
            }

        });

    }


    // Demo Membership Enquiry Form

    const form = document.getElementById("demoForm");
    const formMessage = document.getElementById("formMessage");

    if (form && formMessage) {

        form.addEventListener("submit", function (event) {

            event.preventDefault();

            if (!form.checkValidity()) {

                form.reportValidity();
                return;

            }

            formMessage.textContent =
                "Demo request received. " +
                "No data was sent and no booking was made.";

            form.reset();

        });

    }

    console.log("FitZone Gym initialized successfully.");

});