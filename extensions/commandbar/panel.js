/* Starment Command Bar - panel */

const q = document.getElementById("q");
const results = document.getElementById("results");
let matches = [];
let selected = 0;
const self = await browser.windows.getCurrent();

function esc(s) {
  return String(s || "").replace(/[&<>"]/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]
  );
}

async function refresh() {
  const value = q.value.trim().toLowerCase();
  const tabs = await browser.tabs.query({});
  matches = tabs.filter(
    (t) => !value || (t.title || "").toLowerCase().includes(value) || (t.url || "").toLowerCase().includes(value)
  );
  selected = 0;
  if (!matches.length) {
    results.innerHTML = '<div class="empty">No matching tab — press Enter to search the web.</div>';
    return;
  }
  results.innerHTML = matches
    .map(
      (t, i) => `<div class="item ${i === 0 ? "active" : ""}" data-i="${i}">
        <span class="title">${esc(t.title || t.url)}</span>
        <span class="url">${esc(t.url)}</span>
      </div>`
    )
    .join("");
  document.querySelectorAll(".item").forEach((el) => {
    el.addEventListener("click", () => activate(Number(el.dataset.i)));
  });
}

async function activate(i) {
  const tab = matches[i];
  if (!tab) return;
  await browser.windows.update(tab.windowId, { focused: true });
  await browser.tabs.update(tab.id, { active: true });
  await browser.windows.remove(self.id);
}

q.addEventListener("input", refresh);
q.addEventListener("keydown", async (e) => {
  if (e.key === "ArrowDown") {
    e.preventDefault();
    selected = Math.min(selected + 1, matches.length - 1);
    highlight();
  } else if (e.key === "ArrowUp") {
    e.preventDefault();
    selected = Math.max(selected - 1, 0);
    highlight();
  } else if (e.key === "Enter") {
    e.preventDefault();
    if (matches.length) await activate(selected);
    else if (q.value.trim()) {
      await browser.tabs.create({
        url: "https://www.google.com/search?q=" + encodeURIComponent(q.value.trim()),
      });
      await browser.windows.remove(self.id);
    }
  } else if (e.key === "Escape") {
    await browser.windows.remove(self.id);
  }
});

function highlight() {
  document.querySelectorAll(".item").forEach((el, i) => {
    el.classList.toggle("active", i === selected);
  });
}

refresh();
