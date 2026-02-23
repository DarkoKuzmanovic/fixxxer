from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Label, RichLog, Button
from textual.containers import Container, VerticalScroll
from textual import work
from fixes import AVAILABLE_FIXES
import os
import time
from rich.text import Text

class FixxxerApp(App):
    CSS = """
    Screen {
        layout: vertical;
    }
    
    #main-container {
        layout: horizontal;
        height: 1fr;
    }
    
    #sidebar {
        width: 30%;
        height: 1fr;
        border-right: solid green;
        padding-right: 1;
        padding-left: 1;
    }
    
    #content {
        width: 70%;
        height: 1fr;
        padding: 1;
    }
    
    .category-title {
        background: $boost;
        padding: 1;
        padding-left: 2;
        text-style: bold;
        width: 100%;
        margin-top: 1;
    }
    
    .action-button {
        width: 100%;
        margin-top: 1;
    }
    
    RichLog {
        height: 1fr;
        border: solid green;
        background: $surface;
    }
    """
    
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("c", "clear_log", "Clear Log"),
        ("s", "save_output", "Save Output"),
        ("y", "copy_output", "Copy Output")
    ]
    
    last_output: str = ""
    
    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Container(id="main-container"):
            with VerticalScroll(id="sidebar"):
                for category in AVAILABLE_FIXES:
                    yield Label(category.name, classes="category-title")
                    for action in category.get_actions():
                        btn = Button(action.name, id=f"btn_{id(action)}", classes="action-button")
                        # Attach callback and description to the button for easy execution
                        btn._action_callback = action.callback
                        btn._action_desc = action.description
                        btn.tooltip = action.description
                        yield btn
            with Container(id="content"):
                yield RichLog(id="log", wrap=True, highlight=True, markup=True)
        yield Footer()

    def on_mount(self) -> None:
        self.title = "Fixxxer"
        self.sub_title = "The Ultimate Linux Glitch Resolver [v1.0.0]"
        log = self.query_one(RichLog)
        log.write("[bold green]Welcome to Fixxxer![/]")
        log.write("Select an action from the sidebar to begin.\n")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button = event.button
        log = self.query_one(RichLog)
        
        if hasattr(button, "_action_callback"):
            log.write(f"\n[bold yellow]Executing:[/] {button.label}")
            log.write(f"[italic]{button._action_desc}[/]")
            button.disabled = True
            self.execute_action(button, log)

    @work(exclusive=True, thread=True)
    def execute_action(self, button: Button, log: RichLog) -> None:
        try:
            result = button._action_callback()
            if hasattr(result, '__iter__') and not isinstance(result, str):
                full_output = []
                for chunk in result:
                    clean_line = chunk.rstrip('\\n')
                    self.app.call_from_thread(log.write, clean_line)
                    full_output.append(clean_line)
                self.last_output = "\\n".join(Text.from_markup(line).plain for line in full_output)
            else:
                self.app.call_from_thread(log.write, result)
                self.last_output = Text.from_markup(result).plain
        except Exception as e:
            self.app.call_from_thread(log.write, f"[bold red]Critical Error:[/] {str(e)}")
            self.last_output = f"Critical Error: {str(e)}"
        finally:
            def re_enable():
                button.disabled = False
            self.app.call_from_thread(re_enable)


    def action_clear_log(self) -> None:
        """Clear the RichLog when "c" is pressed."""
        self.query_one(RichLog).clear()
        
    def action_save_output(self) -> None:
        """Save the last output to a file in the home directory."""
        if not self.last_output:
            self.query_one(RichLog).write("[bold yellow]Info:[/] No output to save yet.")
            return
            
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filename = os.path.expanduser(f"~/fixxxer-output-{timestamp}.txt")
        try:
            with open(filename, "w") as f:
                f.write(self.last_output)
            self.query_one(RichLog).write(f"[bold green]Saved output to:[/] {filename}")
        except Exception as e:
            self.query_one(RichLog).write(f"[bold red]Failed to save output:[/] {str(e)}")

    def action_copy_output(self) -> None:
        """Copy the last output to the clipboard."""
        if not self.last_output:
            self.query_one(RichLog).write("[bold yellow]Info:[/] No output to copy yet.")
            return
            
        self.copy_to_clipboard(self.last_output)
        self.query_one(RichLog).write("[bold green]Success:[/] Copied last output to clipboard!")

if __name__ == "__main__":
    app = FixxxerApp()
    app.run()
