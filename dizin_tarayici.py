import urllib.request
hedef_site ="https://demo.owasp-juice.shop"
gizli_sayfalar = ["admin", "ftp", "robots.txt", "login", "yedek", "panel", "gizli", "api"]
print("Tarama başlatılıyor...\n")
for sayfa in gizli_sayfalar:
    tam_adres = hedef_site + "/" + sayfa
    try:
        cevap = urllib.request.urlopen(tam_adres)
        if cevap.getcode() == 200:
            print("[+] BULDUM! Açık Sayfa:", tam_adres)
    except:
        print("[-] Kapalı veya Yok:", tam_adres)
print("\nTarama tamamlandı.")
