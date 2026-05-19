#!/usr/bin/env python3


from abc import ABC, abstractmethod
from ex0.factory import Creature, CreatureFactory


class HealCapability(ABC):
    """Abstract capability for creatures that can heal."""
    @abstractmethod
    def heal(self) -> str:
        """Mothermethod for heal."""
        pass


class TransformCapability(ABC):
    """Abstrac capability for creatures that can transform."""
    def __init__(self) -> None:
        """Initialize the creatures transformation status"""
        self.transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        """Mothermethod for transform."""
        pass

    @abstractmethod
    def revert(self) -> str:
        """Mothermethod for revert."""
        pass


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        """Initialize Sproutling creature."""
        super().__init__()
        self.name = "Sproutling"
        self.element = "Grass"

    def attack(self) -> str:
        """Return the attack of Sproutling"""
        return (f"{self.name} uses Vine Whip!")

    def heal(self) -> str:
        """Return the heal of Sproutling"""
        return (f"{self.name} heals itself for a small amount")


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        """Initialize Bloomelle creature."""
        super().__init__()
        self.name = "Bloomelle"
        self.element = "Grass/Fairy"

    def attack(self) -> str:
        """Return the attack of Bloomelle"""
        return (f"{self.name} uses Petal Dance!")

    def heal(self) -> str:
        """Return the heal of Bloomelle"""
        return (f"{self.name} heals itself and others for a large amount")


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        """Initialize Shiftling creature."""
        Creature.__init__(self)
        TransformCapability.__init__(self)
        self.name = "Shiftling"
        self.element = "Normal"

    def attack(self) -> str:
        """Return the attack of Shiftling"""
        if self.transformed is False:
            return (f"{self.name} attacks normally.")
        else:
            return (f"{self.name} performs a boosted strike!")

    def transform(self) -> str:
        """Return the transformed form of Shiftling"""
        self.transformed = True
        return (f"{self.name} shifts into a sharper form!")

    def revert(self) -> str:
        """Return the reverted form of Shiftling"""
        self.transformed = False
        return (f"{self.name} returns to normal.")


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        """Initialize Morphagon creature."""
        Creature.__init__(self)
        TransformCapability.__init__(self)
        self.name = "Morphagon"
        self.element = "Normal/Dragon"

    def attack(self) -> str:
        """Return the attack of Morphagon"""
        if self.transformed is False:
            return (f"{self.name} attacks normally.")
        else:
            return (f"{self.name} unleashes a devastating morph strike!")

    def transform(self) -> str:
        """Return the transformed form of Morphagon"""
        self.transformed = True
        return (f"{self.name} morphs into a dragonic battle form!")

    def revert(self) -> str:
        """Return the reverted form of Morphagon"""
        self.transformed = False
        return (f"{self.name} stabilizes its form.")


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        """Return the base creature of HealingCreatureFactory"""
        return Sproutling()

    def create_evolved(self) -> Creature:
        """Return the evolved creature of HealingCreatureFactory"""
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        """Return the base creature of TransformCreatureFactory"""
        return Shiftling()

    def create_evolved(self) -> Creature:
        """Return the evolved creature of TransformCreatureFactory"""
        return Morphagon()
