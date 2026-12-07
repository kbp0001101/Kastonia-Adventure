
def initiate_combat(player, enemy, item):
    
    print("\n".join(player["inventory"]))
    
    while True:
        
        attack_item = input("What item do you want to hit the {enemy} with?\n")

        if attack_item in player["inventory"]:
            break
        else:
            print("You don't have this item, please pick an item in your inventory\n")
            

    print(f"You attack the {enemy} with the {attack_item}")

