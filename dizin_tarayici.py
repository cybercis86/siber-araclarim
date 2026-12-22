import urllib.request
import urllib.error
import ssl
from datetime import datetime

# SSL sertifika hatalarını aşmak için doğrulama bağlamı
SSL_BAGLAMI = ssl._create_unverified_context()

GIZLI_DIZINLER = [
    "admin", "login", "robots.txt", "sitemap.xml", "backup", "uploads",
    "images", "css", "js", "config", "test", "panel", "dashboard",
    "cpanel", "phpinfo.php", "info.php", ".git", ".env", "database",
    "db", "sql", "temp", "tmp", "old", "dev", "api", "secured", "user", "users"
]

def dizin_tara(hedef_url):
    if not hedef_url.startswith("http"):
        hedef_url = "https://" + hedef_url
    hedef_url = hedef_url.rstrip("/")

    print("-" * 60)
    print(f"[*] Hedef Site : {hedef_url}")
    print(f"[*] Başlangıç  : {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 60)

    bulunan = 0

    for dizin in GIZLI_DIZINLER:
        tam_url = f"{hedef_url}/{dizin}"
        try:
            istek = urllib.request.Request(tam_url, headers={"User-Agent": "Mozilla/5.0"})
            cevap = urllib.request.urlopen(istek, timeout=5, context=SSL_BAGLAMI)
            if cevap.status == 200:
                print(f"[+] AÇIK SAYFA (200 OK)      --> {tam_url}")
                bulunan += 1
        except urllib.error.HTTPError as e:
            if e.code == 403:
                print(f"[!] YASAKLI DİZİN (403)      --> {tam_url}")
                bulunan += 1
            elif e.code == 401:
                print(f"[!] ŞİFRE İSTİYOR (401)      --> {tam_url}")
                bulunan += 1
        except Exception:
            pass

    print("-" * 60)
    print(f"[*] Tarama tamamlandı. Toplam {bulunan} ilginç dizin/dosya bulundu.")

if __name__ == "__main__":
    print("=== Python Gelişmiş Web Dizin Tarayıcı ===")
    hedef = input("Hedef siteyi girin (örn: https://httpbin.org): ").strip()
    if hedef:
        dizin_tara(hedef)
