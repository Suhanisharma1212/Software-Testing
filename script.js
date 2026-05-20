document.getElementById("loginBtn").addEventListener("click", function() {
    const u = document.getElementById("username").value;
    const p = document.getElementById("password").value;
    const m = document.getElementById("msg");
    
    if (u === "admin" && p === "nicsi123") {
        m.style.color = "green";
        m.innerText = "Login Successful!";
    } else {
        m.style.color = "red";
        m.innerText = "Invalid Credentials!";
    }
});