import socket
from datetime import datetime

# Siber güvenlikte en kritik yaygın portlar ve servis isimleri
YAYGIN_PORTLAR = {
    21: "FTP (Dosya Transferi)",
    22: "SSH (Güvenli Uzak Bağlantı)",
    23: "Telnet (Şifresiz Uzak Bağlantı)",
    25: "SMTP (E-posta Gönderim)",
    53: "DNS (Alan Adı Sistemi)",
    80: "HTTP (Web Sunucusu)",
    110: "POP3 (E-posta Alım)",
    143: "IMAP (E-posta Yönetim)",
    443: "HTTPS (Güvenli Web Sunucusu)",
    445: "SMB (Dosya Paylaşımı)",
    3306: "MySQL (Veritabanı)",
    3389: "RDP (Uzak Masaüstü)",
    8080: "HTTP-Proxy (Alternatif Web)"
}

def port_tara(hedef):
    try:
        # Alan adı girildiyse IP adresine çevir
        hedef_ip = socket.gethostbyname(hedef)
    except socket.gaierror:
        print("\n[!] Hata: Hedef adres çözümlenemedi. İnternet bağlantınızı veya adresi kontrol edin.")
        return

    print("-" * 55)
    print(f"[*] Hedef       : {hedef} ({hedef_ip})")
    print(f"[*] Başlangıç   : {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 55)

    acik_port_sayisi = 0

    for port, servis in YAYGIN_PORTLAR.items():
        # Yeni bir soket bağlantısı oluştur
        soket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        soket.settimeout(1) # Her port için en fazla 1 saniye bekle

        sonuc = soket.connect_ex((hedef_ip, port))
        if sonuc == 0:
            print(f"[+] Port {port:<5} AÇIK  --> {servis}")
            acik_port_sayisi += 1
        soket.close()

    print("-" * 55)
    print(f"[*] Tarama tamamlandı. Toplam {acik_port_sayisi} açık port bulundu.")

if __name__ == "__main__":
    print("=== Python Port Tarayıcı (Keşif Aracı) ===")
    hedef_adres = input("Hedef IP veya alan adı girin (örn: scanme.nmap.org): ").strip()
    
    if hedef_adres:
        port_tara(hedef_adres)
    else:
        print("[!] Geçerli bir adres girmediniz.")
