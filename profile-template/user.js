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

// Theme theo Windows (tu dong dark/light).
user_pref("layout.css.prefers-color-scheme.content-override", 0);
user_pref("browser.theme.dark", false);
user_pref("ui.systemUsesDarkTheme", -1);

// Loai bo trai nghiem dang nhap Mozilla khong can thiet.
user_pref("identity.fxaccounts.enabled", false);
user_pref("services.sync.enabled", false);
user_pref("browser.firefox-view.feature-tour", "");
user_pref("browser.pocket.enabled", false);
