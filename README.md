🌍 Ülke Bilgi CLI Uygulaması

Bu proje, Python kullanılarak geliştirilmiş basit bir komut satırı (CLI) uygulamasıdır. Kullanıcıdan alınan ülke ismine göre REST Countries API üzerinden veri çekerek ülke bilgilerini gösterir ve aynı zamanda bu verileri yerel bir JSON dosyasına kaydeder.

🚀 Özellikler
🌐 Ülke ismine göre arama yapma
🏛️ Başkent bilgisini gösterme
👥 Nüfus bilgisini görüntüleme
🗣️ Resmi dilleri listeleme
💱 Para birimi bilgisini alma
🌍 Bölge (kıta) bilgisi
🏳️ Bayrak görsel linki
💾 Aranan ülkeleri countries.json dosyasına kaydetme
🔁 Sürekli çalışan menü sistemi
🧰 Kullanılan Teknolojiler

Python 3
requests kütüphanesi
json modülü
REST Countries API
https://restcountries.com/

📁 Proje Yapısı

country-info-cli/
│
├── main.py
├── countries.json
└── README.md

⚙️ Uygulama Nasıl Çalışır?

Kullanıcı menüden bir seçim yapar:
1 → Ülke arama
2 → Çıkış
Kullanıcı ülke adını girer

API’ye istek gönderilir:

https://restcountries.com/v3.1/name/{ülke}

Gelen veriler işlenir:
Başkent
Nüfus
Dil(ler)
Para birimi
Bölge
Bayrak
Sonuç:
Terminalde gösterilir
countries.json dosyasına kaydedilir

▶️ Kurulum ve Çalıştırma

1. Gerekli kütüphaneyi yükle

pip install requests

2. Uygulamayı çalıştır

python main.py

💡 Örnek Çıktı

Ülke: Turkey  
Başkent: Ankara  
Nüfus: 85664944  
Dil: ['Turkish']  
Para Birimi: TRY  
Bölge: Asia  
Bayrak: https://flagcdn.com/w320/tr.png  

💾 Veri Kaydı

Tüm aranan ülkeler şu dosyada saklanır:

countries.json

Örnek veri formatı:

[
  {
    "ulke adi": "Turkey",
    "baskent": "Ankara",
    "nufus": 85664944,
    "dil": ["Turkish"],
    "para birimi": "TRY",
    "bolge": "Asia",
    "bayrak": "https://flagcdn.com/w320/tr.png"
  }
]

⚠️ Notlar

API kullanımı için API key gerekmez
İnternet bağlantısı gereklidir
Ülke bulunamazsa kullanıcı tekrar denemelidir
JSON dosyası otomatik oluşturulup güncellenir

👨‍💻 Geliştirici Notu

Bu proje şu konuları öğrenmek için hazırlanmıştır:

API kullanımı (requests)
JSON veri işleme
Dosya okuma/yazma işlemleri
CLI uygulama mantığı