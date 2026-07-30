class Kitob:
    def __init__(self,nomi,muallif,sahifa):
        self.nomi=nomi
        self.muallif=muallif
        self.sahifa=sahifa
    
    def __str__(self):
        return f"{self.nomi}({self.muallif}) -  {self.sahifa} sahifa"
    
    def __len__(self):
        return self.sahifa
    
    def __eq__(self, value):
        if isinstance(value,Kitob):
            return  self.sahifa == value.sahifa
        return False

    def __lt__(self, other):
        if isinstance(other,Kitob):
            return self.sahifa < other.sahifa
        return False
    def __gt__(self, other):
        if isinstance(other,Kitob):
            return self.sahifa > other.sahifa
        return False
    
k1 = Kitob("Alkimyogar", "Paulo Koelo", 208)
k2 = Kitob("Jinoyat va jazo", "Fyodor Dostoyevskiy", 671)
k3 = Kitob("Shum bola", "G'afur G'ulom", 320)
k4 = Kitob("1984", "Jorj Oruell", 328)
kitobla=[k1,k2,k3,k4]
saralangan_kitoblar=sorted(kitobla)
print(k1)
print(len(k2))
print(k1 == k3)
print(k2 < k3)
print(k3 > k4)
print(f"\n{"-"*10} Saralangan Kitoblar ro'yxati {"-"*10}\n")
for kitob in saralangan_kitoblar:
    print(kitob)