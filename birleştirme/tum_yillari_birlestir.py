import pandas as pd
import os
import re

kaynak_klasor = 'Versiyon01_TekUcakTipi_csv' 
cikti_dosyasi = 'Tum_Yillar_Sirali_Birlesik.csv'
tarih_sutunu = 'FL_DATE'


def dosya_sirala_key(dosya_adi):
    
    sayilar = re.findall(r'\d+', dosya_adi)
    return [int(s) for s in sayilar]


if not os.path.exists(kaynak_klasor):
    print(f"HATA: '{kaynak_klasor}' klasörü bulunamadı!")
    exit()


dosya_listesi = [f for f in os.listdir(kaynak_klasor) if f.endswith('.csv')]
dosya_listesi.sort(key=dosya_sirala_key)

toplam_dosya = len(dosya_listesi)
print(f"Toplam {toplam_dosya} dosya kronolojik sırayla birleştirilecek...")


for i, dosya_adi in enumerate(dosya_listesi, 1):
    dosya_yolu = os.path.join(kaynak_klasor, dosya_adi)
    print(f"[{i}/{toplam_dosya}] İşleniyor: {dosya_adi}")
    
    try:
        
        df = pd.read_csv(dosya_yolu, low_memory=False)
        
        
        if tarih_sutunu in df.columns:
            df[tarih_sutunu] = pd.to_datetime(df[tarih_sutunu])
            df = df.sort_values(by=tarih_sutunu)
            
            df[tarih_sutunu] = df[tarih_sutunu].dt.strftime('%Y-%m-%d')
        
        if i == 1:
            
            df.to_csv(cikti_dosyasi, index=False, mode='w', encoding='utf-8')
        else:
            
            df.to_csv(cikti_dosyasi, index=False, mode='a', header=False, encoding='utf-8')
            
    except Exception as e:
        print(f"!! {dosya_adi} işlenirken hata oluştu: {e}")

print("\n" + "="*40)
print(f"İŞLEM BAŞARIYLA TAMAMLANDI!")
print(f"Sıralı dev dosya oluşturuldu: {cikti_dosyasi}")
print("="*40)