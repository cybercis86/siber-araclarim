sunucu_loglari = [
    "192.168.1.10 - Giriş Başarılı",
    "192.168.1.15 - Giriş Başarılı",
    "45.33.22.11 - Hatalı Şifre",
    "45.33.22.11 - Hatalı Şifre",
    "45.33.22.11 - Hatalı Şifre",
    "192.168.1.20 - Giriş Başarılı"
]
hata_sayaci = 0
engellenen_ipler =[]
for kayit in sunucu_loglari:
    if "45.33.22.11 - Hatalı Şifre" in kayit:
        hata_sayaci = hata_sayaci + 1
        print("Uyarı! Şüpheli deneme sayısı:", hata_sayaci)
        if hata_sayaci == 3:
            engellenen_ipler.append("45.33.22.11")
            print("GÜVENLİK DUVARI DEVREDE! IP Engellendi:", engellenen_ipler)

