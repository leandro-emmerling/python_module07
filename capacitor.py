#!/usr/bin/env python3


from ex1 import HealingCreatureFactory, HealCapability
from ex1 import TransformCreatureFactory, TransformCapability


def test_heal(factory: HealingCreatureFactory) -> None:
    """Create the base and evolved creature from the given
    factory and let attack and heal them."""
    print("Testing Creature with healing capability\n base:")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    if isinstance(base, HealCapability):
        print(base.heal())
    print(" evolved:")
    print(evolved.describe())
    print(evolved.attack())
    if isinstance(evolved, HealCapability):
        print(evolved.heal())


def test_transform(factory: TransformCreatureFactory) -> None:
    """Create the base and evolved creature from the given
    factory and let attack, transform and revert them."""
    print("Testing Creature with transform capability\n base:")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    if isinstance(base, TransformCapability):
        print(base.transform())
    print(base.attack())
    if isinstance(base, TransformCapability):
        print(base.revert())
    print(" evolved:")
    print(evolved.describe())
    print(evolved.attack())
    if isinstance(evolved, TransformCapability):
        print(evolved.transform())
    print(evolved.attack())
    if isinstance(evolved, TransformCapability):
        print(evolved.revert())


if __name__ == "__main__":
    test_heal(HealingCreatureFactory())
    print()
    test_transform(TransformCreatureFactory())
