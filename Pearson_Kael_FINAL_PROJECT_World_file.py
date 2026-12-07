def create_world():

    rooms = {

        "field": {
            "description": "You are standing in a large prairie. "
            "To the north is a decrepit barn and to the east is a mountain.",
            "north": "barn",
            "east": "mountain",
            "item": "stick"
        },

        "barn": {
            "description": "You are standing in front of a large abandoned "
            "barn. The roof of the barn is caving in and the door is missing. "
            "There is a goblin walking around",
            "south": "field",
            "east": "mountain",
            "go in": "inside_barn",
            "enemy": "goblin",
            #"attack": "You attack the {enemy}"
        },
        "inside_barn": {
                "description": "You are standing inside the surprisingly light "
                "barn. To the right there is a pile of wood, and to the left is half a ladder leading "
                "up to a hayloft.",
                "up": "hayloft",
                "out": "barn",
                "item": "rusty sword",
                "check": {
                        "gold": 3,
                        "message":"You found rusty nails, and a dead cockroach"
                    }
                },
        "hayloft": {
            "description": "It's suprisingly light up here, probably owing  to the large hole in the roof. Their "
            "is not that much hay up here but there is something shiny glinting in the sunlight on "
            "the other side.",
            "down": "inside_barn",
            "item": "knife",
            "check": {
                "gold": 1,
                "message": "You found some old hay"
            }

        },

        "mountain": {
            "description": "You are at the foot of a large mountain.",
            "west": "field",
            "north": "barn",
            "east": "bottom_mountain",
        }

    }
    return rooms
