// ===================================
// 1. Sliding/Toggle Functionality
// ===================================
const container = document.getElementById('container');
const registerBtn = document.getElementById('register');
const loginBtn = document.getElementById('login');

// Event listener for the "Sign Up" button (on the Sign In side)
if (registerBtn) {
    registerBtn.addEventListener('click', () => {
        // Adds the 'active' class to the main container to show the Sign Up form
        container.classList.add('active');
    });
}

// Event listener for the "Sign In" button (on the Sign Up side)
if (loginBtn) {
    loginBtn.addEventListener('click', () => {
        // Removes the 'active' class from the main container to show the Sign In form
        container.classList.remove('active');
    });
}

// ===================================
// 2. Signup Form Validation
// ===================================

function validateSignup(event) {
    const nameInput = document.getElementById('signup-name');
    const emailInput = document.getElementById('signup-email');

    const nameValue = nameInput.value.trim();
    const emailValue = emailInput.value.trim();

    // 1. Name Validation: Must not be empty AND must contain only letters and spaces.
    const namePattern = /^[a-zA-Z\s]+$/;

    if (nameValue === "") {
        alert("Please enter your name.");
        nameInput.focus();
        event.preventDefault(); 
        return false;
    }
    
    if (!namePattern.test(nameValue)) {
        alert("Name can only contain alphabets and spaces.");
        nameInput.focus();
        event.preventDefault();
        return false;
    }

    // 2. Email Validation: Must be in a valid format AND must end with @gmail.com.
    // The /i flag makes the check case-insensitive.
    const gmailPattern = /^[a-zA-Z0-9._-]+@gmail\.com$/i;
    
    if (!gmailPattern.test(emailValue)) {
        alert("Email must be in a valid format and end with @gmail.com (e.g., user@gmail.com).");
        emailInput.focus();
        event.preventDefault(); 
        return false;
    }
    
    // If validation is successful, prevent default submission for demonstration.
    // In a real application, you would handle the submission via fetch/AJAX here.
    alert("Validation successful! Registration process continues...");
    
    event.preventDefault(); 
    return false;
}