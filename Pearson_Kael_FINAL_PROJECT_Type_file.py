import time


# Displays text one character at a time to create a typing effect
def type_text(text, speed=0.03):

    # Loops through every character in the provided text
    for character in text:

        # Prints one character without moving to a new line
        print(character, end="", flush=True)

        # Pauses briefly before printing the next character
        time.sleep(speed)

    # End for loop

    # Prints a newline after the entire message has been displayed
    print()

# End type_text function