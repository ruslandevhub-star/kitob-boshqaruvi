
kitaplar = {"Kecha va kunduz": 9}
parol = "admin123"

urinis = 3
durispa = False


def parol_tekseriw():
    """Paroldi soraydı hám tekseredi. Durıs bolsa durispa = True,
    qáte bolsa urinistı 1 ge kemeytip, neshewi qalǵanın shıǵaradı."""
    global urinis, durispa

    kiritilgen = input("Paroldi kirgiziń: ")
    if kiritilgen == parol:
        durispa = True
    else:
        urinis -= 1
        if urinis > 0:
            print(f"{urinis} urinis qaldı")


def menyu_kórsetiw():
    print("\n1. Kitaplar")
    print("2. Kitap qosıw")
    print("3. Bahasın ózgertiw")
    print("4. Kitaptı óshiriw")
    print("5. Shıǵıw")


def kitaplardı_kórsetiw():
    """Hár bir kitaptıń atın hám bahasın dollarda shıǵaradı.
    Kitap qalmaǵan bolsa "Dúkanda kitap joq" deydi."""
    if len(kitaplar) == 0:
        print("Dúkanda kitap joq")
    else:
        print("\n--- KITAPLAR ---")
        for kitap, baha in kitaplar.items():
            print(f"{kitap} - ${baha}")


def kitap_qosıw():
    """Jańa kitaptıń atın hám bahasın soraydı. Kitaptı dizimge qosadı
    hám "Kitap qosıldı!" deydi. Kitap aldınnan bar bolsa "Bul kitap bar" deydi."""
    at = input("Jańa kitap atı: ")
    if at in kitaplar:
        print("Bul kitap bar")
        return

    try:
        baha = int(input("Bahası (dollarda): "))
    except ValueError:
        print("San kirgiziw shárt!")
        return

    kitaplar[at] = baha
    print("Kitap qosıldı!")


def baha_ózgeriw():
    """Kitaptıń atın hám jańa bahasın soraydı. Kitap bar bolsa bahasın jańalaydı
    hám "Baha ózgerdi!" deydi, joq bolsa "Bunday kitap joq" deydi."""
    at = input("Kitap atı: ")
    if at not in kitaplar:
        print("Bunday kitap joq")
        return

    try:
        jańa_baha = int(input("Jańa baha (dollarda): "))
    except ValueError:
        print("San kirgiziw shárt!")
        return

    kitaplar[at] = jańa_baha
    print("Baha ózgerdi!")


def kitap_óshiriw():
    """Kitaptıń atın soraydı. Kitap bar bolsa onı dizimnen óshiredi
    hám "Kitap óshirildi!" deydi, joq bolsa "Bunday kitap joq" deydi."""
    at = input("Óshiriletuǵın kitap atı: ")
    if at in kitaplar:
        del kitaplar[at]
        print("Kitap óshirildi!")
    else:
        print("Bunday kitap joq")


while urinis > 0 and durispa == False:
    parol_tekseriw()

# 2. urinis pitse "Kiriw bloklandı" dep shigaradi
if urinis == 0:
    print("Kiriw bloklandı")

while durispa == True:
    menyu_kórsetiw()
    tańlaw = input("Tańlań (1-5): ")

    if tańlaw == "1":
        kitaplardı_kórsetiw()
    elif tańlaw == "2":
        kitap_qosıw()
    elif tańlaw == "3":
        baha_ózgeriw()
    elif tańlaw == "4":
        kitap_óshiriw()
    elif tańlaw == "5":
        print("Saw bolıń!")
        durispa = False
