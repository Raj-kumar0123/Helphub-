document.getElementById('victim-form').addEventListener('submit', async function (e) {
  e.preventDefault();

  const payload = {
    name: document.getElementById('name').value,
    location: document.getElementById('location').value,
    contact: document.getElementById('contact').value,
    help_type: document.getElementById('help_type').value
  };

  try {
    const res = await fetch("http://127.0.0.1:5000/submit_victim", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await res.json();
    if (data.success) {
      alert("✅ Victim added successfully!");
      document.getElementById('victim-form').reset();
    } else {
      alert("❌ Error: " + data.error);
    }
  } catch (err) {
    alert("⚠️ Network error: " + err.message);
  }
});
