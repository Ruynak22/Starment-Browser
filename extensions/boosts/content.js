/* Starment Boosts - content script */

async function applyBoost() {
  const host = location.hostname;
  const key = "boost_" + host;
  const saved = await browser.storage.local.get(key);
  const data = saved[key] || {};

  let style = document.getElementById("starment-boost-style");
  if (!style) {
    style = document.createElement("style");
    style.id = "starment-boost-style";
    document.documentElement.appendChild(style);
  }

  const rules = [];
  if (data.bg) rules.push(`html,body{background:${data.bg} !important;}`);
  if (data.fg) rules.push(`html,body{color:${data.fg} !important;}`);
  if (data.font) rules.push(`html,body{font-family:${data.font} !important;}`);
  if (data.hide) rules.push(`${data.hide}{display:none !important;}`);
  style.textContent = rules.join("\n");
}

browser.storage.onChanged.addListener((changes) => {
  if (Object.keys(changes).some((k) => k.startsWith("boost_"))) applyBoost();
});
browser.runtime.onMessage.addListener((msg) => {
  if (msg && msg.type === "starment-boost-apply") applyBoost();
});
applyBoost();
