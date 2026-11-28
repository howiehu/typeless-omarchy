# Typeless 2.5.0 on Omarchy 4.5.0

On 2026-11-28 the [official Linux feed](https://typeless-static.com/desktop-release/latest-linux.yml) identified the November 20 release. The [release notes](https://www.typeless.com/help/release-notes/linux) did not list detailed changes. The 0.5.2 checker refused the installed vendor archive. The new x86_64 profile checks the three vendor modules and unique patch sites before adapting the main process, settings and answer routing.

The actual unpatched renderer attempted insertion with no eligible receiver. The patched renderer passed three routing cases. The managed About check and ordinary vendor callback branches were replayed separately. All three patched modules passed JavaScript syntax checks.

Verified on Omarchy 4.5.0-3, Hyprland 0.56.2-4 and Fcitx 5.1.23-1. After installing the candidate, the normal autostart service launched the qualified runtime. Installed-build QA passed native Wayland, vendor files and fingerprints, real GTK and cross-workspace Foot insertion with preserved input method, password/no-focus refusal and idle HUD pointer click-through.

Before restarting, the 2.2.1 process had no registered tray item. The new 2.5.0 process owned an Active StatusNotifierItem. On Omarchy 4.5 the tray places unpinned items in its drawer. Pin the official item using the tray manager to keep it visible. Pinning is a per-user preference. The Electron item ID may be shared by other Electron applications. The original loss of registration has no confirmed trigger. A fresh speech/provider cycle, tray click, watcher restart recovery and fresh-account login were not verified during this upgrade.

See [ARM Linux availability](arm-linux.md) for the vendor artifacts checked and the native qualification prerequisites.

## Tray Quit crashes on native Wayland

M10 failed on November 28, 2026. Choosing Quit from the tray terminated the Typeless 2.5.0 main process with SIGSEGV. The unmodified x86_64 vendor binary and the 0.6.0 compatibility runtime reproduced the same fault in separate offline test sessions with empty profiles. Each used native Wayland, software rendering and the same startup flags. The test sent the click to the real application's exported D-Bus menu item labeled Quit. Both Crashpad dumps matched the original desktop incident at executable offset `0x312be84`, reading address `0x1ac`. This reproduces the failure without the compatibility layer. The trigger under other rendering backends remains untested.

Run [QA case M10](qa.md#3-manual-end-to-end-gate) on subsequent builds and record the process exit status for both variants.
