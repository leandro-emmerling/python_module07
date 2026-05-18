#!/usr/bin/env python3


from abc import ABC, abstractmethod
from ex0.factory import Creature


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass
    
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass
    
class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        
        print(creature.attack())