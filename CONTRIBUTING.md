# CONTRIBUTING.md -- CAps

## Welcome

Thanks for your interest in CAps. This is an open-source project (GNU AGPL v3) and contributions are welcome.

---

## How to Contribute

### Reporting Bugs

1. Check existing issues first
2. Open a new issue with:
   - CAps version
   - OS and version
   - Steps to reproduce
   - Expected vs. actual behavior

### Requesting Features

Open an issue with the `enhancement` label. Describe:
- What you want to do
- Why it matters
- Any implementation ideas

### Code Contributions

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Make your changes
4. Test on your platform
5. Commit with clear messages
6. Push and open a Pull Request

---

## Development Setup

### Prerequisites

- **Windows**: AutoHotkey v2 (for Windows builds)
- **macOS**: Python 3.10+ or Xcode 15+ (for Swift builds)
- **Linux**: Python 3.10+ or Rust 1.70+

### Project Structure

See `BUILD.md` for detailed build instructions per platform.

### Core Logic

The heart of CAps is a simple regex. All platforms share the same correction logic:

```
Match:    Word boundary + two uppercase + one lowercase
Pattern:  \b([A-Z])([A-Z])([a-z])
Replace:  Keep first uppercase, drop second, keep lowercase
```

Example transformations:
```
FAster   -> Faster
THis     -> This
COrrection -> Correction
DEvice   -> Device
```

---

## Platform-Specific Notes

### macOS
- Requires Accessibility permissions for global hotkey + paste simulation
- Must be codesigned to avoid Gatekeeper warnings
- Notarization required for distribution outside the App Store
- See `BUILD.md` for signing instructions

### Linux
- X11: Use `pynput` + `pyperclip` (Python) or `xdotool` + `xclip` (shell)
- Wayland: Input simulation is restricted; consider `ydotool` or D-Bus portals
- Test on both GNOME and KDE if possible

### Windows
- AutoHotkey v2 required for builds
- Source .ahk files go in `src/windows/`
- Compile with Ahk2Exe

---

## Trust & Security

- All releases must be GPG-signed with the project key
- SHA-256 hashes must be published alongside binaries
- Security vulnerabilities: report privately to `toshon.tech@gmail.com` (do NOT open public issues)
- See `SECURITY.md` for full policy

---

## Code Style

- Keep it simple and readable
- Comment non-obvious logic
- Match existing patterns in the codebase
- Prefer clarity over cleverness

---

## License

By contributing, you agree that your contributions will be licensed under the GNU Affero General Public License v3 (AGPLv3).
