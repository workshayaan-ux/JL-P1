import pgzrun
hanger = Actor("hang")
x = input("enter a word: ")
x = list(x)
y = input("enter s to start the game: ")
c = 0
if y == "s":
    print(len(x))
    for i in range(1,7):
        z = input("enter a letter, or say quit to quit. enter got or the full word:")
        c += 1
        if z == "quit":
            break
        if z == "got":
            e = input("enter the full word: ")
            e = list(e)
            if e == x:
                print("you won")
                break
        if z in x:
            abc = x.index(z)
            print(abc+1)
        if c == 6:
            print("you lost")
            break
        if z not in x:
            print("try again")
pgzrun.go()
