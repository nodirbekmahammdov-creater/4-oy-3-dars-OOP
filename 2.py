class Temperatura:
    def __init__(self, daraja, birlik):
        self.daraja = daraja
        self.birlik = birlik

    def __str__(self):
        return f"{self.daraja}°{self.birlik}"

    def __repr__(self):
        return f"Temperatura({self.daraja}, '{self.birlik}')"

    def __eq__(self, other):
        if isinstance(other, Temperatura):
            return self.daraja == other.daraja
        return False

    def __lt__(self, other):
        if isinstance(other, Temperatura):
            return self.daraja < other.daraja
        return False

    def __le__(self, other):
        if isinstance(other, Temperatura):
            return self.daraja <= other.daraja
        return False

    def __gt__(self, other):
        if isinstance(other, Temperatura):
            return self.daraja > other.daraja
        return False

    def __ge__(self, other):
        if isinstance(other, Temperatura):
            return self.daraja >= other.daraja
        return False

t1 = Temperatura(18, "C")
t2 = Temperatura(25, "C")
t3 = Temperatura(32, "F")
t4 = Temperatura(45, "F")
print(t1)
print(t2)
print(t3)
print(t4)
print("--------------------------------------------------------------------")
print(repr(t1))
print(repr(t2))
print(repr(t3))
print(repr(t4))
print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(t1 == t2)
print("--------------------------------------------------------------------")
print(t3 < t4)
print("--------------------------------------------------------------------")
print(t2 > t1)
print("--------------------------------------------------------------------")
print(t4 >= t3)
print("--------------------------------------------------------------------")
print(t1 <= t2)
print("--------------------------------------------------------------------")