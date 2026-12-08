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
            "check": {
                "gold": 1,
                "message": "You found some old hay"
            }

        },

        "mountain": {
            "description": "You are at the foot of a large mountain. To the east you see a path winding up the mountian. To the north you can see the faint outline of the barn.",
            "west": "field",
            "north": "barn",
            "east": "mountian_path"
        },

        "mountian_path": {
            "description": "You are on a path leading up the mountian. Looking east up the trail, you think you can see a cave.",
            "east": "first_cave",
            "west": "bottom_mountian",
            "enemy": "monopod"
        },

        "first_cave": {
            "description": "Turns out it was not a cave, there is a small alcove here. Near the back you think you see something moving. "
            "There's a sign that says, 'WATCH OUT \n There Are Monsters Ahead'",
            "west":"mountian_path",
            "east":"second_cave",
            "enemy": "gronk",
            "heal": 50
        }

    }
    return rooms
