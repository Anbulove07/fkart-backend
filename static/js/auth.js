const firebaseConfig = {
  apiKey: "AIzaSyDRRvRsYBN-M2VcCt9kMd83VVc-zYx4pOI",
  authDomain: "fkart2.firebaseapp.com"
};

firebase.initializeApp(firebaseConfig);
const auth = firebase.auth();

async function login() {
  const emailEl = document.getElementById("email");
  const passwordEl = document.getElementById("password");

  const email = emailEl.value.trim();
  const password = passwordEl.value.trim();

  const cred = await auth.signInWithEmailAndPassword(email, password);
  const token = await cred.user.getIdToken(true);

  localStorage.setItem("token", token);

  const res = await fetch("/me", {
    headers: { Authorization: token }
  });

  const user = await res.json();

  if (user.role === "admin") {
    window.location.href = "/admin";
  } else {
    window.location.href = "/dashboard";
  }
}

function logout() {
  localStorage.clear();
  auth.signOut();
  window.location.href = "/login";
}


async function updateCartCount() {
  const token = localStorage.getItem("token");
  if (!token) return;

  const res = await fetch("/api/cart/count", {
    headers: { Authorization: token }
  });

  if (!res.ok) return;

  const data = await res.json();
  const badge = document.getElementById("cart-count");
  if (badge) badge.innerText = data.count;
}


async function loadUser() {
  const token = localStorage.getItem("token");
  if (!token) return;

  const res = await fetch("/me", {
    headers: { Authorization: token }
  });

  if (res.status === 403) {
    alert("Account expired. Contact admin.");
    localStorage.clear();
    window.location.href = "/login";
    return;
  }

  if (!res.ok) {
    localStorage.clear();
    window.location.href = "/login";
    return;
  }

  const user = await res.json();

  if (user.role === "admin") {
    document.getElementById("admin-links").style.display = "inline";
    document.getElementById("cart-count").style.display = "none";
  }
}

loadUser();
