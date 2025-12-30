(function () {
  function showFlash(message) {
    const el = document.getElementById("flash");
    if (!el) return;
    el.style.display = "block";
    el.textContent = message;
  }

  async function api(url, options) {
    const res = await fetch(url, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });

    if (!res.ok) {
      let detail = "";
      try {
        const data = await res.json();
        detail = data && data.detail ? JSON.stringify(data.detail) : "";
      } catch (e) {}
      throw new Error(`Request failed (${res.status}) ${detail}`);
    }

    if (res.status === 204) return null;
    return res.json();
  }

  function statusSelect(task) {
    const sel = document.createElement("select");
    sel.innerHTML = `
      <option value="pending">pending</option>
      <option value="in_progress">in_progress</option>
      <option value="done">done</option>
    `;
    sel.value = task.status;

    sel.addEventListener("change", async () => {
      try {
        await api(`/api/tasks/${task.id}/`, {
          method: "PUT",
          body: JSON.stringify({ status: sel.value }),
        });
        showFlash("Updated");
      } catch (e) {
        showFlash(e.message);
      }
    });

    return sel;
  }

  async function loadTasks() {
    const body = document.getElementById("tasks-body");
    if (!body) return;

    try {
      const tasks = await api("/api/tasks/", { method: "GET" });
      body.innerHTML = "";

      if (!tasks.length) {
        const tr = document.createElement("tr");
        tr.innerHTML = `<td colspan="5">No tasks yet.</td>`;
        body.appendChild(tr);
        return;
      }

      for (const t of tasks) {
        const tr = document.createElement("tr");
        const due = t.due_date ? t.due_date : "";
        const desc = t.description ? t.description : "";

        const actions = document.createElement("td");
        actions.className = "right";

        const delBtn = document.createElement("button");
        delBtn.className = "btn danger small";
        delBtn.type = "button";
        delBtn.textContent = "Delete";
        delBtn.addEventListener("click", async () => {
          if (!confirm("Delete this task?")) return;
          try {
            await api(`/api/tasks/${t.id}/`, { method: "DELETE" });
            await loadTasks();
            showFlash("Deleted");
          } catch (e) {
            showFlash(e.message);
          }
        });

        actions.appendChild(delBtn);

        tr.innerHTML = `
          <td>${escapeHtml(t.title)}</td>
          <td>${escapeHtml(desc)}</td>
          <td>${escapeHtml(due)}</td>
          <td></td>
        `;

        tr.children[3].appendChild(statusSelect(t));
        tr.appendChild(actions);
        body.appendChild(tr);
      }
    } catch (e) {
      body.innerHTML = `<tr><td colspan="5">${escapeHtml(e.message)}</td></tr>`;
    }
  }

  function bindCreateForm() {
    const form = document.getElementById("task-form");
    if (!form) return;

    form.addEventListener("submit", async (ev) => {
      ev.preventDefault();

      const title = document.getElementById("title").value.trim();
      const description = document.getElementById("description").value.trim();
      const due_date = document.getElementById("due_date").value;
      const status = document.getElementById("status").value;

      try {
        await api("/api/tasks/", {
          method: "POST",
          body: JSON.stringify({
            title,
            description: description || null,
            due_date: due_date || null,
            status,
          }),
        });

        window.location.href = "/";
      } catch (e) {
        showFlash(e.message);
      }
    });
  }

  function escapeHtml(str) {
    return String(str)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;")
      .replaceAll("'", "&#039;");
  }

  window.TodoUI = { loadTasks, bindCreateForm };
})();
