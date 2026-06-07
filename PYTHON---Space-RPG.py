import random

# ======================
# SPACE RPG
# ======================

player = {
    "name": "",
    "level": 1,
    "xp": 0,
    "hp": 100,
    "max_hp": 100,
    "attack": 15,
    "credits": 50
}

def create_character():
    print("=== SPACE RPG ===")
    player["name"] = input("Enter your captain's name: ")
    print(f"\nWelcome aboard, Captain {player['name']}!\n")

def show_status():
    print("\n===== STATUS =====")
    print(f"Captain: {player['name']}")
    print(f"Level: {player['level']}")
    print(f"XP: {player['xp']}")
    print(f"HP: {player['hp']}/{player['max_hp']}")
    print(f"Attack: {player['attack']}")
    print(f"Credits: {player['credits']}")
    print("==================\n")

def level_up():
    needed = player["level"] * 100

    while player["xp"] >= needed:
        player["xp"] -= needed
        player["level"] += 1
        player["max_hp"] += 20
        player["hp"] = player["max_hp"]
        player["attack"] += 5

        print("\n⭐ LEVEL UP! ⭐")
        print(f"You are now Level {player['level']}!")

        needed = player["level"] * 100

def battle():
    enemy_hp = random.randint(40, 80)
    enemy_attack = random.randint(8, 15)

    print("\n👾 Alien Raider detected!")

    while enemy_hp > 0 and player["hp"] > 0:

        print(f"\nYour HP: {player['hp']}")
        print(f"Enemy HP: {enemy_hp}")

        choice = input("(A)ttack or (R)un? ").lower()

        if choice == "r":
            if random.random() < 0.5:
                print("🚀 You escaped!")
                return
            else:
                print("Escape failed!")

        damage = random.randint(
            player["attack"] - 3,
            player["attack"] + 3
        )

        enemy_hp -= damage
        print(f"You hit for {damage} damage!")

        if enemy_hp <= 0:
            break

        damage = random.randint(
            enemy_attack - 2,
            enemy_attack + 2
        )

        player["hp"] -= damage
        print(f"Enemy hits for {damage} damage!")

    if player["hp"] <= 0:
        print("\n💀 Your ship was destroyed!")
        return False

    xp_gain = random.randint(25, 50)
    credit_gain = random.randint(10, 30)

    player["xp"] += xp_gain
    player["credits"] += credit_gain

    print(f"\n🏆 Victory!")
    print(f"+{xp_gain} XP")
    print(f"+{credit_gain} Credits")

    level_up()
    return True

def space_station():
    print("\n🛸 Space Station")

    repair_cost = 20

    print(f"Repair ship ({repair_cost} credits)")
    choice = input("Repair? (y/n): ").lower()

    if choice == "y":
        if player["credits"] >= repair_cost:
            player["credits"] -= repair_cost
            player["hp"] = player["max_hp"]
            print("🔧 Ship fully repaired!")
        else:
            print("Not enough credits!")

def explore():
    roll = random.randint(1, 100)

    if roll <= 70:
        return battle()

    credits = random.randint(10, 50)
    player["credits"] += credits

    print(f"\n💰 You found a derelict cargo pod!")
    print(f"+{credits} Credits")
    return True

def game_loop():
    while player["hp"] > 0:

        print("\n===== GALAXY MENU =====")
        print("1. Explore Sector")
        print("2. Space Station")
        print("3. Status")
        print("4. Quit")

        choice = input("> ")

        if choice == "1":
            alive = explore()
            if alive is False:
                break

        elif choice == "2":
            space_station()

        elif choice == "3":
            show_status()

        elif choice == "4":
            print("Safe travels, Captain!")
            break

    print("\nGAME OVER")

# Start game
create_character()
game_loop()
