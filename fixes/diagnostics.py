import subprocess
from .base import BaseFix, Action

class Diagnostics(BaseFix):
    name = "Diagnostics"
    description = "System diagnostics and logging tools."
    
    def get_actions(self) -> list[Action]:
        return [
            Action(
                name="Run Plasma Diagnostics",
                description="Fetches recent journal errors related to Wayland, KWin, DRM, or Plasma.",
                callback=self.run_plasma_diagnostics
            ),
            Action(
                name="Show Display System State",
                description="Outputs the current monitor configuration using kscreen-doctor.",
                callback=self.show_display_state
            ),
            Action(
                name="Check Failed Services",
                description="Lists all systemd units that are currently in a failed state.",
                callback=self.check_failed_services
            ),
            Action(
                name="Analyze Boot Time",
                description="Shows the top 20 slowest services during system boot.",
                callback=self.analyze_boot_time
            )
        ]

    def run_plasma_diagnostics(self):
        yield "[bold cyan]Querying journalctl...[/]\n"
        try:
            cmd = "journalctl -b 0 | grep -iE 'wayland|kwin|drm|plasma' | tail -n 50"
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.stdout.strip():
                yield result.stdout
            else:
                yield "[bold yellow]Info:[/] No relevant Wayland/KWin/DRM errors found in current boot journal."
        except Exception as e:
            yield f"[bold red]Error:[/] Failed to run diagnostics.\nDetail: {str(e)}"

    def show_display_state(self):
        yield "[bold cyan]Running kscreen-doctor...[/]\n"
        try:
            result = subprocess.run(
                ["kscreen-doctor", "-o"], 
                capture_output=True, text=True, check=True
            )
            yield result.stdout
        except FileNotFoundError:
             yield "[bold red]Error:[/] kscreen-doctor not found. Are you on a Plasma session?"
        except subprocess.CalledProcessError as e:
            yield f"[bold red]Error:[/] Failed to run kscreen-doctor.\nDetail: {e.stderr}"

    def check_failed_services(self):
        yield "[bold cyan]Checking systemctl --failed...[/]\n"
        try:
            result = subprocess.run(
                ["systemctl", "--failed", "--no-legend"],
                capture_output=True, text=True, check=True
            )
            output = result.stdout.strip()
            if not output:
                yield "[bold green]Success:[/] 0 failed units found. System is healthy!"
            else:
                yield "[bold red]Failed units detected:[/]\n"
                yield output
        except subprocess.CalledProcessError as e:
            yield f"[bold red]Error:[/] Failed to query systemd.\nDetail: {e.stderr}"

    def analyze_boot_time(self):
        yield "[bold cyan]Running systemd-analyze blame...[/]\n"
        try:
            result = subprocess.run(
                ["systemd-analyze", "blame"],
                capture_output=True, text=True, check=True
            )
            lines = result.stdout.splitlines()[:20]
            yield "[bold green]Top 20 slowest boot services:[/]\n"
            yield "\n".join(lines)
        except Exception as e:
            yield f"[bold red]Error:[/] Failed to analyze boot.\nDetail: {str(e)}"

