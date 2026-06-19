# CHANGELOG.md -- CAps

## v2.1.1 -- July 20205

**Windows release**

### New
- Dual EXE packaging: `CAps 2.1.1.exe` (user-friendly) and `CAps_v2.1.1.exe` (automation-friendly)
- First-run tooltip notification on launch
- About dialog with version and trust info
- Fallback ReadMe.txt for offline onboarding
- SHA-256 hashes for both executables
- GPG signatures (.sig files) for both executables using RSA-4096 key
- Public key file (`CAps_public.asc`) for independent verification
- TrustGuide documentation (online + offline versions)
- GitHub Pages trust portal with dark mode support

### Fixed
- Tooltip positioning on multi-monitor setups
- About dialog flicker on rapid launch/close

### Trust
- Toshon Jennings <toshon.tech@gmail.com>
- Fingerprint: `7239 D2A1 0270 A354 8EA0  CBF0 A1F8 3168 9219 73B1`

---

## v2.1 -- Earlier 2025

**Windows release (legacy)**

- Initial public release
- AutoHotkey v2 compiled binary
- Hotkey: Win + backtick
- Select-all -> copy -> regex fix -> paste workflow
- SHA-256 hash published

---

## v2.2 -- Planned

**Multi-platform expansion**

- macOS port (Python or Swift)
- Linux port (Python or Rust)
- Root README.md
- Source code recovery (AutoHotkey .ahk files)
- Per-platform build documentation
- Code signing for macOS (Developer ID + notarization)
- AppImage distribution for Linux
