"""
Monster classes for the Halloween Monster Selector.

This package contains all the monster classes that can be summoned
in the Halloween game.
"""

from .monster import Monster
from .vampire import Vampire
from .zombie import Zombie
from .witch import Witch
from .ghost import Ghost

__all__ = ['Monster', 'Vampire', 'Zombie', 'Witch', 'Ghost']