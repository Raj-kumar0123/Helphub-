const container = document.getElementById('container');
const registerBtn = document.getElementById('register');
const loginBtn = document.getElementById('login');

registerBtn.addEventListener('click', () => {
    container.classList.add("active");
});

loginBtn.addEventListener('click', () => {
    container.classList.remove("active");
});


// ---------- Backend Connection ----------
const BASE_URL = "http://127.0.0.1:5000"; // Flask backend URL

// REGISTER
async function handleRegister(e) {
  e.preventDefault();
  const name = document.getElementById("reg-name").value.trim();
  const email = document.getElementById("reg-email").value.trim();
  const password = document.getElementById("reg-password").value.trim();

  if (!name || !email || !password) {
    alert("Please fill all fields.");
    return;
  }

  try {
    const res = await fetch(`${BASE_URL}/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, email, password })
    });

    const data = await res.json();
    if (res.ok) {
      alert("✅ Registration successful!");
      document.getElementById("registerForm").reset();
      container.classList.remove("active"); // Switch back to login
    } else {
      alert("❌ " + (data.error || "Registration failed"));
    }
  } catch (err) {
    console.error(err);
    alert("⚠️ Backend not running or connection error!");
  }
}

// LOGIN
async function handleLogin(e) {
  e.preventDefault();
  const email = document.getElementById("login-email").value.trim();
  const password = document.getElementById("login-password").value.trim();

  if (!email || !password) {
    alert("Enter both email & password");
    return;
  }

  try {
    const res = await fetch(`${BASE_URL}/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password })
    });

    const data = await res.json();
    if (res.ok) {
      alert(`🎉 Welcome ${data.user.name}!`);
      localStorage.setItem("user", JSON.stringify(data.user));
      // window.location.href = "dashboard.html"; // optional redirect
    } else {
      alert("❌ " + (data.error || "Invalid credentials"));
    }
  } catch (err) {
    console.error(err);
    alert("⚠️ Backend not running or connection error!");
  }
}

// ---------- Event Listeners ----------
document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("registerForm").addEventListener("submit", handleRegister);
  document.getElementById("loginForm").addEventListener("submit", handleLogin);
});
