# Creates and returns a dictionary containing all enemy data
def create_enemies():

    # Dictionary that stores all enemies and their statistics
    enemies = {

        # Basic enemy encountered near the beginning of the game
        "goblin": {

            # Damage dealt when attacking player
            "damage": 3,

            # Starting health of enemy
            "health": 15,

            # Item rewarded after defeating enemy
            "drop": "rusty knife",

            # Health restored to player after victory
            "heal": 3
        },

        # Strong enemy found later in the game
        "gronk": {

            # Damage dealt when attacking player
            "damage": 8,

            # Starting health of enemy
            "health": 50,

            # Item rewarded after defeating enemy
            "drop": "iron sword",

            # Health restored to player after victory
            "heal": 15
        },

        # Mid-level enemy encountered on mountain path
        "monopod": {

            # Damage dealt when attacking player
            "damage": 5,

            # Starting health of enemy
            "health": 25,

            # Item rewarded after defeating enemy
            "drop": "rusty sword",

            # Health restored to player after victory
            "heal": 8
        },

        # Weak enemy encountered in cave
        "bats": {

            # Damage dealt when attacking player
            "damage": 2,

            # Starting health of enemy
            "health": 5,

            # Item rewarded after defeating enemy
            "drop": "stick",

            # Health restored to player after victory
            "heal": 1
        },

        # Final boss enemy of the game
        "dragon": {

            # Damage dealt when attacking player
            "damage": 18,

            # Starting health of enemy
            "health": 100,

            # Item rewarded after defeating enemy
            "drop": "warhammer",

            # Fully restores player health after victory
            "heal": 100
        }
    }

    # Returns complete enemy dictionary to calling function
    return enemies
