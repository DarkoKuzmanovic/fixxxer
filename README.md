# fixxxer [v1.1.0]

Fixxxer is a simple TUI (Textual User Interface) tool designed to resolve common Linux glitches, specifically tailored for KDE Plasma and Arch-based systems.

## Features

- **KDE Plasma Fixes**: Restart plasmashell and clear folder view caches.
- **System Diagnostics**: Quick access to relevant journal logs and display system states.
- **Python Environment Fixes**: Repair missing modules (like `pkg_resources`) and check dependencies for tools like `input-remapper`.
- **Arch / Pacman Maintenance**: Clean package cache, remove orphaned packages, and optimize mirrors with real-time output streaming.
- **Root-Safe Actions**: Uses `pkexec` for actions requiring elevated privileges, ensuring the TUI remains responsive.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/quzma/fixxxer.git
   cd fixxxer
   ```

2. Run the setup script:
   ```bash
   ./setup.sh
   ```

   This will create a virtual environment, install dependencies, and start the application.

## Simple Usage

Navigate the sidebar using your mouse or keyboard. Press `c` to clear logs and `q` to quit.

## Requirements

- Python 3.x
- `textual`
- `pkexec` (for root actions)
- `pacman-contrib` (for `paccache`)
- `reflector` (for mirror optimization)
