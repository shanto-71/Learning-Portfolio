from karel.stanfordkarel import *

def main(): #put beeper all corner for world and make ensure karol is at it`s starting position (left bottom facing east) at the end.let`s assume karel is alwayes facing east.
  #make ensure karel bottom left corner of the world
    karel_at_bottom_left_corner()
    put_beeper_next_corner()
    put_beeper_next_corner()
    put_beeper_next_corner()
def put_beeper_next_corner():
    while front_is_clear():
        move()
    while front_is_blocked():
        put_beeper()
        turn_left()
def karel_at_bottom_left_corner():
    # if karel is in left bottom corner (assume karel alwayes facing east)then it will be the starting point
    #otherwise move karel bottom left corner of the world
    if right_is_blocked():
        put_beeper_next_corner()
    else:
        turn_right()
        while front_is_clear():
            move()
        while front_is_blocked():
            turn_left()
            put_beeper_next_corner()
def turn_right():
    for i in range(3):
        turn_left()




# don't change this code
if __name__ == '__main__':
    main()