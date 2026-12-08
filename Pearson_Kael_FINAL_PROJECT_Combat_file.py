
def initiate_combat(player, world_enemy, item):

    import Pearson_Kael_FINAL_PROJECT_Enemies_file as enemies
    import random

    enemy_name = world_enemy
    enemy_data = enemies.create_enemies()
    target_enemy = enemy_data[enemy_name]

    player_hp = player["health"]
    enemy_hp = target_enemy["health"]
    loot = target_enemy["drop"]

    print("\n".join(player["inventory"]))
    
    while True:
        
        attack_item = input(f"What item do you want to hit the {enemy_name} with?\n")

        if attack_item in player["inventory"]:
            break
        else:
            print("You don't have this item, please pick an item in your inventory\n")

    player_dmg = item[attack_item]["damage"]
    enemy_dmg = target_enemy["damage"]

    while True:
        
        print(f"You attack the {enemy_name} with the {attack_item}\n")
        print(f"You do {player_dmg} damage to {enemy_name} \n")
        enemy_hp -= player_dmg

        print(f"The {enemy_name} now has {enemy_hp} health\n\n")
        if enemy_hp <= 0:
            print("You defeated the goblin!")
            print(f"The goblin dropped {loot}!")
            return loot

        direction_choices = ["right", "left", "up", "down"]
        enemy_atk_direction = random.choice(direction_choices)
        
        try:
            print("Directions:\n")
            print("\n".join(direction_choices))
            direction = input(f"\nThe {enemy_name} is attacking! \n Quick choose a direction to dodge! \n")
            if direction not in direction_choices:
                raise ValueError("Please choose a valid direction to dodge\n")
        except ValueError:
            print("Please choose a valid direction to dodge\n")

        if direction == enemy_atk_direction:
            print(f"You dodged the {enemy_name}'s attack!\n")
        else:
            print(f"You got hit by the {enemy_name} for {enemy_dmg} damage!\n")
            player_hp -= enemy_dmg
            print(f"You now have {player_hp} health.\n")

        if player_hp <= 0:
            print("You Died")
            return "Dead"

        

