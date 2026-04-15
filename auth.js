function login() {
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const message = document.getElementById("message");

    // Basic validation
    if (!email || !password) {
        message.innerText = "Please enter email and password";
        message.style.color = "red";
        return;
    }

    // Send request to Flask backend
    fetch("/login", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            email: email,
            password: password
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            message.innerText = "Login successful!";
            message.style.color = "green";
        } else {
            message.innerText = data.message;
            message.style.color = "red";
        }
    })
    .catch(error => {
        console.error("Error:", error);
        message.innerText = "Something went wrong";
        message.style.color = "red";
    });
}