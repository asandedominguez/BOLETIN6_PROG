vector1 = [1, 2, 3]
vector2 = [4, 5, 6]
vector3 = [-1, 0]
vector4 = [0, 1]
vector5 = [1, 1]
lista = [
    [vector1[0]*vector3[0] + vector1[1]*vector4[0] + vector1[2]*vector5[0],
     vector1[0]*vector3[1] + vector1[1]*vector4[1] + vector1[2]*vector5[1]],
    [vector2[0]*vector3[0] + vector2[1]*vector4[0] + vector2[2]*vector5[0],
     vector2[0]*vector3[1] + vector2[1]*vector4[1] + vector2[2]*vector5[1]]
]
print("El producto de A x B es:", lista)