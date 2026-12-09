def create_enemies():
    enemies = {
        "goblin": {
            "damage": 3,
            "health": 15,
            "drop": "rusty knife",
            "heal": "3"
        },

        "gronk": {
            "damage": 8,
            "health": 50,
            "drop": "iron sword",
            "heal": 15
        },

        "monopod": {
            "damage": 5,
            "health": 25,
            "drop": "rusty sword",
            "heal": 8
        },

        "bats": {
            "damage": 2,
            "health": 5,
            "drop": "stick",
            "heal": 1
        },

        "dragon": {
            "damage": 18,
            "health": 100,
            "drop": "warhammer",
            "heal": 100

        }
    }
    return enemies
