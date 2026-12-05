def look(player, world):

    room = player["location"]

    print("\n" + world[room]["description"])

    if "item" in world[room]:
        print(f"You see a {world[room]['item']}.")


def move(player, world, direction):

    room = player["location"]

    if direction in world[room]:

        player["location"] = world[room][direction]

        look(player, world)

    else:
        print("You will die if you go that way, I wouldn't recommend that path")

def check_room(player, world, inventory):
    room = player["location"]

    if "check" in world[room]:

        print(world[room]["check"]["message"])

        if "gold" in world[room]["check"]:
            inventory.take_gold(player, world)
        
    else:
        print("You don't find anything interesting")
