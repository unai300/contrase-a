import random
my_list=["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "A", "S", "D", "F", "G", "H", "J", "K", "L", "Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P", "Z", "X", "C", "V", "B", "N", "M"]
x=int(input("di una longitud de contraseña:"))
almacenamiento = ""
for i in range(x):
    almacenamiento += random.choice(my_list)
print (almacenamiento)
