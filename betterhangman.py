import pgzrun

HEIGHT = 500
WIDTH = 500

hanger = Actor("hang")

def draw():
    screen.clear()
    hanger.draw()
    pass

x = input("enter a word: ")
x = list(x.upper())

y = input("enter s to start the game: ")

c = 0
won = False
guessed = []

if y == "s":
    print(len(x))

    for i in range(1, 7):

        if won == True:
            break

        z = input("enter a letter, or say quit to quit. enter got for the full word:")

        z = z.upper()

        if z == "quit":
            break

        if z == "got":
            e = input("enter the full word: ")
            e = list(e.upper())

            if e == x:
                print("you won")
                won = True
                break

        elif len(z) == 1 and z in x:
            if z not in guessed:
                guessed.append(z)

            for letter in x:
                if letter in guessed:
                    print(letter, end=" ")
                else:
                    print("_", end=" ")

            print()

            if all(letter in guessed for letter in x):
                print("you won")
                won = True
                break

        else:
            print("try again")

        if not won:
            c += 1

        if c == 6:
            print("you lost")
            break

pgzrun.go()