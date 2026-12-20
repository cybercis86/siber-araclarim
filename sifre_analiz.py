def sifre_analiz(sifre):
    yasakli_liste = ["1234567890", "123456789012", "qwerty123456", "admin12345"]
    uzunluk = len(sifre)
    if sifre in yasakli_liste:
        print("TEHLİKE! Bu şifre herkesin bildiği yasaklı şifreler" )
    elif uzunluk < 6:
        print("ZAYIF ŞİFRE! Saniyeler içinde kırılabilir.")
    elif uzunluk < 10:
        print("ORTA ŞİFRE! Daha uzun yapmalısın.")
    else:
       print("GÜÇLÜ ŞİFRE! Kırılması çok zor.")
girilen = input("Test etmek istediğiniz şifreyi yazın: ")
sifre_analiz(girilen)
