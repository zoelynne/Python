import numpy as np
x=np.array([1, 2, 3, 4, 5])
y=np.array([6, 7, 8, 9, 10])
xEven=x[1:5:2]
xOdd=x[0:5:2]

yEven=y[0:5:2]
yOdd=y[1:5:2]

print(f"Los números pares del primer arreglo son {xEven}, Los impares son {xOdd}")
print(f"Los números pares del segundo arreglo son {yEven}, Los impares son {yOdd}")