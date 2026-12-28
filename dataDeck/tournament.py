from ex0 import FlameFactory
from ex1 import CreatureFactory, HealingCreatureFactory, TransformCreatureFactory
from ex2 import BattleStrategy, NormalStrategy, AggressiveStrategy, DefensiveStrategy


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]):
   for i in range(len(opponents)):
        for j in range(i+1, len(opponents)):
            factory1, strategy1 = opponents[i]
            factory2, strategy2 = opponents[j]
            creature1 = factory1.create_base()
            creature2 = factory2.create_base()
            print(creature1.describe())
            print("vs.")
            print(creature2.describe())
            print("now fight!")
            try:
                print(strategy1.act(creature1))
                print(strategy2.act(creature2))
            except ValueError as e:
                print(e)


if __name__ == "__main__":
    print("Tournament 0 (basic)")
    flame_factory = FlameFactory()
    heal_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()

    normal_strategy = NormalStrategy()
    agressive_strategy = AggressiveStrategy()
    defensive_strategy = DefensiveStrategy()
    
    flameling = flame_factory.create_base()
    sproutling = heal_factory.create_base()


    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    opponents = [(flame_factory, normal_strategy), (heal_factory, defensive_strategy)]
    print("*** Tournament ***")
    print(f"2 involved")
    print()
    battle(opponents)
