import socket
from datetime import datetime

# Siber güvenlik keşfinde en sık kontrol edilen yaygın alt alan adları
YAYGIN_SUBDOMAINLER = [
    "www", "mail", "ftp", "localhost", "webmail", "smtp", "pop", "ns1", "ns2",
    "cpanel", "whm", "autodiscover", "admin", "blog", "dev", "test", "staging",
    "api", "portal", "vpn", "m", "mobile", "shop", "store", "support", "help",
    "forum", "news", "beta", "demo", "backup", "db", "sql", "secure", "login",
    "testphp", "testasp", "testaspnet", "rest"
]

def subdomain_tara(ana_domain):
    # Kullanıcı başına http:// veya www. yazdıysa temizle
    ana_domain = ana_domain.replace("http://", "").replace("https://", "").replace("www.", "").strip("/")

    print("-" * 55)
    print(f"[*] Hedef Alan Adı : {ana_domain}")
    print(f"[*] Başlangıç      : {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 55)

    bulunan_sayisi = 0

    for sub in YAYGIN_SUBDOMAINLER:
        tam_adres = f"{sub}.{ana_domain}"
        try:
            # DNS üzerinden alt alan adının IP kaydı var mı kontrol et
            ip_adresi = socket.gethostbyname(tam_adres)
            print(f"[+] BULUNDU: {tam_adres:<28} --> IP: {ip_adresi}")
            bulunan_sayisi += 1
        except socket.gaierror:
            # Kayıt yoksa sessizce diğerine geç
            pass

    print("-" * 55)
    print(f"[*] Tarama tamamlandı. Toplam {bulunan_sayisi} aktif alt alan adı bulundu.")

if __name__ == "__main__":
    print("=== Python Subdomain (Alt Alan Adı) Tarayıcı ===")
    hedef = input("Hedef alan adını girin (örn: vulnweb.com): ").strip()

    if hedef:
        subdomain_tara(hedef)
    else:
        print("[!] Geçerli bir alan adı girmediniz.")
