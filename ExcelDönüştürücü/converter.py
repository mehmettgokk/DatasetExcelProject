import pandas as pd
import os


excel_dosyasi = 'NewMicrosoftExcelWorksheet.xlsx'

cikti_klasoru = 'CSV_DOSYALARI'



if not os.path.exists(cikti_klasoru):
    os.makedirs(cikti_klasoru)
    print(f"'{cikti_klasoru}' adında klasör oluşturuldu.")


try:
    xls = pd.ExcelFile(excel_dosyasi)
    sayfa_isimleri = xls.sheet_names
    print(f"Dosyada bulunan sayfalar: {sayfa_isimleri}")
except FileNotFoundError:
    print(f"HATA: '{excel_dosyasi}' adında bir dosya bulunamadı. Lütfen dosya adını kontrol edin.")
    exit()


for sayfa in sayfa_isimleri:
    print(f"'{sayfa}' sayfası işleniyor...")
    try:

        df = pd.read_excel(xls, sheet_name=sayfa)
        

        csv_dosya_yolu = os.path.join(cikti_klasoru, f"{sayfa}.csv")
        

        df.to_csv(csv_dosya_yolu, index=False, encoding='utf-8')
        
        print(f"'{sayfa}' sayfası başarıyla '{csv_dosya_yolu}' olarak kaydedildi.")
    except Exception as e:
        print(f"'{sayfa}' işlenirken bir hata oluştu: {e}")

print("\nTüm işlemler tamamlandı!")