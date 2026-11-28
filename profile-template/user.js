// Starment Browser - cau hinh giao dien Zen-style (tu dong ap dung lan dau chay).

user_pref("toolkit.legacyUserProfileCustomizations.stylesheets", true);
user_pref("sidebar.verticalTabs", true);
user_pref("browser.uidensity", 1);
user_pref("browser.tabs.drawInTitlebar", true);
user_pref("browser.toolbars.bookmarks.visibility", "never");
user_pref("browser.startup.homepage", "about:home");
user_pref("browser.newtabpage.enabled", true);
user_pref("browser.tabs.firefox-view", false);
// Bo qua man hinh chao/privacy lan dau.
user_pref("browser.startup.homepage_override.mstone", "ignore");
user_pref("datareporting.policy.dataSubmissionPolicyBypassNotification", true);

// Cho phep cai extension, ke ca XPI khong ky (ban Nightly).
user_pref("xpinstall.signatures.required", false);
user_pref("extensions.autoDisableScopes", 0);
user_pref("extensions.enabledScopes", 15);
user_pref("extensions.pocket.enabled", false);

// Giao dien toi theo phong cach Zen.
user_pref("layout.css.prefers-color-scheme.content-override", 2);
user_pref("browser.theme.dark", true);
