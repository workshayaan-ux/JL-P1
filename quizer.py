import pgzrun
HEIGHT = 500
WIDTH = 500

QB = Rect(31.25, 15.625, 343.75, 156.25)
A1 = Rect(31.25, 187.5, 156.25, 93.75)
A2 = Rect(203.125, 187.5, 156.25, 93.75)
A3 = Rect(31.25, 375, 156.25, 93.75)
A4 = Rect(203.125, 375, 156.25, 93.75)
SB = Rect(406.25, 187.5, 93.75, 234.375)

def draw():
    screen.clear()
    screen.fill("green")
    screen.draw.filled_rect(QB, "RED")
    for i in [A1, A2, A3, A4]:
        screen.draw.filled_rect(i, "YELLOW")
    screen.draw.filled_rect(SB, "BROWN")

pgzrun.go()
