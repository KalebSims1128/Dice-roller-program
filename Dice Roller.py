import random  # import random module to generate random dice values

# print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
# this line (commented) shows how to print the special characters used for dice

# ● ┌ ─ ┐ │ └ ┘
# these are the characters used to draw the dice

dice_art = {
    # dictionary that stores visual representation of each dice face

    1: ("┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"),

    2: ("┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘"),

    3: ("┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘"),

    4: ("┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘"),

    5: ("┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘"),

    6: ("┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘")
}

dice = []   # list to store the random dice values
total = 0   # variable to store the total sum of dice

num_of_dice = int(input("How many dice?: "))  
# ask user how many dice to roll and convert to integer

for die in range(num_of_dice):
    # loop runs once for each dice

    dice.append(random.randint(1,6))
    # generate a random number between 1 and 6 and add it to the list

# OLD VERSION (commented out)
# this would print one dice at a time vertically
# for die in range(num_of_dice):
#     for line in dice_art.get(dice[die]):
#         print(line)

for line in range(5):
    # loop through each line of the dice drawing (5 lines per dice)

    for die in dice:
        # go through each dice value in the list

        print(dice_art.get(die)[line], end="")
        # print the current line of each dice side-by-side

    print()
    # move to the next line after printing all dice parts

for die in dice:
    # loop through all dice values

    total += die
    # add each dice value to total

print(f"total: {total}")
# print the final sum of all dice
