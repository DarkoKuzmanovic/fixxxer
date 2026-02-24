import subprocess
from .base import BaseFix, Action

class PythonModuleFixes(BaseFix):
    name = "Python Environment Fixes"
    description = "Repairs common Python environment issues caused by system updates."

    def get_actions(self) -> list[Action]:
        return [
            Action(
                name="Fix 'pkg_resources' Missing",
                description="Installs python-setuptools to fix 'ModuleNotFoundError: No module named pkg_resources'.",
                callback=self.fix_pkg_resources
            ),
            Action(
                name="Check Missing Dependencies (input-remapper)",
                description="Verifies if all required packages for input-remapper are installed.",
                callback=self.check_input_remapper_deps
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

    def fix_pkg_resources(self):
        yield "[bold cyan]Checking for python-setuptools...[/]\n"
        check = subprocess.run(["pacman", "-Qs", "python-setuptools"], capture_output=True, text=True)
        if "local/python-setuptools" in check.stdout:
            yield "[bold green]Info:[/] python-setuptools is already installed.\n"
            yield "Attempting to reinstall/update just in case...\n"
        
        yield from self._run_pkexec(["pacman", "-Sy", "--noconfirm", "python-setuptools"])

    def check_input_remapper_deps(self):
        yield "[bold cyan]Analyzing input-remapper dependencies...[/]\n"
        
        deps = [
            "gtk3", "gtksourceview4", "python-cairo", "python-evdev", 
            "python-gobject", "python-packaging", "python-psutil", 
            "python-pydantic", "python-dasbus", "python-pydbus", "python-setuptools"
        ]
        
        missing = []
        for dep in deps:
            check = subprocess.run(["pacman", "-Qs", dep], capture_output=True, text=True)
            if f"local/{dep}" not in check.stdout:
                missing.append(dep)
        
        if not missing:
            yield "[bold green]Success:[/] All core dependencies for input-remapper are present."
        else:
            yield f"[bold yellow]Missing dependencies found:[/] {', '.join(missing)}\n"
            yield "Would you like to install them?\n"
            yield from self._run_pkexec(["pacman", "-Sy", "--noconfirm"] + missing)
