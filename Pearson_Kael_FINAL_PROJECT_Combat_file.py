
def initiate_combat(player, world_enemy, item):

    import Pearson_Kael_FINAL_PROJECT_Enemies_file as enemies
    import random
    import Pearson_Kael_FINAL_PROJECT_Type_file as display

    enemy_name = world_enemy
    enemy_data = enemies.create_enemies()
    target_enemy = enemy_data[enemy_name]

    enemy_hp = target_enemy["health"]
    loot = target_enemy["drop"]
    to_heal_str = target_enemy["heal"]
    to_heal = int(to_heal_str)

    display.type_text("\n".join(player["inventory"]))
    
    while True:

        display.type_text(f"What item do you want to hit the {enemy_name} with?\n")
        attack_item = input("> ")

        if attack_item not in player["inventory"]:
            display.type_text("You don't have this item, please pick an item in your inventory\n")
        else:
            break

    player_dmg = item[attack_item]["damage"]
    enemy_dmg = target_enemy["damage"]

    while True:
        
        display.type_text(f"You attack the {enemy_name} with the {attack_item}\n")
        display.type_text(f"You do {player_dmg} damage to {enemy_name} \n")
        enemy_hp = max(0, enemy_hp-player_dmg)

        display.type_text(f"The {enemy_name} now has {enemy_hp} health\n\n")
        if enemy_hp <= 0:
            display.type_text(f"You defeated the {enemy_name}!")
            display.type_text(f"The {enemy_name} dropped {loot}!")
            if player["health"] != 100:
                player["health"] = min(player["health"] + to_heal, 100)
                display.type_text(f"You healed {to_heal} health!")
                display.type_text(f"You have {player["health"]} health now")
            return loot

        direction_choices = ["right", "left", "up", "down"]
        enemy_atk_direction = random.choice(direction_choices)
        
        display.type_text("Directions:\n")
        display.type_text("\n".join(direction_choices))

        display.type_text(f"\nThe {enemy_name} is attacking! \n Quick choose a direction to dodge! \n")
        direction = input("> ")

        if direction not in direction_choices:
            display.type_text("You didn't dodge in time.\n")

        if direction == enemy_atk_direction:
            display.type_text(f"You dodged the {enemy_name}'s attack!\n")
        else:
            display.type_text(f"You got hit by the {enemy_name} for {enemy_dmg} damage!\n")
            player["health"] = max(0, player["health"] - enemy_dmg)
            display.type_text(f"You now have {player["health"]} health.\n")

        if player["health"] <= 0:
            display.type_text("You Died", 0.2)
            answer = "Dead"
            return answer


