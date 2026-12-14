class Character:
    # Initialize all five attributes for a new character
    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role
        self.attack_power = max(1, min(50, attack_power))
        self.health = 100
        self.potions = 2

    # Display the character's current stats
    def show_info(self):
        print(f"{self.name} | {self.role.capitalize()} | Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potions}")

    # Attack another character. Uses the target object to check target.health
    # and subtract self.attack_power from it.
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

    # Restore 25 health using a potion if the character is alive, hurt, and has potions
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

    # Increase attack power by 5 up to 50 if the character is not knocked out
    def train(self):
        if self.health <= 0:
            print("Must rest before training.")
        else:
            self.attack_power = min(50, self.attack_power + 5)
            print(f"Training complete. New attack power: {self.attack_power}")

    # Recover 30 health up to 100, works even if knocked out
    def rest(self):
        self.health = min(100, self.health + 30)
        print(f"{self.name} rested. Current health: {self.health}")

    # Update the character's name as long as it isn't blank
    def change_name(self, new_name):
        clean_name = new_name.strip()
        if clean_name:
            self.name = clean_name
        else:
            print("Name cannot be blank.")

    # Validate and update the character's role
    def change_role(self, new_role):
        clean_role = new_role.strip().lower()
        if clean_role in ["warrior", "mage", "archer"]:
            self.role = clean_role
        else:
            print("Invalid role.")

    # Update attack power if it is a whole number between 1 and 50
    def change_attack_power(self, new_power):
        if isinstance(new_power, int) and 1 <= new_power <= 50:
            self.attack_power = new_power
        else:
            print("Invalid attack power.")
