function generatePassword() {
    const length = 12;
    const charset = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()";
    let password = "";
    for (let i = 0, n = charset.length; i < length; ++i) {
        password += charset.charAt(Math.floor(Math.random() * n));
    }

    const password1 = document.getElementById("id_password1");
    const password2 = document.getElementById("id_password2");

    if (password1 && password2) {
        password1.value = password;
        password2.value = password;
    }

    navigator.clipboard.writeText(password).then(function() {
        alert("Пароль сгенерирован и скопирован в буфер обмена:\n" + password);
    }, function(err) {
        alert("Пароль сгенерирован:\n" + password + "\n(не удалось скопировать в буфер)");
    });
}