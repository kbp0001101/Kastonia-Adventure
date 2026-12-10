# Creates the player that the user will use
def create_player():

    # Keeps track of all the players stats
    player_stats = {
        # Moniters health
        "health": 100,

        # Saves location
        "location": "field",

        # Lists inventory
        "inventory": ["fist"],
        # Keeps track of gold
        "gold": 0
    }

    # Returns dictionary of all player statistics
    return player_stats
