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

        # Variable used to determine whether the player died while moving
        is_dead = ""

        # Converts different forms of entering an area into a standard command
        if "into" in command or "through" in command or "enter" in command:
            command = "go in"

        # Converts different forms of leaving an area into a standard command
        if "walk out" in command or "go out" in command:
            command = "out"

        # Checks if the player wants to quit the game
        if "quit" in command:

            # Displays goodbye message
            display.type_text("Thanks for playing Kastonia!")

            # Ends the game loop
            break

        # Checks if any movement direction was entered
        elif any(direction in command for direction in directions):

            # Checks every direction in list of directions
            for direction in directions:

                # If a valid direction is found in the command
                if direction in command:

                    # Attempts to move the player
                    is_dead = movement.move(player, world, direction)

                    # Stops checking directions once one has been found
                    break

            # End for loop

        # Checks if the player wants to attack
        elif "attack" in command:

            # Stores current room name
            room = player["location"]

            # Checks whether there is an enemy in the room
            if "enemy" in world[room]:

                # Gets the enemy in the current room
                enemy_attacked = world[room]["enemy"]

                # Starts combat and stores the result
                outcome = combat.initiate_combat(player, enemy_attacked, items)

                # Checks if the player died during combat
                if outcome == "Dead":

                    # Displays game over message
                    display.type_text("Thank you for playing Kastonia!")

                    # Ends the game
                    break

                else:
                    # Places combat reward item into room
                    world[player["location"]]["item"] = outcome

                    # Removes defeated enemy from room
                    del world[room]["enemy"]

                    # Displays updated room information
                    movement.look(player, world)

                # End combat outcome check

            else:
                # No enemy was present to attack
                display.type_text(
                    "There is nothing worthwhile to attack in this room"
                )

            # End enemy present check

        # Checks if the player wants to look around
        elif "look" in command:

            # Displays room description and contents
            movement.look(player, world)

        # Checks if the player wants to pick up an item
        elif "take" in command:

            # Attempts to add item to inventory
            inventory.take_item(player, world, items)

        # Checks if the player wants to see inventory
        elif "inventory" in command:

            # Displays all items currently owned
            inventory.show_inventory(player, items)

        # Checks if the player wants to inspect something in the room
        elif "check" in command:

            # Runs room checking function
            movement.check_room(player, world, inventory)

        # Checks if the player wants to see current health
        elif "health" in command:

            # Displays player's health value
            display.type_text(f"Health: {player['health']}")

        # if its not a valid action the following message appears
        else:

            # Displays invalid command message
            display.type_text(
                f"I don't know how to {command}, maybe try taking "
                f"something, checking something, attacking something "
                f"or specifying a cardinal direction."
            )

        # Checks if movement caused the player to die
        if is_dead == "Y" or is_dead == "y":

            # Displays death message
            display.type_text("You Died", 0.2)

            # Ends game loop
            break

        # Checks if player successfully moved to another room
        elif is_dead == "N" or is_dead == "n":

            # Displays information about the new room
            movement.look(player, world)

        # Checks if player has reached the final location
        if player["location"] == "top_mountian" and "enemy" not in player["location"]:

            # Displays victory messages
            display.type_text("You beat the game!", 0.8)
            display.type_text("Would you like to play again? Y/N")

            # Gets player response
            play_again = input("> ")

            # Checks if player wants to stop playing
            if play_again == "N" or play_again == "n" or play_again == "no":

                # Displays goodbye message
                display.type_text("Thanks for playing!")

                # Ends game loop
                break

            # End play again choice

        # End victory check

    # End while loop

# End main function


# Call main function
main()


# END PROGRAM

