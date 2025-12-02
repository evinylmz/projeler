import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Grafik stili
plt.style.use('ggplot')

def load_data(file_path):
    """
    Veriyi yükler, sütun isimlerini düzenler ve tarihi indeksler.
    """
    try:
        # DİKKAT: Verin noktalı virgül (;) ile ayrıldığı için sep=';' parametresini ekledik.
        df = pd.read_csv(file_path, sep=';')
        
        # Sütun isimlerini daha kolay kullanım için İngilizce kısa hallerine çevirelim
        df.rename(columns={
            'time': 'Date',
            'precipitation_sum (mm)': 'Rain',
            'snowfall_sum (cm)': 'Snow'
        }, inplace=True)
        
        # Tarih formatını ayarla
        df['Date'] = pd.to_datetime(df['Date'])
        df.set_index('Date', inplace=True)
        
        # Başlangıçtaki boş (NaN) verileri temizleyelim (Mart başındaki boş günler gibi)
        df.dropna(subset=['Rain', 'Snow'], how='all', inplace=True)
        
        print("✅ Veri başarıyla yüklendi ve temizlendi.")
        return df
    except Exception as e:
        print(f"❌ Veri yüklenirken hata oluştu: {e}")
        return None

def exploratory_data_analysis(df):
    """
    Yağış ve Kar verileri için istatistiksel analiz.
    """
    print("\n--- KEŞİFSEL VERİ ANALİZİ (EDA) ---")
    
    print(f"Analiz Edilen Gün Sayısı: {len(df)}")
    print("\nTemel İstatistikler:\n", df.describe())
    
    # Yağışlı gün sayısı (0'dan büyük olan günler)
    rainy_days = df[df['Rain'] > 0].count()['Rain']
    snowy_days = df[df['Snow'] > 0].count()['Snow']
    
    print(f"\n🌧️ Yağmurlu Gün Sayısı: {rainy_days}")
    print(f"🌨️ Karlı Gün Sayısı: {snowy_days}")
    
    # En çok yağış yağan gün
    max_rain_val = df['Rain'].max()
    max_rain_date = df['Rain'].idxmax().date()
    print(f"🌊 En Yoğun Yağış: {max_rain_val} mm ({max_rain_date})")

    return df

def visualize_data(df):
    """
    Yağış grafiklerini çizer.
    """
    print("\n--- VERİ GÖRSELLEŞTİRME ---")
    
    # 1. Günlük Yağış Grafiği (Line Plot)
    plt.figure(figsize=(14, 6))
    plt.plot(df.index, df['Rain'], label='Günlük Yağış (mm)', color='tab:blue', linewidth=1.5)
    plt.title('Zaman İçindeki Yağış Miktarı')
    plt.xlabel('Tarih')
    plt.ylabel('Yağış (mm)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # 2. Aylık Toplam Yağış (Bar Plot)
    # Veriyi aylık olarak yeniden örnekleyip (resample) topluyoruz
    monthly_rain = df['Rain'].resample('ME').sum() # Pandas sürümüne göre 'M' veya 'ME'
    
    plt.figure(figsize=(10, 6))
    monthly_rain.plot(kind='bar', color='tab:cyan', edgecolor='black')
    plt.title('Aylık Toplam Yağış Miktarları')
    plt.xlabel('Ay')
    plt.ylabel('Toplam Yağış (mm)')
    # X eksenindeki tarihleri düzeltmek için (Sadece Ay-Yıl)
    plt.xticks(rotation=45, ha='right', ticks=range(len(monthly_rain)), labels=[x.strftime('%Y-%m') for x in monthly_rain.index])
    plt.tight_layout()
    plt.show()

    # 3. Yağış Histogramı (Sıfır olmayan günler için)
    rain_only = df[df['Rain'] > 0]['Rain']
    plt.figure(figsize=(8, 5))
    plt.hist(rain_only, bins=20, color='tab:purple', edgecolor='black', alpha=0.7)
    plt.title('Yağış Şiddeti Dağılımı (Sadece Yağışlı Günler)')
    plt.xlabel('Yağış Miktarı (mm)')
    plt.ylabel('Gün Sayısı')
    plt.show()

def generate_report(df):
    """
    Genel sonuç raporu.
    """
    print("\n--- SONUÇ RAPORU ---")
    total_rain = df['Rain'].sum()
    total_snow = df['Snow'].sum()
    
    print(f"📅 Dönem: {df.index.min().date()} - {df.index.max().date()}")
    print(f"💧 Toplam Yağan Yağmur: {total_rain:.2f} mm")
    print(f"❄️ Toplam Yağan Kar: {total_snow:.2f} cm")
    
    # Mevsimsel basit bir yorum (Ay bazında)
    # En yağışlı ayın bulunması
    monthly_sum = df['Rain'].resample('ME').sum()
    wettest_month = monthly_sum.idxmax().strftime('%B %Y')
    print(f"📅 En Yağışlı Ay: {wettest_month} ({monthly_sum.max():.2f} mm)")

# --- ANA PROGRAM ---
if __name__ == "__main__":
    # Dosya adını buraya yaz (senin dosyanın adı neyse)
    FILE_PATH = r"C:\Users\evinn\Desktop\yzt_projeler\proje_2\weather_data.csv"
    
    dataset = load_data(FILE_PATH)
    
    if dataset is not None:
        dataset = exploratory_data_analysis(dataset)
        visualize_data(dataset)
        generate_report(dataset)