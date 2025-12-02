# 🌧️ Yağış Veri Analizi Projesi

Bu proje, Python kullanarak günlük yağış ve kar yağışı verilerini analiz eder. Veri setindeki zaman serisi verilerini işleyerek yağış rejimlerini, toplam yağış miktarlarını ve anormallikleri görselleştirir.

## 📋 Veri Seti Yapısı

Proje, noktalı virgül (`;`) ile ayrılmış CSV formatındaki verilerle çalışır. Veri seti şu sütunları içermektedir:

* `time`: Tarih (YYYY-AA-GG formatında)
* `precipitation_sum (mm)`: Günlük toplam yağış miktarı (milimetre cinsinden)
* `snowfall_sum (cm)`: Günlük toplam kar yağışı (santimetre cinsinden)

## 🛠️ Özellikler

Kod çalıştırıldığında aşağıdaki analizleri gerçekleştirir:

1.  **Veri Temizliği:** Eksik verilerin (NaN) temizlenmesi ve sütun isimlendirmesi.
2.  **İstatistiksel Analiz:**
    * Toplam yağışlı ve karlı gün sayısı.
    * Maksimum günlük yağış miktarı.
    * Ortalama değerler.
3.  **Görselleştirme:**
    * 📉 **Zaman Serisi Grafiği:** Günlük yağış miktarının değişimi.
    * 📊 **Aylık Sütun Grafiği:** Aylara göre toplam yağış miktarı.
    * 🟣 **Histogram:** Yağış şiddetinin dağılımı (Sadece yağışlı günler).

## 🚀 Kurulum

Gerekli kütüphaneleri yükleyin:

```bash
pip install pandas numpy matplotlib