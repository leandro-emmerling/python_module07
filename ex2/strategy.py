#!/usr/bin/env python3


from abc import ABC, abstractmethod
from ex0.factory import Creature
from ex1 import TransformCapability, HealCapability


class InvalidStrategyError(Exception):
    """Raised when a Creature is not valid for a given BattleStrategy."""
    pass


class BattleStrategy(ABC):
    """Abstract class for battle strategy."""
    @abstractmethod
    def act(self, creature: Creature) -> None:
        """Mothermethod for act."""
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Mothermethod for validation."""
        pass


class NormalStrategy(BattleStrategy):
    """Normal strategy and attack."""
    def is_valid(self, creature: Creature) -> bool:
        """Validation is always true (subject)"""
        return True

    def act(self, creature: Creature) -> None:
        """Act of the normal strategy -> attack"""
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    """Aggressive strategy with transform, attack and revert."""
    def is_valid(self, creature: Creature) -> bool:
        """Validation for transform capability of the creature"""
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        """Act of the aggressive strategy -> transform, attack, revert"""
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' "
                f"for this aggressive strategy")
        if isinstance(creature, TransformCapability):
            print(creature.transform())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.revert())


class DefensiveStrategy(BattleStrategy):
    """Defensive strategy with attack and heal"""
    def is_valid(self, creature: Creature) -> bool:
        """Validation for heal capability of the creature"""
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        """Act of the defensive strategy -> attack, heal"""
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' "
                f"for this defensive strategy")
        print(creature.attack())
        if isinstance(creature, HealCapability):
            print(creature.heal())
