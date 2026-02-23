import subprocess
from .base import BaseFix, Action

class PacmanFixes(BaseFix):
    name = "Arch / Pacman Maintenance"
    description = "Maintenance tasks for Arch Linux based systems using pacman."

    def get_actions(self) -> list[Action]:
        return [
            Action(
                name="Clean Package Cache",
                description="Keeps only the last 3 versions of installed packages using paccache.",
                callback=self.clean_cache
            ),
            Action(
                name="Remove Orphaned Packages",
                description="Finds and removes unneeded dependencies.",
                callback=self.remove_orphans
            ),
            Action(
                name="Optimize Mirrors",
                description="Uses reflector to fetch and save the fastest HTTPS mirrors.",
                callback=self.optimize_mirrors
            ),
            Action(
                name="Vacuum System Logs",
                description="Limits systemd journal logs to the last 3 days to free up space.",
                callback=self.vacuum_logs
            ),
            Action(
                name="[Full System Tune-up]",
                description="Sequentially runs Mirror optimization, Cache cleaning, Orphan removal, and Log vacuuming.",
                callback=self.full_tuneup
            )
        ]


    def _run_pkexec(self, command: list[str]):
        """Helper to run a command with pkexec and stream the output."""
        yield f"[bold cyan]Running:[/] pkexec {' '.join(command)}\n"
        process = subprocess.Popen(
            ["pkexec"] + command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )
        
        for line in iter(process.stdout.readline, ''):
            if line:
                yield line
                
        process.stdout.close()
        return_code = process.wait()
        
        if return_code == 0:
            yield "\n[bold green]Success![/]"
        elif return_code in (126, 127):
            yield f"\n[bold yellow]Canceled or Auth Failed (Code {return_code})[/]"
        else:
            yield f"\n[bold red]Error (Code {return_code})[/]"

    def clean_cache(self):
        # Check if paccache is available (part of pacman-contrib)
        check = subprocess.run(["which", "paccache"], capture_output=True)
        if check.returncode != 0:
            yield "[bold red]Error:[/] 'paccache' not found. Please install `pacman-contrib`."
            return
        
        yield from self._run_pkexec(["paccache", "-r"])

    def remove_orphans(self):
        # First, query orphans
        try:
            query = subprocess.run(["pacman", "-Qtdq"], capture_output=True, text=True, check=True)
            orphans = query.stdout.strip().split("\n")
            if not orphans or not orphans[0]:
                 yield "[bold green]Info:[/] No orphaned packages found. Your system is exceptionally clean."
                 return
        except subprocess.CalledProcessError as e:
            # pacman returns 1 if no packages flow from the query
            yield "[bold green]Info:[/] No orphaned packages found."
            return

        # If orphans exist, we need spaces to pass into the pkexec list correctly
        args = ["pacman", "-Rns", "--noconfirm"] + orphans
        yield from self._run_pkexec(args)

    def optimize_mirrors(self):
        # Check for reflector
        check = subprocess.run(["which", "reflector"], capture_output=True)
        if check.returncode != 0:
            yield "[bold red]Error:[/] 'reflector' not found. Please install `reflector`."
            return
            
        args = ["reflector", "--latest", "10", "--protocol", "https", "--sort", "rate", "--save", "/etc/pacman.d/mirrorlist"]
        yield from self._run_pkexec(args)

    def vacuum_logs(self):
        """Vacuum systemd journal logs."""
        yield from self._run_pkexec(["journalctl", "--vacuum-time=3d"])

    def full_tuneup(self):
        """Runs all maintenance tasks sequentially."""
        yield "[bold magenta]=== Starting Full System Tune-up ===[/]\n"
        
        yield "\n[bold yellow][1/4] Optimizing Mirrors...[/]\n"
        yield from self.optimize_mirrors()
        
        yield "\n[bold yellow][2/4] Cleaning Package Cache...[/]\n"
        yield from self.clean_cache()
        
        yield "\n[bold yellow][3/4] Removing Orphaned Packages...[/]\n"
        yield from self.remove_orphans()
        
        yield "\n[bold yellow][4/4] Vacuuming System Logs...[/]\n"
        yield from self.vacuum_logs()
        
        yield "\n[bold magenta]=== Full System Tune-up Complete! ===[/]\n"


