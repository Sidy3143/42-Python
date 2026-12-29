from abc import ABC, abstractmethod
from ex0 import Creature
from .creatures import TransformCapability, HealCapability


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> str:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        return creature.attack()

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)


class AggressiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        if not isinstance(creature, TransformCapability):
            raise ValueError(f"Invalid Creature "
                             f"'{creature.name}' for this aggressive strategy")
        return (creature.attack() +
                "\n" + creature.transform() +
                "\n" + creature.revert())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)


class DefensiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> str:
        if not isinstance(creature, HealCapability):
            raise ValueError(f"Invalid Creature "
                             f"'{creature.name}' for this defensive strategy")
        return (f"{creature.attack()} "
                f"\n{creature.heal()}")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)
