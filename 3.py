class Talaba:
    def __init__(self, fullname, natijalar):
        self.fullname = fullname
        self.natijalar = natijalar

    def __str__(self):
        if not self.natijalar:
            return f"{self.fullname} — 0 ta fan, o'rtacha: 0.0"

        orta = sum(self.natijalar.values()) / len(self.natijalar)
        return f"{self.fullname} — {len(self.natijalar)} ta fan, o'rtacha: {orta:.1f}"

    def __len__(self):
        return len(self.natijalar)

    def __setattr__(self, key, value):
        if key == "natijalar":
            if not isinstance(value, dict):
                raise TypeError("Natijalar dict ko'rinishida bo'lishi kerak!")

            for subject, score in value.items():
                if not (0 <= score <= 100):
                    raise ValueError(f"{subject} fani uchun baho noto'g'ri!")

        super().__setattr__(key, value)

    def __getattr__(self, item):
        return f"'{item}' atributi topilmadi."


javohir = Talaba(
    "Javohir",
    {
        "Python": 92,
        "Tarix": 81,
        "Ingliz tili": 87
    }
)

dilshod = Talaba(
    "Dilshod",
    {
        "Matematika": 78,
        "Fizika": 84
    }
)
print(javohir)
print(len(javohir))
print("------------------------------------------------------")
print(dilshod)
print(len(dilshod))
print("------------------------------------------------------")
print(javohir.telefon)