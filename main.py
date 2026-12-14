from Character import Character

# Create the three starting characters and put them in a list
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)
characters = [nova, ember, ash]

# Main menu loop that keeps running until the player exits
while True:
    print("\nADVENTURE ARENA")
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == "7":
        print("Goodbye!")
        break
    
    # View all characters
    elif choice == "1":
        for c in characters:
            c.show_info()
            
    # Handle attacking logic and validate character selections
    elif choice == "2":
        for i, c in enumerate(characters):
            print(f"{i+1}. {c.name}")
        try:
            # Subtract 1 because the menu starts at 1, but Python lists start at index 0
            a_idx = int(input("Choose attacker: ")) - 1
            t_idx = int(input("Choose target: ")) - 1
            if a_idx != t_idx and 0 <= a_idx < 3 and 0 <= t_idx < 3:
                characters[a_idx].attack(characters[t_idx])
            else:
                print("Invalid selection.")
        except ValueError:
            print("Error: please enter a valid number.")
            
    # Handle potion, train, and rest options
    elif choice in ["3", "4", "5"]:
        for i, c in enumerate(characters):
            print(f"{i+1}. {c.name}")
        try:
            # Subtract 1 to convert the 1-3 menu choice into a 0-2 list index
            idx = int(input("Select character: ")) - 1
            if 0 <= idx < 3:
                if choice == "3":
                    characters[idx].use_potion()
                elif choice == "4":
                    characters[idx].train()
                else:
                    characters[idx].rest()
            else:
                print("Invalid choice.")
        except ValueError:
            print("Input error: please enter a number.")
            
    # Handle profile editing
    elif choice == "6":
        for i, c in enumerate(characters):
            print(f"{i+1}. {c.name}")
        try:
            # Subtract 1 to match the list index
            idx = int(input("Select character: ")) - 1
            if 0 <= idx < 3:
                c = characters[idx]
                print("\nEDIT CHARACTER PROFILE")
                print("1. Change name")
                print("2. Change role")
                print("3. Change attack power")
                print("4. Return to main menu")
                sub = input("Choice: ")
                
                if sub == "1":
                    c.change_name(input("New name: "))
                    c.show_info()
                elif sub == "2":
                    c.change_role(input("New role: "))
                    c.show_info()
                elif sub == "3":
                    try:
                        c.change_attack_power(int(input("New power: ")))
                        c.show_info()
                    except ValueError:
                        print("Invalid input. Must be a whole number.")
                elif sub == "4":
                    pass
                else:
                    print("Invalid option.")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Input error: please enter a number.")
            
    else:
        print("Invalid option. Please choose 1-7.")

# Reflection Answers:
# 1. The class is Character. The three variables are nova, ember, and ash.
# 2. In nova.attack(ember), self is nova and target is ember.
# 3. Ash is a separate object with its own health attribute, so changing Ember's health doesn't affect Ash.
# 4. Their health drops to 0 instead of going negative because it's capped at 0, and they get knocked out.
# 5. The variable name nova is just a reference to the object, while the menu prints the object's self.name attribute which changed to Blaze.
