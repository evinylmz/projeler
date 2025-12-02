import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
from datetime import datetime

warnings.filterwarnings('ignore')

# Daha iyi görsel stil
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class EcommerceAnalyzer:
    def __init__(self, basket_path, customer_path):
        self.basket_path = basket_path
        self.customer_path = customer_path
        self.df_basket = None
        self.df_customer = None
        self.df_merged = None
        
    def load_data(self):
        """Verileri yükle"""
        print("📂 VERİLER YÜKLENİYOR...")
        
        try:
            self.df_basket = pd.read_csv(self.basket_path, encoding='utf-8')
            self.df_customer = pd.read_csv(self.customer_path, encoding='utf-8')
            
            print(f"✓ Sepet verisi: {self.df_basket.shape[0]} satır, {self.df_basket.shape[1]} sütun")
            print(f"✓ Müşteri verisi: {self.df_customer.shape[0]} satır, {self.df_customer.shape[1]} sütun")
            
            print("\n📦 SEPET VERİSİ BAŞLANGIÇ:")
            print(self.df_basket.head())
            print("\n📋 MÜŞTERİ VERİSİ BAŞLANGIÇ:")
            print(self.df_customer.head())
            
        except Exception as e:
            print(f"❌ Hata: {e}")
            
    def clean_and_merge(self):
        """Verileri temizle ve birleştir"""
        print("\n🧹 VERİ TEMİZLEME VE BİRLEŞTİRME...")
        
        # Sütun isimlerini standartlaştır
        self.df_basket.columns = self.df_basket.columns.str.strip().str.lower()
        self.df_customer.columns = self.df_customer.columns.str.strip().str.lower()
        
        print("\n🔍 SÜTUN İSİMLERİ:")
        print(f"Sepet sütunları: {list(self.df_basket.columns)}")
        print(f"Müşteri sütunları: {list(self.df_customer.columns)}")
        
        # Ortak müşteri ID'sini bul
        basket_customer_col = None
        customer_id_col = None
        
        for col in self.df_basket.columns:
            if 'customer' in col or 'müşteri' in col or 'musteri' in col:
                basket_customer_col = col
                print(f"✓ Sepette müşteri ID sütunu: {col}")
                break
                
        for col in self.df_customer.columns:
            if 'customer' in col or 'müşteri' in col or 'musteri' in col or ('id' in col and col != 'id'):
                customer_id_col = col
                print(f"✓ Müşteri dosyasında ID sütunu: {col}")
                break
        
        if basket_customer_col and customer_id_col:
            self.df_merged = pd.merge(
                self.df_basket, 
                self.df_customer, 
                left_on=basket_customer_col, 
                right_on=customer_id_col,
                how='left'
            )
            print(f"✓ Birleştirilmiş veri: {self.df_merged.shape}")
        else:
            print("⚠  Birleştirme yapılamadı, sadece sepet verisi kullanılacak")
            self.df_merged = self.df_basket.copy()
            
        # Eksik değer kontrolü
        missing = self.df_merged.isnull().sum()
        if missing.sum() > 0:
            print(f"\n⚠  {missing.sum()} eksik değer bulundu")
        
    def basic_analysis(self):
        """Temel analizler"""
        print("\n📈 TEMEL ANALİZLER")
        print("-" * 40)
        
        # Sepet analizi
        print("💰 SEPET ANALİZİ:")
        print(f"Toplam kayıt: {len(self.df_basket)}")
        
        # Fiyat sütunu ara
        price_cols = [col for col in self.df_basket.columns if 'price' in col or 'fiyat' in col or 'tutar' in col]
        if price_cols:
            price_col = price_cols[0]
            total_sales = self.df_basket[price_col].sum()
            avg_price = self.df_basket[price_col].mean()
            print(f"Toplam satış: {total_sales:,.2f} TL")
            print(f"Ortalama fiyat: {avg_price:,.2f} TL")
        
        # Ürün sütunu ara
        product_cols = [col for col in self.df_basket.columns if 'product' in col or 'ürün' in col or 'urun' in col]
        if product_cols:
            product_col = product_cols[0]
            unique_products = self.df_basket[product_col].nunique()
            print(f"Benzersiz ürün sayısı: {unique_products}")
            
            print("\n🏆 EN ÇOK SATAN 5 ÜRÜN:")
            top_products = self.df_basket[product_col].value_counts().head()
            for product, count in top_products.items():
                print(f"  {product}: {count} adet")
        
        # Müşteri analizi
        if self.df_customer is not None:
            print(f"\n👥 TOPLAM MÜŞTERİ: {len(self.df_customer)}")
            
            # Şehir sütunu ara
            city_cols = [col for col in self.df_customer.columns if 'city' in col or 'şehir' in col or 'sehir' in col]
            if city_cols:
                city_col = city_cols[0]
                print("\n🏙️  ŞEHİR DAĞILIMI (İlk 5):")
                top_cities = self.df_customer[city_col].value_counts().head()
                print(top_cities)
                
    def create_visualizations(self):
        """Görselleştirmeler oluştur - ARKA PLAN SORUNU DÜZELTİLDİ"""
        print("\n🎨 GÖRSELLEŞTİRMELER OLUŞTURULUYOR...")
        
        # Arka plan rengi için stil
        plt.rcParams['figure.facecolor'] = 'white'
        plt.rcParams['axes.facecolor'] = 'white'
        plt.rcParams['savefig.facecolor'] = 'white'
        
        # 1. En çok satılan ürünler
        product_cols = [col for col in self.df_basket.columns if 'product' in col or 'ürün' in col or 'urun' in col]
        if product_cols:
            product_col = product_cols[0]
            fig, ax = plt.subplots(figsize=(12, 7))
            fig.patch.set_facecolor('white')
            ax.set_facecolor('white')
            
            top_products = self.df_basket[product_col].value_counts().head(10)
            colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(top_products)))
            
            bars = ax.barh(range(len(top_products)), top_products.values, color=colors)
            ax.set_yticks(range(len(top_products)))
            ax.set_yticklabels(top_products.index, fontsize=10)
            ax.set_xlabel('Satış Miktarı', fontsize=12, fontweight='bold')
            ax.set_title('En Çok Satan 10 Ürün', fontsize=14, fontweight='bold', pad=20)
            ax.invert_yaxis()
            
            # Değerleri çubukların sonuna yaz
            for i, (bar, value) in enumerate(zip(bars, top_products.values)):
                ax.text(value + max(top_products.values)*0.01, 
                       bar.get_y() + bar.get_height()/2, 
                       f'{value:,}', 
                       va='center', fontsize=10, fontweight='bold')
            
            plt.tight_layout()
            plt.savefig('top_products.png', dpi=300, bbox_inches='tight', facecolor='white')
            plt.show()
            print("✓ Görsel 1: En çok satan ürünler kaydedildi (top_products.png)")
        
        # 2. Şehirlere göre müşteri dağılımı
        if self.df_customer is not None:
            city_cols = [col for col in self.df_customer.columns if 'city' in col or 'şehir' in col or 'sehir' in col]
            if city_cols:
                city_col = city_cols[0]
                fig, ax = plt.subplots(figsize=(12, 7))
                fig.patch.set_facecolor('white')
                ax.set_facecolor('white')
                
                city_dist = self.df_customer[city_col].value_counts().head(10)
                
                colors = plt.cm.Set3(np.linspace(0, 1, len(city_dist)))
                bars = ax.bar(range(len(city_dist)), city_dist.values, color=colors)
                ax.set_xticks(range(len(city_dist)))
                ax.set_xticklabels(city_dist.index, rotation=45, ha='right', fontsize=10)
                ax.set_xlabel('Şehir', fontsize=12, fontweight='bold')
                ax.set_ylabel('Müşteri Sayısı', fontsize=12, fontweight='bold')
                ax.set_title('Şehirlere Göre Müşteri Dağılımı', fontsize=14, fontweight='bold', pad=20)
                
                # Değerleri yaz
                for i, v in enumerate(city_dist.values):
                    ax.text(i, v + max(city_dist.values)*0.01, str(v), 
                           ha='center', va='bottom', fontsize=10, fontweight='bold')
                
                plt.tight_layout()
                plt.savefig('customer_by_city.png', dpi=300, bbox_inches='tight', facecolor='white')
                plt.show()
                print("✓ Görsel 2: Şehirlere göre müşteri dağılımı kaydedildi (customer_by_city.png)")
        
        # 3. Fiyat dağılımı
        price_cols = [col for col in self.df_basket.columns if 'price' in col or 'fiyat' in col or 'tutar' in col]
        if price_cols:
            price_col = price_cols[0]
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
            fig.patch.set_facecolor('white')
            ax1.set_facecolor('white')
            ax2.set_facecolor('white')
            
            # Histogram
            ax1.hist(self.df_basket[price_col], bins=30, color='skyblue', edgecolor='black', alpha=0.7)
            ax1.set_xlabel('Fiyat (TL)', fontsize=11, fontweight='bold')
            ax1.set_ylabel('Frekans', fontsize=11, fontweight='bold')
            ax1.set_title('Fiyat Dağılımı', fontsize=13, fontweight='bold')
            ax1.grid(True, alpha=0.3)
            
            # Box plot
            bp = ax2.boxplot(self.df_basket[price_col], vert=False, patch_artist=True)
            bp['boxes'][0].set_facecolor('lightgreen')
            bp['medians'][0].set_color('red')
            ax2.set_xlabel('Fiyat (TL)', fontsize=11, fontweight='bold')
            ax2.set_title('Fiyat Kutu Grafiği', fontsize=13, fontweight='bold')
            ax2.grid(True, alpha=0.3)
            
            fig.suptitle('Fiyat Analizi', fontsize=16, fontweight='bold', y=1.02)
            plt.tight_layout()
            plt.savefig('price_analysis.png', dpi=300, bbox_inches='tight', facecolor='white')
            plt.show()
            print("✓ Görsel 3: Fiyat analizi kaydedildi (price_analysis.png)")
        
        # 4. Kategori analizi (eğer varsa)
        category_cols = [col for col in self.df_basket.columns if 'category' in col or 'kategori' in col or 'kat' in col]
        if category_cols:
            category_col = category_cols[0]
            price_col = price_cols[0] if price_cols else None
            
            if price_col:
                fig, ax = plt.subplots(figsize=(10, 8))
                fig.patch.set_facecolor('white')
                ax.set_facecolor('white')
                
                category_sales = self.df_basket.groupby(category_col)[price_col].sum().sort_values(ascending=False)
                
                # En fazla 8 kategori göster
                if len(category_sales) > 8:
                    category_sales = category_sales.head(8)
                
                colors = plt.cm.tab20c(np.linspace(0, 1, len(category_sales)))
                wedges, texts, autotexts = ax.pie(
                    category_sales.values, 
                    labels=category_sales.index, 
                    autopct='%1.1f%%',
                    startangle=90, 
                    explode=[0.05]*len(category_sales), 
                    shadow=True,
                    colors=colors,
                    textprops={'fontsize': 10}
                )
                
                # Yüzde yazılarını kalın yap
                for autotext in autotexts:
                    autotext.set_fontweight('bold')
                    autotext.set_fontsize(11)
                
                ax.set_title('Kategorilere Göre Satış Dağılımı', fontsize=14, fontweight='bold', pad=20)
                ax.axis('equal')
                
                plt.tight_layout()
                plt.savefig('sales_by_category.png', dpi=300, bbox_inches='tight', facecolor='white')
                plt.show()
                print("✓ Görsel 4: Kategori analizi kaydedildi (sales_by_category.png)")
            else:
                # Sadece kategori sayısı
                fig, ax = plt.subplots(figsize=(10, 6))
                fig.patch.set_facecolor('white')
                ax.set_facecolor('white')
                
                category_counts = self.df_basket[category_col].value_counts().head(10)
                colors = plt.cm.Pastel1(np.linspace(0, 1, len(category_counts)))
                
                bars = ax.bar(range(len(category_counts)), category_counts.values, color=colors)
                ax.set_xticks(range(len(category_counts)))
                ax.set_xticklabels(category_counts.index, rotation=45, ha='right', fontsize=10)
                ax.set_xlabel('Kategori', fontsize=12, fontweight='bold')
                ax.set_ylabel('Ürün Sayısı', fontsize=12, fontweight='bold')
                ax.set_title('Kategorilere Göre Ürün Dağılımı', fontsize=14, fontweight='bold', pad=20)
                
                # Değerleri yaz
                for i, v in enumerate(category_counts.values):
                    ax.text(i, v + max(category_counts.values)*0.01, str(v), 
                           ha='center', va='bottom', fontsize=10, fontweight='bold')
                
                plt.tight_layout()
                plt.savefig('category_distribution.png', dpi=300, bbox_inches='tight', facecolor='white')
                plt.show()
                print("✓ Görsel 4: Kategori dağılımı kaydedildi (category_distribution.png)")
        
        print("\n✅ Tüm görseller beyaz arka planla kaydedildi!")
        
    def generate_report(self):
        """Rapor oluştur"""
        print("\n📋 ANALİZ RAPORU OLUŞTURULUYOR...")
        print("=" * 50)
        
        report_lines = []
        report_lines.append("=" * 60)
        report_lines.append("E-TİCARET SATIŞ ANALİZ RAPORU")
        report_lines.append("=" * 60)
        report_lines.append(f"Rapor Tarihi: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append("")
        
        # 1. Veri Özeti
        report_lines.append("1. VERİ ÖZETİ")
        report_lines.append("-" * 40)
        report_lines.append(f"Sepet Kayıt Sayısı: {len(self.df_basket):,}")
        report_lines.append(f"Müşteri Sayısı: {len(self.df_customer):,}" if self.df_customer is not None else "Müşteri Verisi: Yok")
        
        # 2. Satış Analizi
        report_lines.append("")
        report_lines.append("2. SATIŞ ANALİZİ")
        report_lines.append("-" * 40)
        
        price_cols = [col for col in self.df_basket.columns if 'price' in col or 'fiyat' in col or 'tutar' in col]
        if price_cols:
            price_col = price_cols[0]
            total_sales = self.df_basket[price_col].sum()
            avg_price = self.df_basket[price_col].mean()
            max_price = self.df_basket[price_col].max()
            min_price = self.df_basket[price_col].min()
            
            report_lines.append(f"Toplam Satış Tutarı: {total_sales:,.2f} TL")
            report_lines.append(f"Ortalama Ürün Fiyatı: {avg_price:,.2f} TL")
            report_lines.append(f"En Pahalı Ürün: {max_price:,.2f} TL")
            report_lines.append(f"En Ucuz Ürün: {min_price:,.2f} TL")
        
        # 3. Ürün Analizi
        product_cols = [col for col in self.df_basket.columns if 'product' in col or 'ürün' in col or 'urun' in col]
        if product_cols:
            product_col = product_cols[0]
            report_lines.append("")
            report_lines.append("3. ÜRÜN ANALİZİ")
            report_lines.append("-" * 40)
            
            unique_products = self.df_basket[product_col].nunique()
            report_lines.append(f"Toplam Benzersiz Ürün: {unique_products}")
            
            top_products = self.df_basket[product_col].value_counts().head(10)
            report_lines.append("\nEn Çok Satan 10 Ürün:")
            for i, (product, count) in enumerate(top_products.items(), 1):
                report_lines.append(f"  {i:2d}. {product}: {count} adet")
        
        # 4. Müşteri Analizi
        if self.df_customer is not None:
            city_cols = [col for col in self.df_customer.columns if 'city' in col or 'şehir' in col or 'sehir' in col]
            if city_cols:
                city_col = city_cols[0]
                report_lines.append("")
                report_lines.append("4. MÜŞTERİ ANALİZİ")
                report_lines.append("-" * 40)
                
                top_cities = self.df_customer[city_col].value_counts().head(10)
                report_lines.append("En Fazla Müşteriye Sahip 10 Şehir:")
                for i, (city, count) in enumerate(top_cities.items(), 1):
                    percentage = (count / len(self.df_customer)) * 100
                    report_lines.append(f"  {i:2d}. {city}: {count} müşteri (%{percentage:.1f})")
        
        # 5. ÖNERİLER
        report_lines.append("")
        report_lines.append("5. ÖNERİLER VE EYLEM PLANI")
        report_lines.append("-" * 40)
        
        # Otomatik öneriler oluştur
        recommendations = []
        
        if product_cols and len(top_products) > 0:
            top_product = top_products.index[0]
            recommendations.append(f"• {top_product} en çok satan üründür. Stok seviyesini artırın ve öne çıkarın.")
            
            if len(top_products) > 1:
                second_product = top_products.index[1]
                recommendations.append(f"• {second_product} ikinci en çok satan üründür. Cross-selling için kullanın.")
        
        if price_cols:
            avg_price = self.df_basket[price_col].mean()
            recommendations.append(f"• Ortalama fiyat {avg_price:.2f} TL. Bu fiyat bandında yeni ürünler ekleyin.")
        
        if self.df_customer is not None and city_cols:
            top_city = self.df_customer[city_col].value_counts().index[0]
            recommendations.append(f"• {top_city} en fazla müşteriye sahip şehirdir. Bu bölgeye özel kampanyalar düzenleyin.")
        
        # Önerileri ekle
        for i, rec in enumerate(recommendations, 1):
            report_lines.append(f"{i}. {rec}")
        
        report_lines.append("")
        report_lines.append("ACİL EYLEM PLANI:")
        report_lines.append("  1. Hafta: En çok satan ürünlerin stok kontrolü")
        report_lines.append("  2. Hafta: Müşteri yoğun bölgelerde pazarlama kampanyası")
        report_lines.append("  3. Hafta: Fiyat optimizasyonu analizi")
        report_lines.append("  4. Hafta: Müşteri geri bildirimlerini topla")
        
        report_lines.append("")
        report_lines.append("=" * 60)
        report_lines.append("RAPOR SONU")
        report_lines.append("=" * 60)
        
        # Ekrana yazdır
        for line in report_lines:
            print(line)
        
        # Dosyaya kaydet
        with open('analiz_raporu.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(report_lines))
        
        print("\n✅ Rapor 'analiz_raporu.txt' dosyasına kaydedildi!")
        
    def run_analysis(self):
        """Tüm analizi çalıştır"""
        print("🚀" * 20)
        print("E-TİCARET ANALİZİ BAŞLATILIYOR")
        print("🚀" * 20)
        
        try:
            self.load_data()
            self.clean_and_merge()
            self.basic_analysis()
            self.create_visualizations()
            self.generate_report()
            
            print("\n🎉" * 20)
            print("ANALİZ BAŞARIYLA TAMAMLANDI!")
            print("🎉" * 20)
            print("\n📁 OLUŞTURULAN DOSYALAR:")
            
            # Oluşan dosyaları listele
            import os
            files = [f for f in os.listdir('.') if f.endswith(('.png', '.txt')) and not f.startswith('ecommerce')]
            for file in files:
                size = os.path.getsize(file) / 1024  # KB cinsinden
                print(f"  • {file} ({size:.1f} KB)")
            
            print("\n📊 SONRAKİ ADIMLAR:")
            print("  1. PNG dosyalarını açarak görsellere bakın")
            print("  2. Rapor dosyasını okuyun")
            print("  3. Önerileri uygulamaya başlayın")
            
        except Exception as e:
            print(f"\n❌ Hata oluştu: {e}")
            print("Lütfen veri dosyalarını kontrol edin.")

# Ana program
if __name__ == "__main__":
    # Dosya yollarını girin - Windows için
    basket_file = r"C:\Users\evinn\Desktop\yzt_projeler\proje_1\basket_details.csv"
    customer_file = r"C:\Users\evinn\Desktop\yzt_projeler\proje_1\customer_details.csv"
    
    print(f"Sepet dosyası: {basket_file}")
    print(f"Müşteri dosyası: {customer_file}")
    print("-" * 50)
    
    # Analizi başlat
    analyzer = EcommerceAnalyzer(basket_file, customer_file)
    analyzer.run_analysis()