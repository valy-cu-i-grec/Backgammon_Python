from Backend.tabla import Tabla
from Backend.zaruri import Zaruri

t = Tabla()
print(t)

z = Zaruri()

z.arunca()
print("Aleatoriu:", z, "| Dublă:", z.este_dubla())

z.seteaza(4, 4)
print("Dublă:", z, "| Dublă:", z.este_dubla())
z.foloseste(4)
print("După un 4:", z)

z.seteaza(2, 5)
z.foloseste(2)
z.foloseste(5)
print("După 2 și 5:", z, "| Mai are mutări:", z.mai_are_mutari())