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
            "barn. The roof of the barn is caving in and the door is missing.",
            "south": "field",
            "east": "mountain",
            "go in": "inside_barn",
            "enemy": "goblin",
        },
        "inside_barn": {
                "description": "You are standing inside the surprisingly light "
                "barn. To the right there is a pile of wood, and to the left is a ladder leading "
                "up to a hayloft.",
                "climb": "hayloft",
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
            "east": "bottom_mountain"
        },

        "bottom_mountain": {
            "description": "To the east you see a path winding up the mountian. To the north you can see the faint outline of the barn.",
            "west": "mountian",
            "north": "barn",
            "east" or "climb": "mountian_path"
        },

        "mountian_path": {
            "description": "You are on a path leading up the mountian. Further up you think you can see a cave.",
            "climb": "first_cave",
            "west": "bottom_mountian"
        }

    }
    return rooms
