function getToken() {
  return localStorage.getItem("token");
}

async function loadUsers() {
  const res = await fetch("/admin/users", {
    headers: { Authorization: getToken() }
  });
  const users = await res.json();

  const tbody = document.getElementById("user-table");
  tbody.innerHTML = "";

  users.forEach(u => {
    tbody.innerHTML += `
      <tr>
        <td>${u.email}</td>
        <td>${u.role}</td>
        <td>${u.expiry || "-"}</td>
        <td>
          <button class="danger" onclick="deleteUser('${u.uid}')">Delete</button>
        </td>
      </tr>
    `;
  });
}

async function addUser() {
  await fetch("/admin/users", {
    method: "POST",
    headers: {
      Authorization: getToken(),
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      email: email.value,
      password: password.value,
      role: role.value,
      expiry: expiry.value
    })
  });

  loadUsers();
}

async function deleteUser(uid) {
  await fetch(`/admin/users/${uid}`, {
    method: "DELETE",
    headers: { Authorization: getToken() }
  });

  loadUsers();
}

loadUsers();
