class Character:
    # Initialize character attributes
    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role
        self.attack_power = max(1, min(50, attack_power))
        self.health = 100
        self.potions = 2

    # Display current profile stats
    def show_info(self):
        print(f"{self.name} | {self.role.capitalize()} | Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potions}")

    # Handle attacking target object
    def attack(self, target):
        if self.health <= 0:
            print(f"{self.name} is knocked out and cannot attack.")
        elif target.health <= 0:
            print(f"{target.name} is already knocked out.")
        else:
            target.health = max(0, target.health - self.attack_power)
            print(f"{self.name} attacks {target.name} for {self.attack_power} damage.")
            print(f"{target.name} has {target.health}/100 health remaining.")
            if target.health == 0:
                print(f"{target.name} was knocked out!")

    # Restore health using potion
    def use_potion(self):
        if self.health <= 0:
            print("Cannot use potion while knocked out.")
        elif self.health == 100:
            print("Health is already full.")
        elif self.potions <= 0:
            print("No potions left.")
        else:
            self.potions -= 1
            self.health = min(100, self.health + 25)
            print(f"Used potion. Health: {self.health}, Potions: {self.potions}")

    # Increase attack power stats
    def train(self):
        if self.health <= 0:
            print("Must rest before training.")
        else:
            self.attack_power = min(50, self.attack_power + 5)
            print(f"Training complete. New attack power: {self.attack_power}")

    # Recover health from injury
    def rest(self):
        self.health = min(100, self.health + 30)
        print(f"{self.name} rested. Current health: {self.health}")

    # Update name if not blank
    def change_name(self, new_name):
        clean_name = new_name.strip()
        if clean_name:
            self.name = clean_name

    # Validate and set new role
    def change_role(self, new_role):
        clean_role = new_role.strip().lower()
        if clean_role in ["warrior", "mage", "archer"]:
            self.role = clean_role
        else:
            print("Invalid role.")

    # Update power if within range
    def change_attack_power(self, new_power):
        if 1 <= new_power <= 50:
            self.attack_power = new_power
        else:
            print("Invalid attack power.")