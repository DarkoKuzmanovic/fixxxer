from .base import BaseFix, Action
from .plasma import PlasmaFixes
from .diagnostics import Diagnostics
from .pacman import PacmanFixes
from .python import PythonModuleFixes

# A list of all available fix categories to be loaded by the main app
__all__ = ["AVAILABLE_FIXES"]

AVAILABLE_FIXES = [
    PlasmaFixes(),
    Diagnostics(),
    PacmanFixes(),
    PythonModuleFixes()
]
