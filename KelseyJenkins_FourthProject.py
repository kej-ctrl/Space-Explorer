import random
import matplotlib.pyplot as plt
from pathlib import Path
import json

#global variables
global discoveries
global colors
global choice
global explorer
global active
discoveries = []
colors = "Red", "Blue", "Purple", "Yellow", "Orange", "Green", "Pink", "Brown"


# Starter Code
class SpaceExplorer():
    def __init__(self, name):
        self.name = name
        self.colors = []
    def display_space(self):
        if len(discoveries) == 0:
            print("Explore space first to discover objects!")
            return

        plt.figure(figsize=(12, 8))
        ax = plt.gca()
        ax.set_facecolor("midnightblue")

        # Draw background stars first
        for i in range(60):
            x = random.randint(0, 100)
            y = random.randint(0, 100)
            plt.scatter(x, y, color="black", s=12)

        # Draw the discovered space objects
        for i in range(len(discoveries)):
            x = random.randint(10, 90)
            y = random.randint(15, 85)

            color = random.choice(self.colors)

            # Use much larger circles
            size = random.randint(1800, 3500)

            plt.scatter(
                x, y,
                s=size,
                color=color,
                edgecolors="black",
                linewidths=2,
                zorder=2
            )

            # Larger labels underneath each object
            plt.text(
                x, y - 12,
                discoveries[i],
                color="black",
                ha="center",
                fontsize=12,
                fontweight="bold",
                zorder=3
            )

        plt.title(
            explorer.name + "'s Space Discoveries",
            color="black",
            fontsize=20,
            fontweight="bold",
            pad=20
        )

        plt.xlim(0, 100)
        plt.ylim(0, 100)
        plt.axis("off")
        plt.tight_layout()
        plt.show()


def save():
    file_path=Path("space_discoveries.txt")
    save_name = json.dumps(explorer.name, indent=4)
    save_disc = json.dumps(discoveries, indent=4)
    with open(file_path, "w") as f:
        f.write(save_name)
        f.write("\n")
        f.write(save_disc)
        f.close()
    explorer.display_space()
    print("Your game information has been saved!")
    print("Your mission is now complete!")
    active = False

def discover():
    planets_obs = ("Mars", "Jupiter", "Saturn", "Uranus", "Pluto", "Venus", "Neptune", "Earth",
    "asteroid", "black hole", "supernova", "moon", "star", "galaxy")
    disc = random.choice(planets_obs)
    col = random.choice(colors)
    print(f"You found a {col} {disc}!")
    discoveries.append(f"{col} {disc}")
    explorer.colors.append(col)

def list_discoveries():
    if len(discoveries) == 0:
        print("Explore space first to discover objects!")
    else:
        print("You've found:")
        for item in discoveries:
            print(item)

#def save():

def main():
    active = True
    while active == True:
        choice = int(
           input(" 1. Explore Space \n 2. View Discoveries \n 3. Display Space Scene \n 4. Save and Quit:\n"))
        if choice not in [1,2,3,4]:
            print("Please enter a valid menu option!")
        elif choice == 1: # EXPLORE SPACE
            discover()
            print("")
            main()
        elif choice == 2: # VIEW DISCOVERIES
            list_discoveries()
            print("")
            main()
        elif choice == 3: # DISPLAY SPACE SCENE
            explorer.display_space()
            print("")
            main()
        elif choice == 4: # SAVE & QUIT
            save()
explorer = SpaceExplorer(input("please enter your name: "))
print(f"Hello, {explorer.name}. Welcome to Space Explorer! Please select what you would like to do from the menu: ")
main()

