# Handles all combat encounters between the player and enemies
def initiate_combat(player, world_enemy, item):

    # Imports enemy data file
    import Pearson_Kael_FINAL_PROJECT_Enemies_file as enemies

    # Imports random module for dodge mechanic
    import random

    # Imports text display function
    import Pearson_Kael_FINAL_PROJECT_Type_file as display

    # Stores enemy name passed into function
    enemy_name = world_enemy

    # Creates enemy dictionary
    enemy_data = enemies.create_enemies()

    # Gets selected enemy's statistics
    target_enemy = enemy_data[enemy_name]

    # Stores enemy health value
    enemy_hp = target_enemy["health"]

    # Stores item dropped when enemy is defeated
    loot = target_enemy["drop"]

    # Stores amount player heals after victory
    to_heal = target_enemy["heal"]

    # Displays player's inventory
    display.type_text("\n".join(player["inventory"]))

    # Beginning of weapon selection loop
    while True:

        # Asks player which weapon they want to use
        display.type_text(
            f"What item do you want to hit the {enemy_name} with?\n"
        )

        # Gets player input
        attack_item = input("> ")

        # Checks if player actually owns selected item
        if attack_item not in player["inventory"]:

            # Displays error message
            display.type_text(
                "You don't have this item, please pick an item in your inventory\n"
            )

        else:

            # Valid weapon selected
            break

    # End weapon selection loop

    # Gets player's damage value from selected weapon
    player_dmg = item[attack_item]["damage"]

    # Gets enemy attack damage
    enemy_dmg = target_enemy["damage"]

    # Beginning of combat loop
    while True:

        # Displays attack message
        display.type_text(
            f"You attack the {enemy_name} with the {attack_item}\n"
        )

        # Displays damage dealt
        display.type_text(
            f"You do {player_dmg} damage to {enemy_name} \n"
        )

        # Reduces enemy health without allowing negative values
        enemy_hp = max(0, enemy_hp - player_dmg)

        # Displays enemy's remaining health
        display.type_text(
            f"The {enemy_name} now has {enemy_hp} health\n\n"
        )

        # Checks if enemy has been defeated
        if enemy_hp <= 0:

            # Displays victory messages
            display.type_text(f"You defeated the {enemy_name}!")
            display.type_text(f"The {enemy_name} dropped {loot}!")

            # Checks if player is already at full health
            if player["health"] != 100:

                # Restores health without exceeding maximum
                player["health"] = min(
                    player["health"] + to_heal,
                    100
                )

                # Displays healing information
                display.type_text(
                    f"You healed {to_heal} health!"
                )

                display.type_text(
                    f"You have {player['health']} health now"
                )

            # Returns dropped item to calling function
            return loot

        # Creates list of possible dodge directions
        direction_choices = [
            "right",
            "left",
            "up",
            "down"
        ]

        # Randomly chooses enemy attack direction
        enemy_atk_direction = random.choice(direction_choices)

        # Displays available dodge directions
        display.type_text("Directions:\n")
        display.type_text("\n".join(direction_choices))

        # Prompts player to dodge
        display.type_text(
            f"\nThe {enemy_name} is attacking! \n"
            f"Quick choose a direction to dodge! \n"
        )

        # Gets player dodge choice
        direction = input("> ")

        # Checks if player entered an invalid direction
        if direction not in direction_choices:

            # Player reacts too slowly and is hit
            display.type_text(
                "You didn't dodge in time.\n"
            )

        # Checks if dodge direction matches attack direction
        if direction == enemy_atk_direction:

            # Successful dodge
            display.type_text(
                f"You dodged the {enemy_name}'s attack!\n"
            )

        else:

            # Player takes damage
            display.type_text(
                f"You got hit by the {enemy_name} "
                f"for {enemy_dmg} damage!\n"
            )

            # Reduces player health without allowing negative values
            player["health"] = max(
                0,
                player["health"] - enemy_dmg
            )

            # Displays updated health
            display.type_text(
                f"You now have {player['health']} health.\n"
            )

        # Checks if player has died
        if player["health"] <= 0:

            # Displays death message
            display.type_text("You Died", 0.2)

            # Creates death result
            answer = "Dead"

            # Returns result to calling function
            return answer

    # End combat loop
