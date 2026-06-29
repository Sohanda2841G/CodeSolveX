from solver.moves import *

def execute(move, cube, orientation):

    if move == "R1":
        R1(cube, orientation)

    elif move == "R2":
        R2(cube, orientation)

    elif move == "U1":
        U1(cube, orientation)

    elif move == "U2":
        U2(cube, orientation)

    elif move == "L1":
        L1(cube, orientation)

    elif move == "L2":
        L2(cube, orientation)

    elif move == "F1":
        F1(cube, orientation)

    elif move == "F2":
        F2(cube, orientation)

    else:
        raise ValueError("Invalid Move")