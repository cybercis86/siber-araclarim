# 🛡️ Web Dizin ve Gizli Sayfa Tarayıcı (Python)

Bu araç, hedef web sitelerindeki gizli dizinleri, yönetim panellerini ve hassas dosyaları (`robots.txt`, `/admin`, `/ftp` vb.) otomatik olarak tespit etmek amacıyla Python ile geliştirilmiştir.

## 🚀 Özellikler
- **Hızlı Dizin Taraması:** Belirlenen kelime listesini (Wordlist) hedef URL'nin sonuna ekleyerek saniyeler içinde kontrol eder.
- **HTTP Durum Kontrolü:** Sunucudan dönen yanıt kodlarını (`200 OK`) analiz ederek aktif sayfaları raporlar.
- **Sıfır Bağımlılık:** Ekstra kütüphane kurulumu gerektirmeden Python'ın yerleşik `urllib` modülü ile çalışır.

## 💻 Kullanım
1. `dizin_tarayici.py` dosyasındaki `hedef_site` değişkenine izinli test adresini yazın.
2. Kodu çalıştırın:
   ```bash
   python dizin_tarayici.py
   ```

> ⚠️ **Yasal Uyarı:** Bu araç yalnızca eğitim ve yazılı izni alınmış yasal sızma testi (Bug Bounty / Pentest) çalışmaları için geliştirilmiştir.
