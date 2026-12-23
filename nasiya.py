narx = int(input("Mahsulot narxi (so‘m): "))
oylar = int(input("Necha oyga bo‘lib to‘lanadi: "))

if narx <= 0 or oylar <= 0:
    print("Narx va oylar soni 0 dan katta bo‘lishi kerak.")
else:
    oylik = narx // oylar
    qoldi = narx

    for oy in range(1, oylar + 1): # sikl: har oy uchun
        if oy == oylar:
            tolov = qoldi
        else:
            tolov = oylik
        qoldi = qoldi - tolov

        tolov_matni = f"{tolov:,}".replace(",", " ")
        qoldi_matni = f"{qoldi:,}".replace(",", " ")
        print(f"{oy}-oy: {tolov_matni} so‘m to‘landi, qoldi {qoldi_matni} so‘m")