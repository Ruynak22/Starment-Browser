/* This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at http://mozilla.org/MPL/2.0/. */

// Branding-specific preferences for Starment Browser.
// Không trỏ về máy chủ cập nhật của Mozilla/Nightly.

pref("startup.homepage_override_url", "");
pref("startup.homepage_welcome_url", "");
pref("startup.homepage_welcome_url.additional", "");

// Tắt hoàn toàn cập nhật tự động cho đến khi bạn thiết lập máy chủ riêng.
pref("app.update.enabled", false);
pref("app.update.auto", false);
pref("app.update.url.manual", "https://starment.local/update");
pref("app.update.url.details", "https://starment.local/release-notes");
pref("app.update.interval", 86400);
pref("app.update.promptWaitTime", 86400);
pref("app.update.checkInstallTime.days", 2);
pref("app.update.badgeWaitTime", 0);

// Vô hiệu hoá Mozilla Account / Sync UI không cần thiết.
pref("identity.fxaccounts.enabled", false);
pref("services.sync.enabled", false);
pref("services.sync.engine.bookmarks", false);
pref("services.sync.engine.history", false);
pref("services.sync.engine.passwords", false);
