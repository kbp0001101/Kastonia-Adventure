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
            "go in": "inside_barn"
        },

        "mountain": {
            "description": "You are at the foot of a large mountain.",
            "west": "field"
        },

        "inside_barn": {
            "description": "You are standing inside the surprisingly light "
            "barn. To the right there is a pile of wood, and to the left is half a ladder leading "
            "up to a hayloft.",
            "up": "hayloft",
            "item": "rusty sword",
            "check": {
                "gold": 3,
                "message":"You found 3 pieces of gold, rusty nails, and a dead cockroach"
                }
            }

    }
    return rooms
