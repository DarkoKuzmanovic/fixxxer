# AI Agents Information

This project is built to be easily understood and extended by AI coding agents (like Antigravity, Cursor, or GitHub Copilot).

## Project Structure

- `main.py`: The entry point and Textual TUI definition. It handles the sidebar navigation and output logging.
- `fixes/`: Directory containing "Fix" modules.
  - `base.py`: Contains the `BaseFix` abstract class and `Action` dataclass. All new fix categories must inherit from `BaseFix`.
  - `__init__.py`: Registry for `AVAILABLE_FIXES`. New fix instances must be added here to appear in the UI.
- `setup.sh`: Bash script to automate venv creation and dependency installation.
- `CHANGELOG.md`: Tracks all versioned changes and feature updates.

## Extending Fixxxer

To add a new category of fixes:

1. Create a new file in `fixes/your_module.py`.
2. Inherit from `BaseFix`.
3. Implement `get_actions()` returning a list of `Action` objects.
4. Use `self.app.call_from_thread()` if you need to update the UI from a background worker, or return a generator to stream output line-by-line.
5. Register your class in `fixes/__init__.py`.

## Design Patterns

- **Streaming Output**: Fixes should ideally be generators that `yield` strings to allow for real-time terminal streaming in the `RichLog`.
- **Privilege Escalation**: Use `pkexec` for commands requiring sudo. It triggers a GUI auth prompt, which prevents the terminal-based TUI from hanging on a hidden password prompt.
- **Asynchronous Execution**: The UI uses Textual's `@work` decorator to run fix callbacks in separate threads, keeping the interface responsive during long-running tasks.
