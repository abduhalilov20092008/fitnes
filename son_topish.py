import random


def bir_oyin():
    """Bitta o'yin: kompyuter son o'ylaydi, o'yinchi topadi."""
    # 1 dan 50 gacha tasodifiy son tanlanadi (1 va 50 ham kiradi)
    maxfiy_son = random.randint(1, 50)
    urinishlar = 0

    print("\nMen 1 dan 50 gacha son o'yladim. Topib ko'ring!")

    while True:
        # Foydalanuvchi son o'rniga boshqa narsa yozsa, qayta so'raymiz
        matn = input("Taxminingiz (to'xtatish uchun 'chiqish'): ").strip().lower()

        # O'yinchi istalgan paytda o'yinni to'xtata oladi
        if matn == "chiqish":
            print(f"O'yin to'xtatildi. Men o'ylagan son: {maxfiy_son}")
            return False

        try:
            taxmin = int(matn)
        except ValueError:
            print("Iltimos, butun son kiriting.")
            continue

        # Chegaradan tashqari son urinish hisoblanmaydi
        if not 1 <= taxmin <= 50:
            print("Son 1 dan 50 gacha bo'lishi kerak.")
            continue

        urinishlar += 1

        # Taxminni maxfiy son bilan solishtiramiz
        if taxmin < maxfiy_son:
            print("Kattaroq")
        elif taxmin > maxfiy_son:
            print("Kichikroq")
        else:
            print(f"Tabriklayman! {maxfiy_son} sonini {urinishlar} ta urinishda topdingiz.")
            return True


def yana_oynaysizmi():
    """'ha' bo'lsa True, 'yo'q' bo'lsa False qaytaradi."""
    while True:
        javob = input("Yana o'ynaysizmi? (ha/yo'q): ").strip().lower()
        # Turli xil tutuq belgilarini bitta ko'rinishga keltiramiz
        for belgi in "‘’ʻʼ`":
            javob = javob.replace(belgi, "'")

        if javob == "ha":
            return True
        if javob.startswith("yo") or javob == "chiqish":
            return False
        print("Iltimos, 'ha' yoki 'yo'q' deb yozing.")


def main():
    # O'yinchi "yo'q" deguncha o'yin takrorlanadi
    while True:
        # "chiqish" yozilsa yoki "yo'q" deyilsa, sikl to'xtaydi
        if not bir_oyin() or not yana_oynaysizmi():
            print("O'yin tugadi. Xayr!")
            break


if __name__ == "__main__":
    main()