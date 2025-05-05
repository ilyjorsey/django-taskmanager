document.addEventListener('DOMContentLoaded', function() {
    const modalTrigger = document.getElementById("trigger");
    const modalBackground = document.querySelector(".modalBackground");
    const modalClose = document.querySelector(".modalClose");
    const bodyElementHTML = document.body;

    function toggleBodyScroll(lock) {
        if (lock) {
            bodyElementHTML.style.overflow = "hidden";
            bodyElementHTML.style.paddingRight = "15px";
        } else {
            bodyElementHTML.style.overflow = "";
            bodyElementHTML.style.paddingRight = "";
        }
    }

    modalTrigger.addEventListener("click", function() {
        modalBackground.style.display = "flex";
        toggleBodyScroll(true);
    });

    modalClose.addEventListener("click", function() {
        modalBackground.style.display = "none";
        toggleBodyScroll(false);
    });

    modalBackground.addEventListener("click", function(event) {
        if (event.target === modalBackground) {
            modalBackground.style.display = "none";
            toggleBodyScroll(false);
        }
    });
});