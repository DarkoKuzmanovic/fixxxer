import os
import subprocess
from .base import BaseFix, Action

class PlasmaFixes(BaseFix):
    name = "KDE Plasma"
    description = "Fixes for KDE Plasma desktop environment."
    
    def get_actions(self) -> list[Action]:
        return [
            Action(
                name="Restart Plasmashell",
                description="Restarts the plasmashell process without logging out.",
                callback=self.restart_shell
            ),
            Action(
                name="Clear Folder View Cache",
                description="Deletes the desktop applet config (resets icons/wallpaper).",
                callback=self.clear_cache
            )
        ]

    def restart_shell(self):
        yield "[bold cyan]Restarting plasmashell...[/]\n"
        try:
            subprocess.run(
                ["systemctl", "--user", "restart", "plasma-plasmashell"], 
                capture_output=True, text=True, check=True
            )
            yield "[bold green]Success:[/] Restarted plasmashell successfully."
        except subprocess.CalledProcessError as e:
            yield f"[bold red]Error:[/] Failed to restart plasmashell.\nDetail: {e.stderr}"

    def clear_cache(self):
        path = os.path.expanduser("~/.config/plasma-org.kde.plasma.desktop-appletsrc")
        yield f"[bold cyan]Checking for cache at {path}...[/]\n"
        if os.path.exists(path):
            try:
                os.remove(path)
                yield f"[bold green]Success:[/] Deleted {path}.\n[bold yellow]Note:[/] You should restart plasmashell now to see the changes."
            except Exception as e:
                yield f"[bold red]Error:[/] Failed to delete cache file.\nDetail: {str(e)}"
        else:
            yield "[bold yellow]Info:[/] Cache file does not exist. Nothing to delete."

