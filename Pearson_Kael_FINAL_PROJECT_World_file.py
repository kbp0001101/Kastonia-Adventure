def create_world():

    # Creates and stores every room in the game world
    rooms = {

        # Starting area of the game
        "field": {

            # Room description displayed when the player looks
            "description": "You are standing in a large prairie. "
            "To the north is a decrepit barn and to the east is a mountain.",

            # Possible exits from this room
            "north": "barn",
            "east": "mountain",

            # Item available for the player to collect
            "item": "stick"
        },

        # Exterior of the barn
        "barn": {

            # Description shown to player
            "description": "You are standing in front of a large abandoned "
            "barn. The roof of the barn is caving in and the door is missing.",

            # Directions the player may travel
            "south": "field",
            "east": "mountain",

            # Special command used to enter the barn
            "go in": "inside_barn",

            # Enemy guarding this area
            "enemy": "goblin",
        },

        # Interior of the barn
        "inside_barn": {

            # Description shown to player
            "description": "You are standing inside the surprisingly light "
            "barn. To the right there is a pile of wood, and to the left is a ladder leading "
            "up to a hayloft.",

            # Allows player to climb into hayloft
            "climb": "hayloft",

            # Allows player to leave the barn
            "out": "barn",

            # Item available in room
            "item": "rusty sword",

            # Hidden searchable object in room
            "check": {

                # Gold rewarded for checking
                "gold": 3,

                # Message displayed after checking
                "message": "You found rusty nails, and a dead cockroach"
            }
        },

        # Upper level of the barn
        "hayloft": {

            # Description shown to player
            "description": "It's suprisingly light up here, probably owing to the large hole in the roof. Their "
            "is not that much hay up here but there is something shiny glinting in the sunlight on "
            "the other side.",

            # Allows player to return to lower level
            "down": "inside_barn",

            # Searchable object in room
            "check": {

                # Gold rewarded for checking
                "gold": 1,

                # Message displayed after checking
                "message": "You found some old hay"
            }
        },

        # Base of the mountain
        "mountain": {

            # Description shown to player
            "description": "You are at the foot of a large mountain. To the east you see a path winding up the mountian. To the north you can see the faint outline of the barn.",

            # Available exits
            "west": "field",
            "north": "barn",
            "east": "mountian_path"
        },

        # Mountain trail
        "mountian_path": {

            # Description shown to player
            "description": "You are on a path leading up the mountian. Looking east up the trail, you think you can see a cave.",

            # Available exits
            "east": "alcove",
            "west": "bottom_mountian",

            # Enemy in room
            "enemy": "monopod"
        },

        # Warning alcove before cave area
        "alcove": {

            # Description shown to player
            "description": "Turns out it was not a cave, there is a small alcove here . "
            "There's a sign that says, 'WATCH OUT \n There Are Monsters Ahead' \n To the east the path continues",

            # Available exits
            "west": "mountian_path",
            "east": "cave",

            # Enemy guarding room
            "enemy": "gronk"
        },

        # Cave entrance
        "cave": {

            # Description shown to player
            "description": "There is a big cave leading north into the mountian, the torches have been lit recently and are burning brightly.",

            # Available exits
            "west": "alcove",
            "north": "cavern",

            # Enemy in cave
            "enemy": "bats",

            # Item available to collect
            "item": "warhammer"
        },

        # Large cavern inside mountain
        "cavern": {

            # Description shown to player
            "description": "You are standing in a huge cavern that is very light. You can cleary see a ladder on the "
            "other side leading up.",

            # Available exits
            "south": "cave",

            # Allows player to climb to final area
            "climb": "top_mountain",

            # Enemy encountered here
            "enemy": "gronk"
        },

        # Final room of game
        "top_mountain": {

            # Description displayed to player
            "description": "You are standing on the top of a huge mountian",

            # Final boss enemy
            "enemy": "dragon"
        }

    }

    # Returns complete world dictionary to the main program
    return rooms
