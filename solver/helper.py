# helper.py

#rotate face clockwise

def rotate_face_clockwise(face):

    temp = [
        [face[2][0], face[1][0], face[0][0]],
        [face[2][1], face[1][1], face[0][1]],
        [face[2][2], face[1][2], face[0][2]]
    ]

    for i in range(3):
        for j in range(3):
            face[i][j] = temp[i][j]



#rotate face anticlockwise


def rotate_face_anticlockwise(face):

    temp = [
        [face[0][2], face[1][2], face[2][2]],
        [face[0][1], face[1][1], face[2][1]],
        [face[0][0], face[1][0], face[2][0]]
    ]

    for i in range(3):
        for j in range(3):
            face[i][j] = temp[i][j]


#get column from a face

def get_column(face, index):

    column = []

    for i in range(3):
        column.append(face[i][index])

    return column   


#set column of a face


def set_column(face, index, values):

    for i in range(3):
        face[i][index] = values[i]


#reverse a list

def reverse(values):

    return values[::-1]

#get row from a face

def get_row(face, index):

    row = []

    for i in range(3):
        row.append(face[index][i])

    return row


#set row of a face

def set_row(face, index, values):

    for i in range(3):
        face[index][i] = values[i]