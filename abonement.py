# Burgut Fitnes: abonement bir mashg'ulotga qanchadan tushishini hisoblaydi


def son_sora(savol):
    """0 dan katta butun son kiritilguncha qayta so'raydi."""
    while True:
        try:
            son = int(input(savol))
            if son > 0:
                return son
        except ValueError:
            pass
        print("Iltimos, 0 dan katta butun son kiriting.")


narx = son_sora("Abonement narxi (so'm): ")
hafta = son_sora("Haftasiga necha marta kelasiz: ")

mashgulotlar = hafta * 4  # bir oyda taxminan 4 hafta
print(f"Bir oyda {mashgulotlar} ta mashg'ulot")
print(f"Bitta mashg'ulot: {narx // mashgulotlar} so'm")
