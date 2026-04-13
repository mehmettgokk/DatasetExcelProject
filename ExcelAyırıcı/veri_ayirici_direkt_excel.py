import pandas as pd
import os


girdi_klasoru = 'Versiyon01_TekUcakTipi_csv' 
cikti_klasoru = 'Havayolu_Bazli_Raporlar'


olasi_sutunlar = ['OP_UNIQUE_CARRIER', 'OP_CARRIER']

if not os.path.exists(cikti_klasoru):
    os.makedirs(cikti_klasoru)

print("İşlem başlatılıyor. 17 yıllık veri havayollarına göre ayrıştırılacak...")


dosya_listesi = [f for f in os.listdir(girdi_klasoru) if f.endswith('.csv')]
toplam_dosya = len(dosya_listesi)

for i, dosya_adi in enumerate(dosya_listesi, 1):
    dosya_yolu = os.path.join(girdi_klasoru, dosya_adi)
    print(f"[{i}/{toplam_dosya}] İşleniyor: {dosya_adi}")
    
    try:

        df = pd.read_csv(dosya_yolu, low_memory=False)
        

        carrier_col = next((c for c in olasi_sutunlar if c in df.columns), None)
        if not carrier_col:
            print(f"!! HATA: {dosya_adi} içinde havayolu sütunu bulunamadı.")
            continue
            

        df['FL_DATE'] = pd.to_datetime(df['FL_DATE'])
        

        for carrier, grup in df.groupby(carrier_col):
            cikti_dosya_adi = f"{carrier}.csv"
            cikti_dosya_yolu = os.path.join(cikti_klasoru, cikti_dosya_adi)
            

            if not os.path.exists(cikti_dosya_yolu):
                grup.to_csv(cikti_dosya_yolu, index=False)
            else:
                grup.to_csv(cikti_dosya_yolu, mode='a', index=False, header=False)
                
    except Exception as e:
        print(f"!! {dosya_adi} işlenirken hata oluştu: {e}")


print("\nDağıtma bitti. Şimdi dosyalar tarihe göre sıralanıyor...")

havayolu_dosyalari = [f for f in os.listdir(cikti_klasoru) if f.endswith('.csv')]

for i, dosya in enumerate(havayolu_dosyalari, 1):
    dosya_yolu = os.path.join(cikti_klasoru, dosya)
    print(f"[{i}/{len(havayolu_dosyalari)}] Sıralanıyor: {dosya}")
    
    try:

        df_sorted = pd.read_csv(dosya_yolu, low_memory=False)
        

        df_sorted['FL_DATE'] = pd.to_datetime(df_sorted['FL_DATE'])
        df_sorted = df_sorted.sort_values(by='FL_DATE')
        

        df_sorted['FL_DATE'] = df_sorted['FL_DATE'].dt.strftime('%Y-%m-%d')
        

        df_sorted.to_csv(dosya_yolu, index=False)
        
    except Exception as e:
        print(f"!! {dosya} sıralanırken hata: {e}")

print("\n--- İŞLEM TAMAMLANDI ---")
print(f"Tüm havayolu dosyaları '{cikti_klasoru}' içinde hazır.")