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


document.body.addEventListener('showMessage', function (evt) {
    // Создаем временное уведомление
    const toast = document.createElement('div');
    toast.className = 'toast-message';
    toast.textContent = evt.detail.value;
    document.body.appendChild(toast);

    // Анимация появления
    setTimeout(() => {
        toast.style.opacity = '1';
        toast.style.transform = 'translateY(0)';
    }, 10);

    // Через 3 секунды удаляем уведомление
    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(-20px)';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
});
