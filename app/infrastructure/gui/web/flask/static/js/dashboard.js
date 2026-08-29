document.addEventListener("DOMContentLoaded", () => {

    /*
     * =========================================
     * MOBILE SIDEBAR
     * =========================================
     */

    const sidebar =
        document.getElementById("sidebar");

    const overlay =
        document.getElementById("sidebarOverlay");

    const openButton =
        document.getElementById("openSidebar");

    const closeButton =
        document.getElementById("closeSidebar");


    function openSidebar() {
        sidebar.classList.add("open");
        overlay.classList.add("active");
        document.body.style.overflow = "hidden";
    }


    function closeSidebar() {
        sidebar.classList.remove("open");
        overlay.classList.remove("active");
        document.body.style.overflow = "";
    }


    if (openButton) {
        openButton.addEventListener(
            "click",
            openSidebar
        );
    }


    if (closeButton) {
        closeButton.addEventListener(
            "click",
            closeSidebar
        );
    }


    if (overlay) {
        overlay.addEventListener(
            "click",
            closeSidebar
        );
    }


    /*
     * =========================================
     * AVAILABILITY DONUT
     * =========================================
     *
     * Values are supplied by Flask/Jinja.
     */

    const donut =
        document.getElementById(
            "availabilityDonut"
        );


    if (donut) {

        const total =
            Number(
                donut.dataset.total ||
                "{{ statistics.total_copies | default(0) }}"
            );

        const available =
            Number(
                "{{ statistics.available_copies | default(0) }}"
            );

        const borrowed =
            Number(
                "{{ statistics.borrowed_copies | default(0) }}"
            );

        if (total > 0) {

            const availableAngle =
                (available / total) * 360;

            const borrowedAngle =
                (borrowed / total) * 360;

            const availableEnd =
                availableAngle;

            const borrowedEnd =
                availableAngle +
                borrowedAngle;


            donut.style.background = `
                conic-gradient(
                    var(--available)
                    0deg
                    ${availableEnd}deg,

                    var(--borrowed)
                    ${availableEnd}deg
                    ${borrowedEnd}deg,

                    #e4e6e8
                    ${borrowedEnd}deg
                    360deg
                )
            `;

        } else {

            donut.style.background =
                "#e4e6e8";

        }

    }


    /*
     * =========================================
     * CLOSE MOBILE MENU WHEN LINK IS CLICKED
     * =========================================
     */

    const navigationLinks =
        document.querySelectorAll(
            ".sidebar .nav-item"
        );


    navigationLinks.forEach(link => {

        link.addEventListener("click", () => {

            if (
                window.innerWidth <= 760
            ) {
                closeSidebar();
            }

        });

    });


    /*
     * =========================================
     * RESPONSIVE CLEANUP
     * =========================================
     */

    window.addEventListener(
        "resize",
        () => {

            if (
                window.innerWidth > 760
            ) {
                closeSidebar();
            }

        }
    );

});