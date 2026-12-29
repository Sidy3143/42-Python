from abc import ABC, abstractmethod
from ex1.creatures import Creature
from ex1.creatures import TransformCapability, HealCapability

class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature):
        pass

    @abstractmethod
    def is_valid(self, creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        return creature.attack()


    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, Creature):
            return True
        else:
            return False

class AggressiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        if self.is_valid(creature):
            return (creature.attack() +
                    "\n" + creature.transform() + 
                    "\n" + creature.revert())
        else:
             raise ValueError(f"Invalid Creature '{creature.name}' for this aggressive strategy")
        
    def is_valid(self, creature: Creature) -> bool:
        if isinstance(creature, TransformCapability):
            return True
        else:
            return False

class DefensiveStrategy(BattleStrategy):
    def act(self, creature) -> str:
        if self.is_valid(creature):
            return (f"{creature.attack()} "
                    f"\n{creature.heal()}")
        else:
            raise ValueError(f"Invalid Creature '{creature.name}' for this defensive strategy")

    def is_valid(self, creature) -> bool:
        if isinstance(creature, HealCapability):
            return True
        else:
            return False
