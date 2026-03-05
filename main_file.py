import random

class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)

    def attack(self, opponent):
        min_damage = max(1, self.attack_power - 5)
        max_damage = self.attack_power + 5
        damage = random.randint(min_damage, max_damage)
        opponent.take_damage(damage)
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def heal(self):
        heal_amount = random.randint(12, 22)
        old_health = self.health
        self.health = min(self.max_health, self.health + heal_amount)
        restored = self.health - old_health
        print(f"{self.name} heals for {restored} health. ({self.health}/{self.max_health})")

    def get_abilities(self):
        return []

    def use_ability(self, ability_choice, opponent):
        print("No special abilities available.")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")


class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def get_abilities(self):
        return ["Power Slash", "Battle Cry"]

    def use_ability(self, ability_choice, opponent):
        if ability_choice == '1':
            damage = self.attack_power + random.randint(8, 14)
            opponent.take_damage(damage)
            print(f"{self.name} uses Power Slash for {damage} damage!")
        elif ability_choice == '2':
            heal_amount = random.randint(8, 14)
            old_health = self.health
            self.health = min(self.max_health, self.health + heal_amount)
            restored = self.health - old_health
            print(f"{self.name} uses Battle Cry and restores {restored} health!")
        else:
            print("Invalid ability choice.")
            return

        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")


class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def get_abilities(self):
        return ["Fireball", "Arcane Surge"]

    def use_ability(self, ability_choice, opponent):
        if ability_choice == '1':
            damage = self.attack_power + random.randint(10, 16)
            opponent.take_damage(damage)
            print(f"{self.name} casts Fireball for {damage} damage!")
        elif ability_choice == '2':
            damage = random.randint(10, 18)
            opponent.take_damage(damage)
            old_health = self.health
            self.health = min(self.max_health, self.health + damage)
            restored = self.health - old_health
            print(f"{self.name} uses Arcane Surge for {damage} damage and restores {restored} health!")
        else:
            print("Invalid ability choice.")
            return

        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")


class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)
        self.evade_next_attack = False

    def take_damage(self, amount):
        if self.evade_next_attack:
            self.evade_next_attack = False
            print(f"{self.name} evades the attack!")
            return
        super().take_damage(amount)

    def get_abilities(self):
        return ["Quick Shot", "Evade"]

    def use_ability(self, ability_choice, opponent):
        if ability_choice == '1':
            first_shot = random.randint(max(1, self.attack_power - 7), self.attack_power)
            second_shot = random.randint(max(1, self.attack_power - 7), self.attack_power)
            total_damage = first_shot + second_shot
            opponent.take_damage(total_damage)
            print(
                f"{self.name} uses Quick Shot! Two arrows hit for "
                f"{first_shot} + {second_shot} = {total_damage} damage!"
            )
        elif ability_choice == '2':
            self.evade_next_attack = True
            print(f"{self.name} prepares to evade the next attack!")
        else:
            print("Invalid ability choice.")
            return

        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")


class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=20)
        self.divine_shield_active = False

    def take_damage(self, amount):
        if self.divine_shield_active:
            self.divine_shield_active = False
            print(f"{self.name}'s Divine Shield blocks the attack!")
            return
        super().take_damage(amount)

    def get_abilities(self):
        return ["Holy Strike", "Divine Shield"]

    def use_ability(self, ability_choice, opponent):
        if ability_choice == '1':
            damage = self.attack_power + random.randint(12, 18)
            opponent.take_damage(damage)
            print(f"{self.name} uses Holy Strike for {damage} damage!")
        elif ability_choice == '2':
            self.divine_shield_active = True
            print(f"{self.name} is protected by Divine Shield for the next attack!")
        else:
            print("Invalid ability choice.")
            return

        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")


class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        regen = random.randint(4, 8)
        self.health = min(self.max_health, self.health + regen)
        print(f"{self.name} regenerates {regen} health! Current health: {self.health}/{self.max_health}")


def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    if class_choice == '2':
        return Mage(name)
    if class_choice == '3':
        return Archer(name)
    if class_choice == '4':
        return Paladin(name)

    print("Invalid choice. Defaulting to Warrior.")
    return Warrior(name)


def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            abilities = player.get_abilities()
            if not abilities:
                print("No special abilities available.")
            else:
                print("Choose an ability:")
                for index, ability_name in enumerate(abilities, start=1):
                    print(f"{index}. {ability_name}")
                ability_choice = input("Enter ability number: ")
                player.use_ability(ability_choice, wizard)
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
            wizard.display_stats()
        else:
            print("Invalid choice. Try again.")
            continue

        if wizard.health > 0:
            print("\n--- Wizard's Turn ---")
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"\nDefeat! {player.name} was defeated by {wizard.name}.")
            break

    if wizard.health <= 0:
        print(f"\nVictory! {player.name} has defeated the evil wizard {wizard.name}!")


def main():
    print("Welcome to Evil Wizard Battle!\n")
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)


if __name__ == "__main__":
    main()