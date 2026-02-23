from typing import List, Callable
from dataclasses import dataclass

@dataclass
class Action:
    name: str
    description: str
    callback: Callable

class BaseFix:
    """Abstract base class for a collection of fixes."""
    name: str = "Unknown Category"
    description: str = "Base category for fixes."
    
    def get_actions(self) -> List[Action]:
        """Return a list of Action objects that this module provides."""
        return []
