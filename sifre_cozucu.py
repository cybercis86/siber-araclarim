sifreli_metin = input("Çözülecek şifreli mesajı yazın: ")
cozulmus_mesaj = ""
for harf in sifreli_metin:
    orijinal_karakter = chr(ord(harf) - 3)
    cozulmus_mesaj = cozulmus_mesaj + orijinal_karakter
print("Mesajın Orijinal Hali:", cozulmus_mesaj)
