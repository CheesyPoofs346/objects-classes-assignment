from Character import Character

# Create initial character list
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)
characters = [nova, ember, ash]

# Main menu loop
while True:
    print("\nADVENTURE ARENA\n1. View all\n2. Attack\n3. Use potion\n4. Train\n5. Rest\n6. Edit profile\n7. Exit")
    choice = input("Choose an option: ")
    if choice == "7":
        print("Goodbye!")
        break
    
    # View all characters
    if choice == "1":
        for c in characters: c.show_info()
    # Handle attacking logic
    elif choice == "2":
        for i, c in enumerate(characters): print(f"{i+1}. {c.name}")
        try:
            a_idx = int(input("Choose attacker: ")) - 1
            t_idx = int(input("Choose target: ")) - 1
            if a_idx != t_idx and 0 <= a_idx < 3 and 0 <= t_idx < 3:
                characters[a_idx].attack(characters[t_idx])
            else: print("Invalid selection.")
        except: print("Error: input number.")
    # Handle potion/train/rest
    elif choice in ["3", "4", "5"]:
        for i, c in enumerate(characters): print(f"{i+1}. {c.name}")
        try:
            idx = int(input("Select character: ")) - 1
            if 0 <= idx < 3:
                if choice == "3": characters[idx].use_potion()
                elif choice == "4": characters[idx].train()
                else: characters[idx].rest()
            else: print("Invalid choice.")
        except: print("Input error.")
    # Handle profile editing
    elif choice == "6":
        for i, c in enumerate(characters): print(f"{i+1}. {c.name}")
        idx = int(input("Select character: ")) - 1
        if 0 <= idx < 3:
            c = characters[idx]
            print("\nEDIT MENU\n1. Name\n2. Role\n3. Power\n4. Return")
            sub = input("Choice: ")
            if sub == "1": c.change_name(input("New name: "))
            elif sub == "2": c.change_role(input("New role: "))
            elif sub == "3": 
                try: c.change_attack_power(int(input("New power: ")))
                except: print("Invalid input.")
            c.show_info()

# 1. Class is Character. Variables are nova, ember, ash.
# 2. In nova.attack(ember), self points to nova because target points to ember.
# 3. Ash is a separate instance with its own health variable.
# 4. Health drops to 0 so subtraction is capped at 0.
# 5. Variable name is just a pointer to the object even though the object attribute changed.