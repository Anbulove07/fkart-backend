function getToken() {
  return localStorage.getItem("token");
}

if (!getToken()) {
  window.location.href = "/login";
}

async function loadCart() {
  const res = await fetch("/api/cart", {
    headers: { Authorization: getToken() }
  });

  if (!res.ok) {
    alert("Session expired");
    localStorage.clear();
    window.location.href = "/login";
    return;
  }

  const data = await res.json();
  const table = document.getElementById("cart-table");

  table.innerHTML = `
    <tr>
      <th>Food</th>
      <th>Qty</th>
      <th>Subtotal</th>
    </tr>
  `;

  data.items.forEach(i => {
    table.innerHTML += `
      <tr>
        <td>${i.food_name}</td>
        <td>${i.quantity}</td>
        <td>₹ ${i.subtotal}</td>
      </tr>
    `;
  });
  updateCartCount();

}

loadCart();


async function clearCart() {
  await fetch("/api/cart/clear", {
    method: "POST",
    headers: { Authorization: getToken() }
  });
  loadCart();
}
