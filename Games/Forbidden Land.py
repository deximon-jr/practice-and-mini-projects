import time
import random

def txt(text, delay=0.07):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


items = {
    "increase_attack_10": {"name": "Increase Attack Power (+10)", "damage_increase": 10, "price": 100},
    "increase_attack_20": {"name": "Increase Attack Power (+20)", "damage_increase": 20, "price": 200},
    "special_shield": {"name": "Special Shield", "damage_reduction": 15, "price": 300},
    # "life_potion": {"name": "Life Potion", "resurrection": True, "price": 600}
}

player_level = 1

player_info = {
    "name": "Player",
    "attack_power": 15,
    "points": 0,
    "defense_power": 0,
    "resurrection_potion": 0
}

level_1 = [
    {"name": "Snake", "attack_power": 10, "points": 8},
    {"name": "Wolf", "attack_power": 25, "points": 12},
    {"name": "Ghoul", "attack_power": 55, "points": 30}
]

level_2 = [
    {"name": "Junior Wizard", "attack_power": 80, "points": 55},
    {"name": "Giant Dragon", "attack_power": 130, "points": 90}
]

level_3 = [
    {"name": "Eternal Beast", "attack_power": 220, "points": 120},
    {"name": "Giant", "attack_power": 320, "points": 220}
]

level_4 = [
    {"name": "Dark Angel", "attack_power": 760, "points": 350}
]

big_boss = [
    {"name": "Black Dragon", "attack_power": 3500, "points": 810}
]


def point_shop():
    global player_info
    print(f"\nWelcome to the Point Shop! You have {player_info['points']} points.\n")
    print("Available items to purchase:")
    item_index = 1
    for item_key, item in items.items():
        print(f"{item_index}. {item['name']} - Price: {item['price']} points")
        item_index += 1
    print(f"{item_index}. Return to Game")
    
    choice = input("Enter the number of the item you want to buy: ").strip()
    
    if choice.isdigit():
        choice = int(choice)
        if 1 <= choice <= len(items):
            selected_item = list(items.values())[choice - 1]
            if player_info["points"] >= selected_item["price"]:
                player_info["points"] -= selected_item["price"]
                if "damage_increase" in selected_item:
                    print(f"You bought the {selected_item['name']}! Attack Power increased by {selected_item['damage_increase']}!")
                    player_info["attack_power"] += selected_item["damage_increase"]
                elif "defense_increase" in selected_item:
                    print(f"You bought the {selected_item['name']}! Your Defense Power increased by {selected_item['defense_increase']}!")
                    player_info["defense_power"] += selected_item["defense_increase"]
                elif "resurrection" in selected_item:
                    print(f"You bought the {selected_item['name']}! You can now be resurrected once in battle!")
            else:
                print("You don't have enough points to buy this item.")
        elif choice == len(items) + 1:
            print("Returning to the game...")
            return
        else:
            print("Invalid choice, please select a valid item number.")
    else:
        print("Invalid input! Please enter a number.")


def level_up():
    global player_level
    if player_info["points"] >= 1400:
        player_level = 5
    elif player_info["points"] >= 1000:
        player_level = 4
    elif player_info["points"] >= 450:
        player_level = 3
    elif player_info["points"] >= 210:
        player_level = 2
    else:
        player_level = 1



def get_monsters_for_level():
    monsters = []
    if player_level == 1:
        monsters.extend(level_1)
    elif player_level == 2:
        monsters.extend(level_1 + level_2)
    elif player_level >= 3:
        available = level_1 + level_2 + level_3 + (level_4 if player_level >= 4 else [])
        monsters = random.sample(available, min(3, len(available)))
    if player_level == 5:
        monsters.append(big_boss[0])
    return monsters


txt("Loading...")
print('-'*77+"[ Forbidden Land ]"+ '-'*77)
print()
txt("""Monsters fill the land, and every step toward freedom is fraught with danger.
But there is hope, and you are the hero destined to change everything.
Gather weapons and armor, battle the monsters, and face the Big Boss in a showdown that will determine who will be the new emperor.
Do you have the strength to free your kingdom? The adventure begins now!""")
input("Press the Enter key to play now....")


print()
txt("#"*173, 0.04)
print()

while True:
    print("\n1. Start Playing")
    print("2. Display My Score")
    print("3. About Forbidden Land")
    print("4. Exit")
    
    main_choice = input("Enter your choice (from 1 to 4): ").strip()

    if main_choice == '1':
        print("\nStarting the game!")
        player_name = input("Enter Your Name: ").strip()
        player_info["name"] = player_name
        txt(f"Welcome, {player_name}! Prepare for battle!")
        
        while True:
            print("\nLevel:", player_level)
            
            monsters = get_monsters_for_level()
            print("\nChoose a monster to fight:")
            
            for i, monster in enumerate(monsters, start=1):
                print(f"{i}. {monster['name']} (Attack Power: {monster['attack_power']}, Points: {monster['points']})")
            
            print("0. Point Shop")
            if player_level < 5:
                print("99. Level Up (if eligible)")
            choice = input("Enter the number of the monster you want to fight: ").strip()

            if choice == '99':
                required_points = {2: 210, 3: 450, 4: 1000, 5: 1400}
                next_level = player_level + 1
                if next_level in required_points and player_info["points"] >= required_points[next_level]:
                    player_level = next_level
                    txt(f"Congratulations! You are now at Level {player_level}!")
                    level_up()
                else:
                    required = required_points.get(next_level)
                    txt(f"Your points: {player_info['points']}. Required points: {required}. You cannot level up yet!")
                continue
            
            if choice == '0':
                point_shop()
                continue
            
            if choice.isdigit() and 1 <= int(choice) <= len(monsters):
                chosen_monster = monsters[int(choice) - 1]
                print(f"\nYou chose to fight {chosen_monster['name']}!")
                
                if chosen_monster['name'] == "Black Dragon" and player_info["attack_power"] > chosen_monster["attack_power"]:
                    txt(f"\nYou defeated the Black Dragon! Congratulations {player_info['name']}!")
                    txt("You have proven yourself as the true hero of Forbidden Land.")
                    print()
                    txt("""After a long and challenging battle, the Big Boss has finally fallen.
    You have defeated him and freed your kingdom from the darkness that has controlled it for years.
    Now, nothing stands in your way of becoming the new emperor.
    The world is in your hands, and the challenges ahead are yours to face.
    But remember, this is just the beginning of your journey.""")
                    
                    print("Game Over - You win!")
                    break 

                
                
                if player_info["attack_power"] > chosen_monster["attack_power"]:
                    print(f"You defeated {chosen_monster['name']}!")
                    player_info["points"] += chosen_monster["points"]
                    player_info["attack_power"] += chosen_monster["attack_power"]
                    txt(f"Your new attack power: {player_info['attack_power']}, new Points: {player_info['points']}!")
                else:

                    txt(f"{chosen_monster['name']} defeated you. Game Over!")
                    player_info["attack_power"] = 15
                    break
            elif chosen_monster['name'] == "Black Dragon" and player_info["attack_power"] > chosen_monster["attack_power"]:
                print(f"\nYou defeated the Black Dragon! Congratulations!")
                print("You have proven yourself as the true hero of Forbidden Land.")
                print("Game Over - You win!")
                break
            else:
                print("Invalid choice, try again.")
    elif main_choice == '2':
        print(f"\nName: {player_info['name']}, Attack Power: {player_info['attack_power']}, Points: {player_info['points']}")
    elif main_choice == '3':
        print('-'*15)
        print("# About Forbidden Land!")
        print("1. About Game")
        print("2. About Levels")
        print("3. About Monster")
        print("4. About Point Shop")
        print("5. About Big Boss")
        print("6. Return To Main Menu")
        about_choice = input("Enter Your Choice: ")
        if about_choice == '1':
            print("-"*15)
            print("# About Game!")
            txt(""""Forbidden Land" is not just an ordinary adventure game; it's a perilous journey where the player transforms into a hero."
                  "\nThey battle enemies, upgrade their power, and ultimately face the greatest threat in the land. Victory means bringing peace to the kingdom, while failure may mean total destruction.""")
        elif about_choice == '2':
            print("-"*15)
            print("# About Levels!")
            txt("""Levels determine the strength of monsters and provide opportunities for the player to advance through the game by accumulating points."""
                "\nEach level introduces new, more challenging enemies, increasing in power as you progress.")
        elif about_choice == '3':
            print("-"*15)
            print("# About Monsters!")
            txt("""The game features different monsters in each level. Defeat them to gain points and upgrade your strength.""")

        elif about_choice == '4':
            print("-"*15)
            print("# Point Shop")
            txt("""In the Point Shop, you can buy special items that will boost your abilities and help you defeat the monsters."""
                "\nThese items may include weapons, potions, defense equipment, and more.")     
        elif about_choice == '5':
            print("-"*15)
            print("# Big Boss")
            txt("""The final challenge of the game is the Big Boss, known as the Black Dragon."""
                "\nDefeat it to win the game and claim the title of the greatest hero of Forbidden Land!""")
        elif about_choice == '6':
            print("-"*15)
            print("# Back to Main Menu")       
    elif main_choice == '4':
        print("Thank you for playing!")
        break
    else:
        print("Invalid choice. Please select a valid option.")
