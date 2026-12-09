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
            "east": "alcove",
            "west": "bottom_mountian",
            "enemy": "monopod"
        },

        "alcove": {
            "description": "Turns out it was not a cave, there is a small alcove here . "
            "There's a sign that says, 'WATCH OUT \n There Are Monsters Ahead' \n To the east the path continues",
            "west":"mountian_path",
            "east":"cave",
            "enemy": "gronk"
        },

        "cave": {
            "description": "There is a big cave leading north into the mountian, the torches have been lit recently and are burning brightly.",
            "west": "alcove",
            "north": "cavern",
            "enemy": "bats",
            "item": "warhammer"
        },

        "cavern": {
            "description": "You are standing in a huge cavern that is very light. You can cleary see a ladder on the "
            "other side leading up.",
            "south": "cave",
            "climb": "top_mountain",
            "enemy": "gronk"
        },

        "top_mountain": {
            "description": "You are standing on the top of a huge mountian",
            "enemy": "dragon"
        }

    }
    return rooms
