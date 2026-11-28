/* Starment Command Bar - background */

const TODAY_MS = 12 * 60 * 60 * 1000;

function arcWindow(url) {
  return browser.windows.create({
    url,
    type: "popup",
    width: 980,
    height: 680,
    focused: true,
  });
}

browser.commands.onCommand.addListener(async (command) => {
  if (command === "open-bar") {
    await browser.windows.create({
      url: browser.runtime.getURL("panel.html"),
      type: "popup",
      width: 720,
      height: 520,
      focused: true,
    });
  } else if (command === "little-arc") {
    const [tab] = await browser.tabs.query({ active: true, currentWindow: true });
    if (tab && tab.url) await arcWindow(tab.url);
  }
});

browser.menus.create({
  id: "littlearc-link",
  title: "Little Arc: quick view link",
  contexts: ["link"],
});

browser.menus.onClicked.addListener((info) => {
  if (info.menuItemId === "littlearc-link" && info.linkUrl) {
    arcWindow(info.linkUrl);
  }
});

/* Today Tabs: nho thoi gian mo tab va dong cac tab tam sau 12h */
browser.tabs.onCreated.addListener((tab) => {
  browser.storage.local.set({ ["tab_" + tab.id]: Date.now() });
});
browser.tabs.onRemoved.addListener((tabId) => {
  browser.storage.local.remove("tab_" + tabId);
});

async function cleanupTodayTabs() {
  const now = Date.now();
  const stored = await browser.storage.local.get(null);
  const tabs = await browser.tabs.query({});
  const live = new Set(tabs.map((t) => t.id));
  const doomed = [];
  for (const [key, created] of Object.entries(stored)) {
    if (!key.startsWith("tab_")) continue;
    const id = Number(key.slice(4));
    if (!live.has(id)) {
      browser.storage.local.remove(key);
      continue;
    }
    const tab = tabs.find((t) => t.id === id);
    if (!tab || tab.pinned) continue;
    if (typeof created === "number" && now - created > TODAY_MS) doomed.push(id);
  }
  if (doomed.length) await browser.tabs.remove(doomed);
}

setInterval(cleanupTodayTabs, 30 * 60 * 1000);
cleanupTodayTabs();
