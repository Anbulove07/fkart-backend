/* =========================
   AUTH TOKEN HELPER
========================= */
function getToken() {
  return localStorage.getItem("token");
}

/* =========================
   GLOBAL AUTH & ROLE CHECK
   (runs immediately)
========================= */
(async () => {
  const token = getToken();

  // Not logged in → go to common login
  if (!token) {
    window.location.href = "/login";
    return;
  }

  // Verify user & role
  const res = await fetch("/me", {
    headers: { Authorization: token }
  });

  if (!res.ok) {
    localStorage.clear();
    window.location.href = "/login";
    return;
  }

  const user = await res.json();

  if (user.role !== "admin") {
    alert("Access denied. Admin only.");
    window.location.href = "/dashboard";
  }
})();

/* =========================
   INGREDIENT ROW HANDLING
========================= */
function addIngredientRow(name = "", value = "", unit = "g") {
  const row = document.createElement("tr");

  row.innerHTML = `
    <td>
      <input class="ing-name" value="${name}" placeholder="Ingredient name">
    </td>
    <td>
      <input class="ing-value" type="number" value="${value}" placeholder="Qty">
    </td>
    <td>
      <select class="ing-unit">
        <option value="g">g</option>
        <option value="kg">kg</option>
        <option value="ml">ml</option>
        <option value="l">l</option>
        <option value="pcs">pcs</option>
      </select>
    </td>
    <td>
      <button class="danger" onclick="this.closest('tr').remove()">X</button>
    </td>
  `;

  row.querySelector(".ing-unit").value = unit;
  document.getElementById("ingredient-table").appendChild(row);
}

/* =========================
   BUILD INGREDIENT JSON
========================= */
function buildIngredientsJSON() {
  const ingredients = {};

  document.querySelectorAll("#ingredient-table tr").forEach(row => {
    const name = row.querySelector(".ing-name").value.trim();
    const value = Number(row.querySelector(".ing-value").value);
    const unit = row.querySelector(".ing-unit").value;

    if (name && value > 0) {
      ingredients[name] = { value, unit };
    }
  });

  return ingredients;
}

/* =========================
   SAVE FOOD (ADD / UPDATE)
========================= */
async function saveFood() {
  const token = getToken();
  if (!token) {
    window.location.href = "/login";
    return;
  }

  const nameVal = document.getElementById("name").value.trim();
  const priceVal = Number(document.getElementById("price").value);
  const categoryVal = document.getElementById("category").value;
  const ingredients = buildIngredientsJSON();

  // Frontend validation
  if (!nameVal) {
    alert("Food name is required");
    return;
  }

  if (!priceVal || priceVal <= 0) {
    alert("Valid price required");
    return;
  }

  if (!categoryVal) {
    alert("Category required");
    return;
  }

  if (Object.keys(ingredients).length === 0) {
    alert("Add at least one ingredient");
    return;
  }

  const body = {
    name: nameVal,
    price: priceVal,
    category: categoryVal,
    ingredients: ingredients
  };

  const foodId = document.getElementById("foodId").value;
  const url = foodId ? `/admin/food/${foodId}` : `/admin/food`;
  const method = foodId ? "PUT" : "POST";

  const res = await fetch(url, {
    method,
    headers: {
      "Authorization": token,
      "Content-Type": "application/json"
    },
    body: JSON.stringify(body)
  });

  const data = await res.json();

  // Session expired
  if (res.status === 401) {
    alert("Session expired. Please login again.");
    localStorage.clear();
    window.location.href = "/login";
    return;
  }

  if (!res.ok) {
    alert(data.error || "Failed to save food");
    return;
  }

  alert("Food saved successfully");
  clearForm();
  loadFoods();
}

/* =========================
   LOAD FOOD LIST
========================= */
async function loadFoods() {
  const res = await fetch("/foods");
  const foods = await res.json();

  const table = document.getElementById("food-list");
  table.innerHTML = "";

  foods.forEach(food => {
    table.innerHTML += `
      <tr>
        <td>${food.name}</td>
        <td>₹ ${food.price}</td>
        <td>${food.category}</td>
        <td>
          <button class="secondary"
            onclick='editFood(${JSON.stringify(food)})'>Edit</button>
          <button class="danger"
            onclick='deleteFood("${food.id}")'>Delete</button>
        </td>
      </tr>
    `;
  });
}

/* =========================
   EDIT FOOD
========================= */
function editFood(food) {
  document.getElementById("foodId").value = food.id;
  document.getElementById("name").value = food.name;
  document.getElementById("price").value = food.price;
  document.getElementById("category").value = food.category;

  document.getElementById("ingredient-table").innerHTML = "";

  Object.entries(food.ingredients).forEach(([k, v]) => {
    addIngredientRow(k, v.value, v.unit);
  });
}

/* =========================
   DELETE FOOD
========================= */
async function deleteFood(id) {
  const token = getToken();
  if (!token) {
    window.location.href = "/login";
    return;
  }

  if (!confirm("Delete this food item?")) return;

  const res = await fetch(`/admin/food/${id}`, {
    method: "DELETE",
    headers: { Authorization: token }
  });

  if (res.status === 401) {
    alert("Session expired. Please login again.");
    localStorage.clear();
    window.location.href = "/login";
    return;
  }

  if (!res.ok) {
    alert("Failed to delete food");
    return;
  }

  loadFoods();
}

/* =========================
   CLEAR FORM
========================= */
function clearForm() {
  document.getElementById("foodId").value = "";
  document.getElementById("name").value = "";
  document.getElementById("price").value = "";
  document.getElementById("category").value = "";
  document.getElementById("ingredient-table").innerHTML = "";
}

/* =========================
   INIT
========================= */
loadFoods();
addIngredientRow();   // start with one empty ingredient row


async function addUser() {
  await fetch("/admin/users", {
    method: "POST",
    headers: {
      Authorization: localStorage.getItem("token"),
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      email: email.value,
      password: password.value,
      role: role.value,
      expiry: "2026-01-01"
    })
  });
  loadUsers();
}
