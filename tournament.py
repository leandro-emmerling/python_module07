#!/usr/bin/env python3

from ex0 import CreatureFactory, FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import BattleStrategy, NormalStrategy
from ex2 import AggressiveStrategy, DefensiveStrategy
from ex2 import InvalidStrategyError


def battle(fights: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(fights)} opponents involved")
    for i in range(len(fights)):
        for j in range(i + 1, len(fights)):
            print("\n* Battle *")
            factory1, strategy1 = fights[i]
            factory2, strategy2 = fights[j]
            creature1 = factory1.create_base()
            creature2 = factory2.create_base()
            print(creature1.describe())
            print(" vs.")
            print(creature2.describe())
            print(" now fight!")
            try:
                strategy1.act(creature1)
                strategy2.act(creature2)
            except InvalidStrategyError as e:
                print(f"Battle error, aborting tournament: {e}")
                return


if __name__ == "__main__":
    print("Tournament 0 (basic)")
    basic_list: list[tuple[CreatureFactory, BattleStrategy]] = [
        (FlameFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ]
    print(" [ (Flameling+Normal), (Healing+Defensive) ]")
    battle(basic_list)
    print()
    print("Tournament 1 (error)")
    error_list: list[tuple[CreatureFactory, BattleStrategy]] = [
        (FlameFactory(), AggressiveStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ]
    print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle(error_list)
    print()
    print("Tournament 2 (multiple)")
    multiple_list: list[tuple[CreatureFactory, BattleStrategy]] = [
        (AquaFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
        (TransformCreatureFactory(), AggressiveStrategy())
    ]
    print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle(multiple_list)
