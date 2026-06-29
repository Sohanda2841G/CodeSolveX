from solver.helper import *

def R1(cube, orientation):

    # Current faces according to orientation
    right = cube[orientation["Right"]]
    up    = cube[orientation["Up"]]
    front = cube[orientation["Front"]]
    down  = cube[orientation["Down"]]
    back  = cube[orientation["Back"]]

    # Step 1 : Rotate right face clockwise
    rotate_face_clockwise(right)

    # Step 2 : Store Up right column
    temp = get_column(up, 2)

    # Step 3 : Move Front → Up
    set_column(up, 2, get_column(front, 2))

    # Step 4 : Move Down → Front
    set_column(front, 2, get_column(down, 2))

    # Step 5 : Move Back → Down
    set_column(down, 2, reverse(get_column(back, 0)))

    # Step 6 : Move Temp → Back
    set_column(back, 0, reverse(temp))






def R2(cube, orientation):

    # Current faces according to orientation
    right = cube[orientation["Right"]]
    up    = cube[orientation["Up"]]
    front = cube[orientation["Front"]]
    down  = cube[orientation["Down"]]
    back  = cube[orientation["Back"]]

    # Step 1 : Rotate right face anti-clockwise
    rotate_face_anticlockwise(right)

    # Step 2 : Store Up right column
    temp = get_column(up, 2)

    # Step 3 : Move Back → Up
    set_column(up, 2, reverse(get_column(back, 0)))

    # Step 4 : Move Down → Back
    set_column(back, 0, reverse(get_column(down, 2)))

    # Step 5 : Move Front → Down
    set_column(down, 2, get_column(front, 2))

    # Step 6 : Move Temp → Front
    set_column(front, 2, temp)







def U1(cube, orientation):

    up = cube[orientation["Up"]]
    front = cube[orientation["Front"]]
    right = cube[orientation["Right"]]
    back = cube[orientation["Back"]]
    left = cube[orientation["Left"]]

    # Rotate Up face
    rotate_face_clockwise(up)

    # Save Front top row
    temp = get_row(front, 0)

    # Left → Front
    set_row(front, 0, get_row(left, 0))

    # Back → Left
    set_row(left, 0, get_row(back, 0))

    # Right → Back
    set_row(back, 0, get_row(right, 0))

    # Temp → Right
    set_row(right, 0, temp)






def U2(cube, orientation):

    up = cube[orientation["Up"]]
    front = cube[orientation["Front"]]
    right = cube[orientation["Right"]]
    back = cube[orientation["Back"]]
    left = cube[orientation["Left"]]

    rotate_face_anticlockwise(up)

    temp = get_row(front, 0)

    # Right → Front
    set_row(front, 0, get_row(right, 0))

    # Back → Right
    set_row(right, 0, get_row(back, 0))

    # Left → Back
    set_row(back, 0, get_row(left, 0))

    # Temp → Left
    set_row(left, 0, temp)







def L1(cube, orientation):

    left = cube[orientation["Left"]]
    up = cube[orientation["Up"]]
    front = cube[orientation["Front"]]
    down = cube[orientation["Down"]]
    back = cube[orientation["Back"]]

    # Rotate Left face
    rotate_face_clockwise(left)

    temp = get_column(up, 0)

    # Back → Up
    set_column(up, 0, reverse(get_column(back, 2)))

    # Down → Back
    set_column(back, 2, reverse(get_column(down, 0)))

    # Front → Down
    set_column(down, 0, get_column(front, 0))

    # Temp → Front
    set_column(front, 0, temp)









def L2(cube, orientation):

    left = cube[orientation["Left"]]
    up = cube[orientation["Up"]]
    front = cube[orientation["Front"]]
    down = cube[orientation["Down"]]
    back = cube[orientation["Back"]]

    rotate_face_anticlockwise(left)

    temp = get_column(up, 0)

    # Front → Up
    set_column(up, 0, get_column(front, 0))

    # Down → Front
    set_column(front, 0, get_column(down, 0))

    # Back → Down
    set_column(down, 0, reverse(get_column(back, 2)))

    # Temp → Back
    set_column(back, 2, reverse(temp))










def F1(cube, orientation):

    front = cube[orientation["Front"]]
    up = cube[orientation["Up"]]
    right = cube[orientation["Right"]]
    down = cube[orientation["Down"]]
    left = cube[orientation["Left"]]

    # Rotate Front face
    rotate_face_clockwise(front)

    # Save Up bottom row
    temp = get_row(up, 2)

    # Left → Up
    set_row(up, 2, reverse(get_column(left, 2)))

    # Down → Left
    set_column(left, 2, get_row(down, 0))

    # Right → Down
    set_row(down, 0, reverse(get_column(right, 0)))

    # Temp → Right
    set_column(right, 0, temp)







def F2(cube, orientation):

    front = cube[orientation["Front"]]
    up = cube[orientation["Up"]]
    right = cube[orientation["Right"]]
    down = cube[orientation["Down"]]
    left = cube[orientation["Left"]]

    rotate_face_anticlockwise(front)

    temp = get_row(up, 2)

    # Right → Up
    set_row(up, 2, get_column(right, 0))

    # Down → Right
    set_column(right, 0, reverse(get_row(down, 0)))

    # Left → Down
    set_row(down, 0, get_column(left, 2))

    # Temp → Left
    set_column(left, 2, reverse(temp))