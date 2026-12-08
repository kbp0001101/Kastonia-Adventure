import Pearson_Kael_FINAL_PROJECT_Type_file as display

def look(player, world):

    room = player["location"]

    display.type_text("\n" + world[room]["description"])

    if "item" in world[room]:
        display.type_text(f"You see a {world[room]["item"]}.")
    if "enemy" in world[room]:
        display.type_text(f"You see a {world[room]["enemy"]}.")

def move(player, world, direction):

    room = player["location"]
    answer = ""
    
    if direction in world[room]:

        player["location"] = world[room][direction]

        look(player, world)

    else:
        display.type_text("You will die if you keep going that way. Are you sure you want to continue? Y/N")
        answer = input ("> ")
    return answer
    
def check_room(player, world, inventory):
    room = player["location"]

    if "check" in world[room]:

        display.type_text(world[room]["check"]["message"])

        if "gold" in world[room]["check"]:
            inventory.take_gold(player, world)
        
    else:
        display.type_text("You don't find anything interesting")
