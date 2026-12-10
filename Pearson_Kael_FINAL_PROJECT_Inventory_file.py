import Pearson_Kael_FINAL_PROJECT_Type_file as display


# Adds an item from the current room to the player's inventory
def take_item(player, world, item_list):

    # Gets the player's current room
    room = player["location"]

    # Checks if there is an item in the room
    if "item" in world[room]:

        # Checks if inventory has space available
        if len(player["inventory"]) < 10:

            # Gets the item from the room
            item = world[room]["item"]

            # Adds item to player inventory
            player["inventory"].append(item)

            # Removes item from the room so it cannot be taken again
            del world[room]["item"]

            # Displays item pickup message
            display.type_text(f"{item} added to inventory.")

            # Displays item damage value
            display.type_text(
                f"It does {item_list[item]['damage']} damage"
            )

        else:
            # Inventory has reached maximum capacity
            display.type_text("Inventory full.")

    else:
        # No item exists in the current room
        display.type_text("There is nothing here to take.")


# Displays all items currently in the player's inventory
def show_inventory(player, item_list):

    # Checks if inventory is empty
    if len(player["inventory"]) == 0:

        # Displays empty inventory message
        display.type_text("Your inventory is empty.")

    else:

        # Displays inventory header
        display.type_text("Inventory:")

        # Loops through every item in inventory
        for item in player["inventory"]:

            # Displays item name and damage value
            display.type_text(
                f"- {item}, damage: {item_list[item]['damage']}"
            )

        # End for loop

    # End inventory check


# Adds gold found from checking a room
def take_gold(player, world):

    # Gets player's current room
    room = player["location"]

    # Gets amount of gold stored in room's check dictionary
    gold = world[room]["check"]["gold"]

    # Adds gold to player's total gold
    player["gold"] += gold

    # Displays gold reward message
    display.type_text(f"You gained {gold} gold.")

    # Displays player's updated gold total
    display.type_text(
        f"You now have {player['gold']} gold."
    )

    # Removes gold from room so it cannot be collected again
    del world[room]["check"]["gold"]
    