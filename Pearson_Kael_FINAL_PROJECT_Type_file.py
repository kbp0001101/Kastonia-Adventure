import time

def type_text(text, speed=0.045):

    for character in text:

        print(character, end="", flush=True)
        time.sleep(speed)

    print()