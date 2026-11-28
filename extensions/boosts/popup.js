/* Starment Boosts - popup */

const [tab] = await browser.tabs.query({ active: true, currentWindow: true });
let host = "";
try { host = new URL(tab.url).hostname; } catch (e) {}
document.getElementById("host").textContent = host || "Current page";

const key = "boost_" + host;
const fields = ["bg", "fg", "font", "hide"];
const saved = await browser.storage.local.get(key);
const data = saved[key] || {};
fields.forEach((f) => (document.getElementById(f).value = data[f] || ""));

document.getElementById("apply").addEventListener("click", async () => {
  const next = {};
  fields.forEach((f) => (next[f] = document.getElementById(f).value.trim()));
  await browser.storage.local.set({ [key]: next });
  try { await browser.tabs.sendMessage(tab.id, { type: "starment-boost-apply" }); } catch (e) {}
  window.close();
});

document.getElementById("reset").addEventListener("click", async () => {
  await browser.storage.local.remove(key);
  try { await browser.tabs.sendMessage(tab.id, { type: "starment-boost-apply" }); } catch (e) {}
  window.close();
});
