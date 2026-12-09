# PROGRAMMER: KAEL PEARSON
# DATE WRITTEN: 12/3/2026
# PROGRAM NAME: COP 1000 FINAL PROJECT INTERACTIVE GAME
# PURPOSE: TO SHOW PROFICIENCY IN ALL SKILLS ACQUIRED DURING THE COURSE

# START PROGRAM

# Imports all files to run the game
import Pearson_Kael_FINAL_PROJECT_World_file as game_world
import Pearson_Kael_FINAL_PROJECT_Player_file as game_player
import Pearson_Kael_FINAL_PROJECT_Movement_file as movement
import Pearson_Kael_FINAL_PROJECT_Inventory_file as inventory
import Pearson_Kael_FINAL_PROJECT_Items_file as item_list
import Pearson_Kael_FINAL_PROJECT_Combat_file as combat
import Pearson_Kael_FINAL_PROJECT_Type_file as display


# Start of main function
def main():

    # Displays the welcome/beginning screen
    display.type_text("Welcome to the world of Kastonia!")
    display.type_text("In this world only the bravest heroes survive.")
    display.type_text("Good luck!\n")

    # Create the world, player, and enemies
    world = game_world.create_world()
    player = game_player.create_player()
    items = item_list.create_items()

    # Tells the player where they are
    movement.look(player, world)

    # Creates a list with all the available directions to move
    directions = (
        "north",
        "south",
        "east",
        "west",
        "climb",
        "down",
        "go in",
        "out"
    )

    # This while loop runs the whole game
    # Beginning of while loop
    while True:

        # Takes the input from the player
        command = input("\n> ").lower()
        is_dead = ""

        if "into" in command or "through" in command or "enter" in command:
            command = "go in"
        if "walk out" in command or "go out" in command:
            command = "out"

        if "quit" in command:
            display.type_text("Thanks for playing Kastonia!")
            break

        elif any(direction in command for direction in directions):

            # Checks every direction in list of directions
            for direction in directions:

                if direction in command:
                    is_dead = movement.move(player, world, direction)
                    break

        elif "attack" in command:
            room = player["location"]
            
            if "enemy" in world[room] :
                enemy_attacked = world[room]["enemy"]
                outcome = combat.initiate_combat(player, enemy_attacked, items)
                if outcome == "Dead":
                    display.type_text("Thank you for playing Kastonia!")
                    break
                else:
                    world[player["location"]]["item"] = outcome
                    del world[room]["enemy"]
                    movement.look(player,world)
            else:
                display.type_text("There is nothing worthwhile to attack in this room")
        
        elif "look" in command:
            movement.look(player, world)

        elif "take" in command:
            inventory.take_item(player, world, items)

        elif "inventory" in command:
            inventory.show_inventory(player, items)

        elif "check" in command:
            movement.check_room(player, world, inventory)

        elif "health" in command:
            display.type_text(f"Health: {player['health']}")

        # if its not a valid action the following message appears
        else:
            display.type_text(f"I don't know how to {command}, maybe try taking something, checking something, attacking something or specifying a cardinal direction.")

        if is_dead == "Y" or is_dead == "y":
            display.type_text("You Died", 0.2)
            break
        elif is_dead == "N" or is_dead == "n":
            movement.look(player, world)

        if player["location"] == "top_mountian" and player["location"]["enemy"] != "dragon":
            display.type_text("You beat the game!", 0.8)
            display.type_text("Would you like to play again? Y/N")
            play_again = input("> ")
            if play_again == "N" or play_again == "n":
                display.type_text("Thanks for playing!")
                break
        # End elif statement
    # End while loop
# End main funciton

# Call main function
main()

# END PROGRAM

