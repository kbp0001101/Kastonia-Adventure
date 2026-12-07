
def initiate_combat(player, enemy, item):

    import Pearson_Kael_FINAL_PROJECT_Enemies_file as enemies

    target_enemy = enemies[enemy]

    player_hp = player["health"]
    enemy_hp = target_enemy["health"]
    loot = target_enemy["drop"]

    print("\n".join(player["inventory"]))
    
    while True:
        
        attack_item = input("What item do you want to hit the {target_enemy} with?\n")

        if attack_item in player["inventory"]:
            break
        else:
            print("You don't have this item, please pick an item in your inventory\n")

    player_dmg = item["attack_item"]["damage"]
    enemy_dmg = target_enemy["damage"]

    while not player["health"] = 0 or not target_enemy["health"] = 0:
        
        print(f"You do {player_dmg} damage to {target_enemy} \n")

        enemy_hp -= player_dmg

        try:
            direction = input("The {target_enemy} is attacking! \n Quick choose a direction to dodge! \n right, left")
            if direction not "right" or direction not "left":
                raise ValueError("Please choose a valid direction to dodge")
        except ValueError:
            print("Please choose a valid direction to dodge")
            

    print(f"You attack the {target_enemy} with the {attack_item}")

