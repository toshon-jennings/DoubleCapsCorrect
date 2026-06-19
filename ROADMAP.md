# ROADMAP.md -- CAps

## v2.1.1 (Current -- July 2025)

Windows release. AutoHotkey v2 compiled binary.
- Double-caps clipboard correction
- Dual EXE (user-friendly + automation)
- GPG-signed binaries, SHA-256 hashes
- First-run tooltip + onboarding
- GitHub Pages trust portal

---

## v2.2 (Next)

### Source Code Recovery
- [ ] Recover or recreate the AutoHotkey v2 source (.ahk) and commit it to `src/windows/`
- [ ] Extract/preserve v2.1 legacy source from `legacy/v2.1/README.md` docs

### Root README
- [ ] Create a proper `README.md` at repo root
  - What CAps does
  - Platform support matrix
  - Download links
  - Build from source instructions
  - Trust & verification summary
  - Contributing link

### macOS Port
- [ ] Evaluate approach: Python (cross-platform) vs. Swift (native) vs. Hammerspoon (lightweight)
- [ ] Implement core fixer logic
- [ ] Implement global hotkey listener
- [ ] Implement select-all -> copy -> fix -> paste workflow
- [ ] System tray / menu bar icon
- [ ] First-run onboarding tooltip
- [ ] Codesign with Apple Developer ID
- [ ] Notarize with Apple
- [ ] Build .dmg or .zip distribution
- [ ] GPG sign the binary
- [ ] Update GitHub Pages site with macOS download
- [ ] Update verify page with macOS hashes/signatures

### Linux Port
- [ ] Evaluate approach: Python (X11) vs. Rust (native) vs. shell script (lightweight)
- [ ] Implement core fixer logic
- [ ] Implement global hotkey listener
- [ ] Implement select-all -> copy -> fix -> paste workflow
- [ ] System tray icon
- [ ] X11 support (primary)
- [ ] Wayland support (stretch goal, requires different APIs)
- [ ] Distribution format: AppImage (primary), .deb, Flatpak
- [ ] GPG sign the binary
- [ ] Update GitHub Pages site with Linux download
- [ ] Update verify page with Linux hashes/signatures

---

## v2.3 (Future)

### Feature: Real-Time Correction
- Correct double-caps as the user types (not just on hotkey)
- Requires per-keystroke monitoring instead of clipboard-based approach
- Higher complexity; needs careful debouncing

### Feature: Per-App Exclusions
- Let users disable CAps in specific apps
- Useful for code editors, terminal, etc.

### Feature: Configuration File
- Customizable hotkey
- Customizable correction rules
- Exclusion list
- Location: `~/.config/caps/config.json` (macOS/Linux), `%AppData%\CAps\config.json` (Windows)

### Feature: OpenTimestamps
- Blockchain-anchored proof-of-existence for releases
- Planned since v2.1.1 but not yet implemented

### Feature: Windows Store / Homebrew / APT
- Distribute via package managers for easier installation
- Homebrew formula for macOS
- APT repo or PPA for Linux
- Windows Store (requires MSIX packaging)

---

## Platform Support Matrix

| Feature                  | Windows | macOS | Linux X11 | Linux Wayland |
|--------------------------|---------|-------|-----------|---------------|
| Double-caps fix          | 2.1.1   | 2.2   | 2.2       | 2.3?          |
| Hotkey activation        | 2.1.1   | 2.2   | 2.2       | 2.3?          |
| System tray/menu bar     | 2.1.1   | 2.2   | 2.2       | 2.3?          |
| First-run onboarding     | 2.1.1   | 2.2   | 2.2       | 2.3?          |
| GPG signing             | 2.1.1   | 2.2   | 2.2       | 2.3?          |
| Apple code signing       | N/A     | 2.2   | N/A       | N/A           |
| Notarization             | N/A     | 2.2   | N/A       | N/A           |
| AppImage distribution    | N/A     | N/A   | 2.2       | 2.2?          |
| Real-time correction     | ---     | ---   | ---       | 2.3           |
| Config file              | ---     | ---   | ---       | 2.3?          |
| OpenTimestamps           | ---     | ---   | ---       | 2.3?          |
