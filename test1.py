from solver.cube import cube
from solver.orientation import orientation
from solver.moves import *
import copy
from solver.moves import R1, R2

# from solver.helper import rotate_face_anticlockwise, rotate_face_clockwise , get_column, set_column,reverse,rotate_face_anticlockwise, rotate_face_clockwise , get_column, set_column,reverse


# #rotate face clockwise
# face = [
#     ["1","2","3"],
#     ["4","5","6"],
#     ["7","8","9"]
# ]

# rotate_face_clockwise(face)

# #rotate_face_anti clockwise(face)

# for row in face:
#     print(row)

#     face = [
#     ["1","2","3"],
#     ["4","5","6"],
#     ["7","8","9"]
# ]

# rotate_face_anticlockwise(face)

# for row in face:
#     print(row)

# #get col


# face = [
#     ["1","2","3"],
#     ["4","5","6"],
#     ["7","8","9"]
# ]

# print(get_column(face,0))
# print(get_column(face,1))
# print(get_column(face,2))

# #set col

# face = [
#     ["1","2","3"],
#     ["4","5","6"],
#     ["7","8","9"]
# ]

# set_column(face,1,["A","B","C"])

# for row in face:
#     print(row)

# #reverse


# print(reverse(["A","B","C"]))



# #r1 test 1
# original = copy.deepcopy(cube)

# R1(cube, orientation)

# R2(cube, orientation)

# print(original == cube)

# #r2 test 2
# import copy

# original = copy.deepcopy(cube)

# R1(cube, orientation)
# R1(cube, orientation)
# R1(cube, orientation)
# R1(cube, orientation)

# print(original == cube)

# #r2 test 3
# original = copy.deepcopy(cube)

# R2(cube, orientation)
# R2(cube, orientation)
# R2(cube, orientation)
# R2(cube, orientation)

# print(original == cube)


# face = [
#     ["1","2","3"],
#     ["4","5","6"],
#     ["7","8","9"]
# ]

# print(get_row(face,0))
# print(get_row(face,1))
# print(get_row(face,2))


# set_row(face,1,["A","B","C"])

# for row in face:
#     print(row)

# original = copy.deepcopy(cube)

# U1(cube, orientation)
# U2(cube, orientation)

# print(original == cube)

# original = copy.deepcopy(cube)

# for i in range(4):
#     U1(cube, orientation)

# print(original == cube)

# original = copy.deepcopy(cube)

# L1(cube, orientation)
# L2(cube, orientation)

# print(original == cube)

# original = copy.deepcopy(cube)

# for i in range(4):
#     L1(cube, orientation)

# print(original == cube)

original = copy.deepcopy(cube)

F1(cube, orientation)
F2(cube, orientation)

print(original == cube)

original = copy.deepcopy(cube)

for i in range(4):
    F1(cube, orientation)

print(original == cube)