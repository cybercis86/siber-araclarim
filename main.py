import os
import subprocess
import sys

ARACLAR = {
    "1": ("Web Dizin Tarayıcı", "dizin_tarayici.py"),
    "2": ("Subdomain (Alt Alan Adı) Tarayıcı", "subdomain_tarayici.py"),
    "3": ("Port Tarayıcı", "port_tarayici.py"),
    "4": ("Temel Güvenlik Duvarı", "guvenlik_duvari.py"),
    "5": ("PIN Kırıcı Simülatörü", "pin_kirici.py"),
    "6": ("Saldırı Tespit Sistemi (IDS)", "saldiri_tespit.py"),
    "7": ("Şifre Gücü Analiz Aracı", "sifre_analiz.py"),
    "8": ("Şifreleme ve Şifre Çözücü", "sifre_cozucu.py"),
}

def menu_goster():
    while True:
        print("\n" + "=" * 55)
        print("   🛡️  PYTHON SİBER GÜVENLİK ARAÇ SETİ (ANA MENÜ)  🛡️")
        print("=" * 55)
        for numara, (isim, dosya) in ARACLAR.items():
            print(f"  [{numara}] {isim} ({dosya})")
        print("  [0] Çıkış")
        print("=" * 55)

        secim = input("Çalıştırmak istediğiniz aracın numarasını girin: ").strip()

        if secim == "0":
            print("\n[*] Çıkış yapılıyor. İyi çalışmalar!")
            break
        elif secim in ARACLAR:
            isim, dosya = ARACLAR[secim]
            if os.path.exists(dosya):
                print(f"\n[*] {isim} başlatılıyor...\n")
                subprocess.run([sys.executable, dosya])
            else:
                print(f"\n[!] Uyarı: '{dosya}' dosyası bu klasörde bulunamadı.")
                print("    Tüm araçların main.py ile aynı klasörde olduğundan emin olun.")
        else:
            print("\n[!] Geçersiz seçim, lütfen listedeki numaralardan birini girin.")

if __name__ == "__main__":
    menu_goster()
