# 🛡️ Python Siber Güvenlik Araç Seti

Bu depo, siber güvenlik temellerini öğrenmek ve pratik yapmak amacıyla Python ile geliştirilmiş 8 farklı güvenlik, ağ keşfi ve analiz aracını içerir.

## 🧰 Depodaki Araçlar

1. **Web Dizin Tarayıcı (`dizin_tarayici.py`)**
   - Hedef web sitelerindeki gizli dizinleri, yönetim panellerini ve hassas dosyaları (`robots.txt`, `/admin`, `/ftp` vb.) HTTP durum kodlarını analiz ederek tespit eder.
2. **Subdomain (Alt Alan Adı) Tarayıcı (`subdomain_tarayici.py`)**
   - Hedef alan adına bağlı gizli veya unutulmuş alt alan adlarını (`admin.`, `dev.`, `test.`, `api.` vb.) DNS sorgularıyla tespit eder.
3. **Port Tarayıcı (`port_tarayici.py`)**
   - Hedef IP adresi veya alan adı üzerindeki açık ağ portlarını (FTP, SSH, HTTP, HTTPS, MySQL vb.) ve çalışan servisleri tespit eder.
4. **Temel Güvenlik Duvarı (`guvenlik_duvari.py`)**
   - Belirlenen IP adreslerini veya şüpheli ağ trafiği kurallarını filtreleyerek temel güvenlik duvarı mantığını simüle eder.
5. **PIN Kırıcı Simülatörü (`pin_kirici.py`)**
   - Kaba kuvvet (Brute-Force) saldırı mantığını kullanarak zayıf sayısal PIN kodlarının ne kadar hızlı tahmin edilebileceğini test eder.
6. **Saldırı Tespit Sistemi (`saldiri_tespit.py`)**
   - Ağ hareketlerini veya sistem kayıtlarını (log) izleyerek olağandışı ve şüpheli erişim girişimlerini raporlar.
7. **Şifre Gücü Analiz Aracı (`sifre_analiz.py`)**
   - Girilen parolaların uzunluğunu, karakter çeşitliliğini ve karmaşıklığını ölçerek güvenlik seviyesini değerlendirir.
8. **Şifreleme ve Şifre Çözücü (`sifre_cozucu.py`)**
   - Metinleri belirli algoritmalarla şifreler ve şifrelenmiş metinleri tekrar okunabilir hale dönüştürür.

## 💻 Kurulum ve Kullanım

1. Bilgisayarınıza projeyi indirin ve klasöre girin:
   ```bash
   git clone https://github.com
   cd siber-araclarim
   ```

2. Çalıştırmak istediğiniz aracın adını yazarak başlatın:
   ```bash
   python subdomain_tarayici.py
   ```
   *(Diğer araçlar için dosya adını değiştirmeniz yeterlidir; örneğin `python port_tarayici.py`)*

## ⚠️ Yasal Uyarı
Bu araçlar yalnızca eğitim, kişisel gelişim ve yazılı izni alınmış sistemlerde yasal güvenlik testleri yapmak amacıyla geliştirilmiştir. İzinsiz sistemlerde kullanılması kesinlikle yasaktır.
