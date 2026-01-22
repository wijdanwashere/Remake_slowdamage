# this is a simple game inspired by slow damage, its a visual novel with choises and dark theme
# i try to make it complex with many fonction and variable to track state

import random  # for some random event

# global variable to track the player state
sanity = 100  # start with full sanity
affection = 0  # affection with the misterious character
ending = "normal"  # default ending

# fonction to display texte slowly, to make it like a novel
def display_text(text):
    for char in text:
        print(char, end='', flush=True)
        # time.sleep(0.05)  # i coment this because no time module, but normaly it slow down
    print()  # new line after

# fonction to get player choise, it take a list of option
def get_choice(options):
    display_text("Choose one:")
    for i, opt in enumerate(options, 1):
        display_text(f"{i}. {opt}")
    while True:
        choice = input("Your choise (number): ")
        try:
            choice_num = int(choice)
            if 1 <= choice_num <= len(options):
                return choice_num
            else:
                display_text("Invalid choise, try again.")
        except ValueError:
            display_text("Please enter a number.")

# fonction for the intro scene
def intro_scene():
    global sanity
    display_text("You wake up in a dark room, your head hurts. Memories flash... blood, screams.")
    display_text("This city is full of shadows. You're Towa, an artist with a broken past.")
    display_text("Today, you meet a stranger in the alley.")
    sanity -= 10  # lose some sanity from memory
    display_text(f"Your sanity is now {sanity}.")

# fonction for meeting the character
def meet_character():
    global affection
    display_text("The stranger aproaches. 'Hey, you look lost,' he says with a smirk.")
    options = ["Ignore him", "Talk to him", "Run away"]
    choice = get_choice(options)
    if choice == 1:
        display_text("You ignore him, but he follows. Affection stays low.")
    elif choice == 2:
        display_text("You talk. He seems interesting. Dark eyes, hidden scars.")
        affection += 20
    else:
        display_text("You run, but trip. He helps you up.")
        affection += 10
        sanity -= 5
    display_text(f"Affection: {affection}")

# fonction for a puzzle, to make it more complex
def puzzle_scene():
    global sanity
    display_text("You find a locked door. Need to guess the code. Hint: it's between 1 and 10.")
    secret = random.randint(1, 10)
    attempts = 3
    while attempts > 0:
        guess = input("Enter code: ")
        try:
            guess_num = int(guess)
            if guess_num == secret:
                display_text("Door opens! You escape the room.")
                return True
            else:
                display_text("Wrong. Try again.")
                attempts -= 1
                sanity -= 5
        except ValueError:
            display_text("Not a number.")
    display_text("Failed. Sanity drops hard.")
    sanity -= 20
    return False

# fonction for branching story based on affection
def branch_story():
    global ending
    if affection > 30:
        display_text("He trusts you. Shares his secret: he's running from yakuza.")
        options = ["Help him", "Betray him"]
        choice = get_choice(options)
        if choice == 1:
            display_text("You help. Bond grows.")
            affection += 30
        else:
            display_text("You betray. Darkness consumes.")
            ending = "bad"
    else:
        display_text("He doesn't trust. Leaves you alone in danger.")
        ending = "lonely"

# fonction for sanity check, if low, bad thing happen
def sanity_check():
    global sanity, ending
    if sanity < 50:
        display_text("Your mind breaks. Hallucinations start.")
        if random.random() > 0.5:
            ending = "insane"
        else:
            display_text("You fight through.")
    else:
        display_text("You hold together.")

# fonction for the end of game
def end_game():
    display_text("The story ends.")
    if ending == "normal":
        display_text("You survive, but changed.")
    elif ending == "bad":
        display_text("Betrayal leads to death.")
    elif ending == "lonely":
        display_text("Alone forever.")
    elif ending == "insane":
        display_text("Lost in madness.")
    else:
        display_text("Good end? Wait, no good end here.")
    display_text(f"Final sanity: {sanity}, Affection: {affection}")

# main fonction to run the game
def main():
    intro_scene()
    meet_character()
    if puzzle_scene():
        branch_story()
    sanity_check()
    end_game()

# run the game
if __name__ == "__main__":
    main()