import Pearson_Kael_FINAL_PROJECT_Type_file as display

def take_item(player, world, item_list):

    room = player["location"]

    if "item" in world[room]:

        if len(player["inventory"]) < 10:

            item = world[room]["item"]

            player["inventory"].append(item)

            del world[room]["item"]

            display.type_text(f"{item} added to inventory.")
            display.type_text(f"It does {item_list[item]["damage"]} damage")


        else:
            display.type_text("Inventory full.")

    else:
        display.type_text("There is nothing here to take.")


def show_inventory(player, item_list):

    if len(player["inventory"]) == 0:
        display.type_text("Your inventory is empty.")

    else:
        display.type_text("Inventory:")

        for item in player["inventory"]:
            display.type_text(f"- {item}, damage: {item_list[item]["damage"]}")

def take_gold(player, world):

    room = player["location"]
    
    gold = world[room]["check"]["gold"]

    player["gold"] += gold

    display.type_text(f"You gained {gold} gold.")
    display.type_text(f"You now have {player['gold']} gold.")

    del world[room]["check"]["gold"]
    

    
        
        
