def take_item(player, world):

    room = player["location"]

    if "item" in world[room]:

        if len(player["inventory"]) < 10:

            item = world[room]["item"]

            player["inventory"].append(item)

            del world[room]["item"]

            print(f"{item} added to inventory.")

        else:
            print("Inventory full.")

    else:
        print("There is nothing here to take.")


def show_inventory(player):

    if len(player["inventory"]) == 0:
        print("Your inventory is empty.")

    else:
        print("Inventory:")

        for item in player["inventory"]:
            print("-", item)

def take_gold(player, world):

    room = player["location"]
    
    gold = world[room]["check"]["gold"]

    player["gold"] += gold

    print(f"You gained {gold} gold.")
    print(f"You now have {player['gold']} gold.")

    del world[room]["check"]["gold"]
    

    
        
        
