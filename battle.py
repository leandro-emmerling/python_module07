#!/usr/bin/env python3


from ex0 import CreatureFactory, FlameFactory, AquaFactory


def test_factory(factory: CreatureFactory) -> None:
    """Create the base and evolved creature from
    the given factory and describe and let attack them."""
    print("Testing factory")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def test_battle(fac1: CreatureFactory, fac2: CreatureFactory) -> None:
    """Create two base creatures, describe them and
    let them attack against each other."""
    print("Testing battle")
    base1 = fac1.create_base()
    base2 = fac2.create_base()
    print(base1.describe())
    print(" vs.")
    print(base2.describe())
    print(" fight!")
    print(base1.attack())
    print(base2.attack())


if __name__ == "__main__":
    test_factory(FlameFactory())
    print()
    test_factory(AquaFactory())
    print()
    test_battle(FlameFactory(), AquaFactory())
