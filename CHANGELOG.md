# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2026-02-24

### Added
- **Python Environment Fixes Category**: New tools to repair common module issues after system updates.
- **Input-Remapper Support**: Specific diagnostic and repair actions for `input-remapper` dependencies.
- **Automated Dependency Check**: Tool to verify and install missing core dependencies for Python applications.

### Changed
- Improved error handling for missing system utilities.

## [1.0.0] - 2026-02-24

### Added
- Initial release of **Fixxxer**.
- **KDE Plasma Category**: Actions to restart plasmashell and clear folder view applet cache.
- **Diagnostics Category**: Journal log analysis, display state querying, failed service detection, and boot time analysis.
- **Arch / Pacman Maintenance Category**: Mirror optimization (`reflector`), package cache cleaning (`paccache`), orphan removal, and journal log vacuuming.
- **Full System Tune-up**: Sequential execution of all maintenance tasks.
- **Real-time Streaming**: Output from terminal commands is streamed directly to the UI using background worker threads and generators.
- **Secure Privilege Escalation**: Integration with `pkexec` for graphical password prompts during root actions.
- **AI-First Documentation**: Added `AGENTS.md` to assist AI coding assistants in understanding the project structure.
