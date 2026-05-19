#!/usr/bin/env python3


from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self) -> None:
        """Initialize the creatures name and type(element)."""
        self.name: str = ""
        self.element: str = ""

    @abstractmethod
    def attack(self) -> str:
        """Mothermethod for attack."""
        pass

    def describe(self) -> str:
        """Return a string that describe the creature."""
        return (f"{self.name} is a {self.element} type Creature")


class Flameling(Creature):
    def __init__(self) -> None:
        """Initialize Flameling creature."""
        super().__init__()
        self.name = "Flameling"
        self.element = "Fire"

    def attack(self) -> str:
        """Return the attack of Flameling"""
        return (f"{self.name} uses Ember!")


class Pyrodon(Creature):
    def __init__(self) -> None:
        """Initialize Pyrodon creature."""
        super().__init__()
        self.name = "Pyrodon"
        self.element = "Fire/Flying"

    def attack(self) -> str:
        """Return the attack of Pyrodon"""
        return (f"{self.name} uses Flamethrower!")


class Aquabub(Creature):
    def __init__(self) -> None:
        """Initialize Aquabub creature."""
        super().__init__()
        self.name = "Aquabub"
        self.element = "Water"

    def attack(self) -> str:
        """Return the attack of Aquabub"""
        return (f"{self.name} uses Water Gun!")


class Torragon(Creature):
    def __init__(self) -> None:
        """Initialize Torragon creature."""
        super().__init__()
        self.name = "Torragon"
        self.element = "Water"

    def attack(self) -> str:
        """Return the attack of Torragon"""
        return (f"{self.name} uses Hydro Pump!")


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        """Motherclass for create base creature"""
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Motherclass for create evolved creature"""
        pass


class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature:
        """Return the base creature of FlameFactory"""
        return Flameling()

    def create_evolved(self) -> Creature:
        """Return the evolved creature of FlameFactory"""
        return Pyrodon()


class AquaFactory(CreatureFactory):
    def create_base(self) -> Creature:
        """Return the base creature of AquaFactory"""
        return Aquabub()

    def create_evolved(self) -> Creature:
        """Return the evolved creature of AquaFactory"""
        return Torragon()
