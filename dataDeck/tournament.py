from ex0 import CreatureFactory, FlameFactory, AquaFactory
from ex1 import (HealingCreatureFactory, TransformCreatureFactory)
from ex2 import (BattleStrategy, NormalStrategy,
                 AggressiveStrategy, DefensiveStrategy)


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    for i in range(len(opponents)):
        for j in range(i+1, len(opponents)):
            print("* Battle *")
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
                print(f"Battle error, aborting tournament: {e}")
            finally:
                print()


if __name__ == "__main__":
    flame_factory = FlameFactory()
    aquafactory = AquaFactory()
    heal_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()

    normal_strategy = NormalStrategy()
    agressive_strategy = AggressiveStrategy()
    defensive_strategy = DefensiveStrategy()

    flameling = flame_factory.create_base()
    sproutling = heal_factory.create_base()

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    opponents0 = [(flame_factory, normal_strategy),
                  (heal_factory, defensive_strategy)]
    print("*** Tournament ***")
    print("2 involved")
    print()
    battle(opponents0)

    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    opponents1 = [(flame_factory, agressive_strategy),
                  (heal_factory, defensive_strategy)]
    print("*** Tournament ***")
    print("2 opponents involved")
    print()
    battle(opponents1)

    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    opponents2 = [(aquafactory, normal_strategy),
                  (heal_factory, defensive_strategy),
                  (transform_factory, agressive_strategy)]
    print("*** Tournament ***")
    print("3 opponents involved")
    print()
    battle(opponents2)
