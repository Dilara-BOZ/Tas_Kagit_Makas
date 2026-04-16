import random


def tas_kagit_makas():
    print("Taş-Kağıt-Makas oyununa hoş geldin!")
    print("5 hakkın var. Bakalım kim kazanacak!")

    secenekler = ["taş", "kağıt", "makas"]
    kullanici_skor = 0
    bilgisayar_skor = 0
    hak = 5  # Toplam hak sayısı

    while hak > 0:
        print(f"Kalan hakkın: {hak}")
        oyuncu_secimi = input("Seçimini yap (taş, kağıt, makas): ").lower()

        if oyuncu_secimi not in secenekler:
            print("Geçerli bir seçim yapmalısın: taş, kağıt veya makas.")
            continue

        bilgisayar_secimi = random.choice(secenekler)
        print(f"Bilgisayarın seçimi: {bilgisayar_secimi}")

        if oyuncu_secimi == bilgisayar_secimi:
            print("Berabere!")
        elif (oyuncu_secimi == "taş" and bilgisayar_secimi == "makas") or \
                (oyuncu_secimi == "kağıt" and bilgisayar_secimi == "taş") or \
                (oyuncu_secimi == "makas" and bilgisayar_secimi == "kağıt"):
            print("Tebrikler, bu turu kazandın!")
            kullanici_skor += 1
        else:
            print("Maalesef bu turu kaybettin.")
            bilgisayar_skor += 1

        hak -= 1

    # Oyun Sonu Sonuçları
    print("Oyun bitti! İşte sonuçlar:")
    print(f"Senin skorun: {kullanici_skor}")
    print(f"Bilgisayarın skoru: {bilgisayar_skor}")

    if kullanici_skor > bilgisayar_skor:
        print("Tebrikler! Oyunu sen kazandın!")
    elif kullanici_skor < bilgisayar_skor:
        print("Üzgünüm, oyunu bilgisayar kazandı.")
    else:
        print("Oyun berabere")


tas_kagit_makas()
