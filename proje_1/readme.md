# 🛒 E-Ticaret Veri Analizi Aracı (E-Commerce Analyzer)

Bu proje, e-ticaret sitelerine ait **Sepet (Basket)** ve **Müşteri (Customer)** verilerini analiz ederek, işletme sahiplerine ve veri analistlerine görsel ve metin tabanlı kapsamlı raporlar sunan bir Python aracıdır.

## 🚀 Özellikler

Kod, `EcommerceAnalyzer` sınıfı altında şu işlemleri otomatik olarak gerçekleştirir:

1.  **Akıllı Veri Yükleme & Temizleme:**
    * CSV dosyalarını yükler.
    * Sütun isimlerindeki boşlukları temizler ve küçük harfe çevirir.
    * Farklı sütun isimlendirmelerini (örn: `price`, `fiyat`, `tutar`) otomatik algılar.
2.  **Veri Birleştirme (Merging):**
    * Sepet ve Müşteri verilerini ortak ID üzerinden eşleştirir.
3.  **İstatistiksel Analiz:**
    * Toplam satış, ortalama sepet tutarı, en pahalı/ucuz ürünler.
    * En çok satan ürünler ve kategoriler.
    * Şehir bazlı müşteri dağılımı.
4.  **Otomatik Görselleştirme (Matplotlib & Seaborn):**
    * 📊 **En Çok Satan Ürünler** (Yatay Bar Grafiği)
    * 🏙️ **Şehirlere Göre Müşteri Dağılımı**
    * 💰 **Fiyat Dağılımı** (Histogram ve Boxplot)
    * 🍕 **Kategori Satış Dağılımı** (Pasta veya Bar Grafiği)
    * *Not: Tüm grafikler raporlamaya uygun beyaz arka plan ile kaydedilir.*
5.  **Aksiyon Odaklı Raporlama:**
    * Analiz sonuçlarını ve **"Acil Eylem Planı"** önerilerini içeren `analiz_raporu.txt` dosyasını oluşturur.

## 📋 Gereksinimler

Projeyi çalıştırmak için aşağıdaki Python kütüphanelerinin yüklü olması gerekir:

```bash
pip install pandas numpy matplotlib seaborn