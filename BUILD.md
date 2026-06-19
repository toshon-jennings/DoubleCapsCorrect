# BUILD.md -- CAps

Build instructions for all platforms.

---

## Windows (Existing)

**Source**: AutoHotkey v2 (.ahk)
**Compiler**: AutoHotkey v2 compiler (bundled with AHK installation)

**Steps**:
1. Install AutoHotkey v2 from https://www.autohotkey.com/
2. Open `CAps.ahk` in editor
3. Compile: Right-click -> Compile Script (or use `Ahk2Exe.exe`)
4. Output: `CAps.exe`

**Note**: The .ahk source is not in this repo. It needs to be recreated or recovered before any Windows rebuilds.

**Signing** (after build):
```powershell
# SHA-256 hash
Get-FileHash "CAps.exe" -Algorithm SHA256

# GPG signature
gpg --detach-sign --armor -o CAps.exe.sig CAps.exe
```

---

## macOS (Planned)

### Option A: Python (Recommended for cross-platform parity)

**Dependencies**:
```bash
pip install pynput pyperclip
```

**Pros**: Cross-platform (share code with Linux), easy to read/maintain, easy to sign
**Cons**: Requires Python runtime, not a native .app

**Build as .app**:
```bash
pip install py2app
python setup.py py2app
```

**Code signing**:
```bash
codesign --deep --force --verify --verbose --sign "Developer ID Application: Your Name" dist/CAps.app
```

**Notarization**:
```bash
xcrun notarytool submit dist/CAps.app --apple-id your@email.com --team-id XXXXX --password @keychain:AC_PASSWORD --wait
xcrun stapler staple dist/CAps.app
```

### Option B: Swift + Cocoa (Native)

**Pros**: Native macOS feel, no runtime dependency, proper menu bar app
**Cons**: macOS-only, more code, steeper learning curve

**Key APIs**:
- `NSEvent.addGlobalMonitorForEvents(matching: .keyDown)` for global hotkey
- `AXUIElementCopyAttributeValue` + `kAXSelectedTextAttribute` for reading selection
- `NSPasteboard.general` for clipboard manipulation
- `CGEvent(keyboardEventSource:virtualKey:keyDown:)` for simulating paste

### Option C: Hammerspoon (Lua scripting)

**Pros**: Extremely lightweight, popular with power users, built-in hotkey API
**Cons**: Requires Hammerspoon to be installed, Lua knowledge needed

**Example**:
```lua
hs.hotkey.bind({"cmd", "alt"}, "`", function()
  -- select all, copy, fix, paste
  hs.eventtap.keyStroke({"cmd"}, "a")
  hs.timer.usleep(100000)
  hs.eventtap.keyStroke({"cmd"}, "c")
  hs.timer.usleep(100000)
  local text = hs.pasteboard.getContents()
  -- apply regex fix
  local fixed = text:gsub("(%u%u)(%l)", function(a, b) return a:sub(1,1) .. b end)
  hs.pasteboard.setContents(fixed)
  hs.eventtap.keyStroke({"cmd"}, "v")
end)
```

### macOS Hotkey

Recommended: `Cmd + `` (backtick) to match Windows `Win + `` convention.
Alternative: `Ctrl + Shift + Alt + C` (matches Windows secondary hotkey).

### macOS Accessibility Permissions

Any solution that simulates keystrokes or reads the clipboard globally will need:
- Accessibility permission (System Preferences -> Privacy & Security -> Accessibility)
- The app must be codesigned and notarized for this to work without manual Gatekeeper overrides

---

## Linux (Planned)

### Option A: Python (Recommended for cross-platform parity)

**Dependencies**:
```bash
pip install pynput pyperclip
# or for system packages:
sudo apt install python3-pip python3-xlib
pip install pynput pyperclip
```

**X11**: Works out of the box with `pynput` + `pyperclip`
**Wayland**: `pynput` does NOT work on Wayland. Alternatives:
- `ydotool` for input simulation
- `wl-clipboard` for clipboard access
- D-Bus portal APIs for sandboxed apps

### Option B: Rust (Compiled, distributable)

**Dependencies** (Cargo.toml):
```toml
[dependencies]
rdev = "0.5"
arboard = "3.3"
```

**Pros**: Single binary, no runtime, fast
**Cons**: More code, Rust learning curve

### Option C: Shell script (X11 only, lightweight)

```bash
#!/bin/bash
# Requires: xdotool, xclip, sed
xdotool key --clearmodifiers ctrl+a
sleep 0.1
xdotool key --clearmodifiers ctrl+c
sleep 0.1
TEXT=$(xclip -o -selection clipboard)
FIXED=$(echo "$TEXT" | sed -E 's/([A-Z])([A-Z])([a-z])/\1\3/g')
echo "$FIXED" | xclip -i -selection clipboard
xdotool key --clearmodifiers ctrl+v
```

**Pros**: No dependencies beyond standard tools, trivial to audit
**Cons**: X11 only, fragile timing, no Wayland support

### Linux Hotkey

Recommended: `Ctrl + `` (backtick) or `Super + `` to match Windows convention.

### Linux Distribution Formats

Consider:
- **AppImage**: Single file, runs anywhere, no install
- **Flatpak**: Sandboxed, distro-agnostic, Flathub distribution
- **.deb**: For Debian/Ubuntu users
- **AUR package**: For Arch users (community-maintained)

---

## Core Logic (All Platforms)

The regex/pattern at the heart of CAps:

```
Pattern:  Word starts with two uppercase letters followed by lowercase
Match:    FAster, THis, COrrection, DEvice
Replace:  Faster, This, Correction, Device
```

Pseudocode:
```
function fixDoubleCaps(text):
  return text.replaceAll(/\b([A-Z])([A-Z])([a-z])/g, "$1$3")
```

The full workflow on hotkey:
1. Select all text in active window (Ctrl+A / Cmd+A)
2. Copy to clipboard (Ctrl+C / Cmd+C)
3. Read clipboard
4. Apply double-caps fix regex
5. Write fixed text to clipboard
6. Paste (Ctrl+V / Cmd+V)

---

## Trust & Verification (All Platforms)

Every release must include:
1. SHA-256 hash of each binary
2. GPG detached signature (same key: `7239 D2A1 0270 A354 8EA0  CBF0 A1F8 3168 9219 73B1`)
3. Published hash list
4. Updated `docs/Verify_Hashes_X.X.X.txt`

For macOS additionally:
- Apple code signing
- Notarization ticket stapled

---

## Directory Structure (Proposed for Multi-Platform)

```
~/caps/
  src/
    core/
      fixer.py          # Shared regex logic (Python)
      fixer.rs          # Shared regex logic (Rust, alternative)
    windows/
      CAps.ahk          # AutoHotkey source (when recovered)
    macos/
      CapsApp/          # Swift project (if going native)
      setup.py          # py2app build script
    linux/
      caps.sh           # Shell script version
      CapsApp/          # Rust project (if going native)
  dist/
    CAps-2.1.1-win.zip
    CAps-2.1.1-mac.zip  # (future)
    CAps-2.1.1-linux.AppImage  # (future)
  docs/                 # GitHub Pages + release assets
  images/               # Branding
  HANDOFF.md
  BUILD.md
  ROADMAP.md
  CONTRIBUTING.md
  CHANGELOG.md
  README.md
  LICENSE
  SECURITY.md
```
