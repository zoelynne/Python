import numpy as np
#Suma de dos listas
u=[1,0]
v=[0,1]
z=[]
for i in range(len(u)):
    z.append(u[i]+v[i])
print(z)
#Resta de dos listas
u=[1,0]
v=[0,1]
z=[]
for i in range(len(u)):
    z.append(u[i]-v[i])
print(z)
#Suma de dos listas con numpy
u=np.array([1,0])
v=np.array([0,1])
print(u+v)
#Multiplicacion de un escalar por un vector
a=2
u=np.array([1,2,3])
print(a*u)

