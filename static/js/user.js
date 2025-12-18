function getToken() {
  return localStorage.getItem("token");
}

if (!getToken()) {
  window.location.href = "/login";
}

/* =========================
   QUANTITY HANDLING
========================= */
let selectedQty = {};

function setQty(foodId, delta) {
  selectedQty[foodId] = (selectedQty[foodId] || 1) + delta;
  if (selectedQty[foodId] < 1) selectedQty[foodId] = 1;

  const el = document.getElementById(`qty-${foodId}`);
  if (el) el.innerText = selectedQty[foodId];
}

/* =========================
   LOAD FOODS
========================= */
async function loadFoods() {
  const res = await fetch("/foods");
  const foods = await res.json();
  allFoods = foods;        // 🔥 IMPORTANT
  renderFoods(foods);
  const grid = document.getElementById("food-grid");
  if (!grid) return;

  grid.innerHTML = "";

  foods.forEach(f => {
    grid.innerHTML += `
      <div class="card">
        <h3>${f.name}</h3>
        <p class="price">₹ ${f.price}</p>
        <p>${f.category}</p>

        <div class="qty-box">
          <button onclick="setQty('${f.id}', -1)">−</button>
          <span id="qty-${f.id}">1</span>
          <button onclick="setQty('${f.id}', 1)">+</button>
        </div>

        <button class="primary" onclick="addToCart('${f.id}')">
          Add to Cart
        </button>
      </div>
    `;
  });
}

/* =========================
   ADD TO CART
========================= */
async function addToCart(foodId) {
  let qty;

  if (bulkEnabled) {
    qty = Number(document.getElementById("bulkQty").value);
  } else {
    qty = selectedQty[foodId] || 1;
  }

  const res = await fetch("/api/cart/add", {
    method: "POST",
    headers: {
      Authorization: getToken(),
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      food_id: foodId,
      quantity: qty
    })
  });

  if (!res.ok) {
    alert("Session expired");
    localStorage.clear();
    window.location.href = "/login";
    return;
  }

  alert(`Added ${qty} item(s)`);

  updateCartCount();

}

loadFoods();

let bulkEnabled = false;

function toggleBulk() {
  bulkEnabled = document.getElementById("bulkToggle").checked;
  document.getElementById("bulkQty").disabled = !bulkEnabled;
}



let bulkQty = null;

function setBulk(q) {
  bulkQty = q;
}

function renderFoods(foods) {
  const grid = document.getElementById("food-grid");
  if (!grid) return;

  grid.innerHTML = "";

  foods.forEach(f => {
    grid.innerHTML += `
      <div class="card">
        <h3>${f.name}</h3>
        <p class="price">₹ ${f.price}</p>
        <p>${f.category}</p>

        <div class="qty-box">
          <button onclick="setQty('${f.id}', -1)">−</button>
          <span id="qty-${f.id}">1</span>
          <button onclick="setQty('${f.id}', 1)">+</button>
        </div>

        <button class="primary" onclick="addToCart('${f.id}')">
          Add to Cart
        </button>
      </div>
    `;
  });
}



let allFoods = [];

function applyFilter() {
  const q = document.getElementById("search").value.toLowerCase();
  const cat = document.getElementById("categoryFilter").value;

  const filtered = allFoods.filter(f =>
    f.name.toLowerCase().includes(q) &&
    (!cat || f.category === cat)
  );

  renderFoods(filtered);
}


