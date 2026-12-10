# Creates and returns a dictionary containing all items in the game
def create_items():

    # Dictionary that stores item names and their statistics
    items = {

        # Default weapon used when player has no weapon
        "fist": {

            # Amount of damage dealt
            "damage": 2
        },

        # Basic starter weapon
        "stick": {

            # Amount of damage dealt
            "damage": 3
        },

        # Weak weapon
        "rusty knife": {

            # Amount of damage dealt
            "damage": 4
        },

        # Better version of the rusty knife
        "rusty sword": {

            # Amount of damage dealt
            "damage": 6
        },

        # Standard knife weapon
        "knife": {

            # Amount of damage dealt
            "damage": 5
        },

        # Strong sword weapon
        "iron sword": {

            # Amount of damage dealt
            "damage": 8
        },

        # Strongest weapon in the game
        "warhammer": {

            # Amount of damage dealt
            "damage": 15
        }
    }

    # Returns the completed item dictionary
    return items
