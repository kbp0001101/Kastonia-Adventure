import Pearson_Kael_FINAL_PROJECT_Type_file as display


# Displays information about the room the player is currently in
def look(player, world):

    # Gets the player's current location
    room = player["location"]

    # Displays the room description
    display.type_text("\n" + world[room]["description"])

    # Checks if there is an item in the room
    if "item" in world[room]:

        # Displays item in room
        display.type_text(f"You see a {world[room]['item']}.")

    # Checks if there is an enemy in the room
    if "enemy" in world[room]:

        # Displays enemy in room
        display.type_text(f"You see a {world[room]['enemy']}.")

    # End room contents checks


# Moves the player between rooms
def move(player, world, direction):

    # Gets the player's current location
    room = player["location"]

    # Stores player's answer if they attempt to leave the map
    answer = ""

    # Checks if the chosen direction exists in the current room
    if direction in world[room]:

        # Updates player's location to new room
        player["location"] = world[room][direction]

        # Displays information about the new room
        look(player, world)

    else:

        # Warns player about moving beyond the edge of the world
        display.type_text(
            "You will die if you keep going that way. Are you sure you want to continue? Y/N"
        )

        # Gets player confirmation
        answer = input("> ")

        # Returns answer to main program
        return answer

    # End movement check


# Allows players to search a room for hidden objects or rewards
def check_room(player, world, inventory):

    # Gets player's current location
    room = player["location"]

    # Checks whether room contains something searchable
    if "check" in world[room]:

        # Displays search result message
        display.type_text(world[room]["check"]["message"])

        # Checks if search result includes gold
        if "gold" in world[room]["check"]:

            # Awards gold to player
            inventory.take_gold(player, world)

        # End gold check

    else:

        # Displays message if room has nothing special
        display.type_text("You don't find anything interesting")

    # End room search check
