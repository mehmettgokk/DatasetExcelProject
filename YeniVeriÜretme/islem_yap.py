import pandas as pd
import os
import random
import math


kaynak_klasor_adi = 'KaynakDosyalar'
hedef_klasor_v1 = 'Versiyon01_TekUcakTipi_csv'
hedef_klasor_v2 = 'Versiyon02_CokluUcakTipi_csv'

olasi_kaynak_sutun_adlari = ['OP_UNIQUE_CARRIER', 'OP_CARRIER']

hedef_sutun_yolcu_sayisi = 'PASSENGER_NUMBER'
hedef_sutun_ucak_tipi = 'AIRCRAFT_TYPE'
hedef_sutun_koltuk_sayisi = 'SEATS'
hedef_sutun_doluluk_orani = 'LOAD_FACTOR'
hedef_sutun_vip_durumu = 'VIP'

vip_sayisi = 4

doluluk_oran_katmanlari = [
    (0.05, 0.50, 0.80), (0.15, 0.80, 0.90),
    (0.30, 1.00, 1.00), (0.50, 0.90, 1.00)
]


havayolu_veritabani_v1 = {
    '9E': {'tip': 'Bombardier CRJ-900', 'koltuk': 76},  
    'AA': {'tip': 'Airbus A321-200', 'koltuk': 190},
    'AS': {'tip': 'Boeing 737 MAX 9', 'koltuk': 178},
    'B6': {'tip': 'Airbus A220-300', 'koltuk': 140},
    'DL': {'tip': 'Boeing 757-200', 'koltuk': 193},     
    'EV': {'tip': 'Embraer 175', 'koltuk': 76},         
    'F9': {'tip': 'Airbus A321neo', 'koltuk': 240},
    'G4': {'tip': 'Airbus A320-200', 'koltuk': 177},    
    'HA': {'tip': 'Airbus A330-200', 'koltuk': 278},   
    'MQ': {'tip': 'Embraer 175', 'koltuk': 76},        
    'NK': {'tip': 'Airbus A321neo', 'koltuk': 235},     
    'OH': {'tip': 'Bombardier CRJ-900', 'koltuk': 76},  
    'OO': {'tip': 'Embraer ERJ-170', 'koltuk': 70},     
    'UA': {'tip': 'Boeing 737-800', 'koltuk': 166},
    'WN': {'tip': 'Boeing 737-800', 'koltuk': 175},
    'YV': {'tip': 'Embraer 175', 'koltuk': 76},         
    'YX': {'tip': 'Embraer 175', 'koltuk': 76},         
    'QX': {'tip': 'Embraer 175', 'koltuk': 76},         
    'VX': {'tip': 'Airbus A320-200', 'koltuk': 149},
    'US': {'tip': 'Airbus A321-200', 'koltuk': 190},
    'FL': {'tip': 'Boeing 717-200', 'koltuk': 117},
    'CO': {'tip': 'Boeing 737-800', 'koltuk': 160},
    'NW': {'tip': 'Airbus A320-200', 'koltuk': 150},    
    'XE': {'tip': 'Embraer ERJ-145', 'koltuk': 50},
}

havayolu_veritabani_v2 = {

    'AA': [ 
        {'tip': 'Airbus A319-100', 'koltuk': 128}, {'tip': 'Airbus A320-200', 'koltuk': 150},
        {'tip': 'Airbus A321-200', 'koltuk': 190}, {'tip': 'Airbus A321-200T', 'koltuk': 102},
        {'tip': 'Airbus A321neo', 'koltuk': 196}, {'tip': 'Airbus A321XLR', 'koltuk': 155},
        {'tip': 'Boeing 737-800', 'koltuk': 172}, {'tip': 'Boeing 737 MAX 8', 'koltuk': 172},
        {'tip': 'Boeing 777-200ER', 'koltuk': 273}, {'tip': 'Boeing 777-300ER', 'koltuk': 304},
        {'tip': 'Boeing 787-8', 'koltuk': 234}, {'tip': 'Boeing 787-9', 'koltuk': 285}
    ],
    'DL': [ 
        {'tip': 'Airbus A220-100', 'koltuk': 109}, {'tip': 'Airbus A220-300', 'koltuk': 130},
        {'tip': 'Airbus A319-100', 'koltuk': 132}, {'tip': 'Airbus A320-200', 'koltuk': 157},
        {'tip': 'Airbus A321-200', 'koltuk': 191}, {'tip': 'Airbus A321neo', 'koltuk': 194},
        {'tip': 'Airbus A330-900neo', 'koltuk': 281}, {'tip': 'Airbus A350-900', 'koltuk': 306},
        {'tip': 'Boeing 717-200', 'koltuk': 110}, {'tip': 'Boeing 737-800', 'koltuk': 160},
        {'tip': 'Boeing 737-900ER', 'koltuk': 180}, {'tip': 'Boeing 757-200', 'koltuk': 193},
        {'tip': 'Boeing 757-300', 'koltuk': 234}
    ],
    'UA': [ 
        {'tip': 'Airbus A319-100', 'koltuk': 126}, {'tip': 'Airbus A320-200', 'koltuk': 150},
        {'tip': 'Airbus A321neo', 'koltuk': 200}, {'tip': 'Boeing 737-700', 'koltuk': 126},
        {'tip': 'Boeing 737-800', 'koltuk': 166}, {'tip': 'Boeing 737-900ER', 'koltuk': 179},
        {'tip': 'Boeing 737 MAX 8', 'koltuk': 166}, {'tip': 'Boeing 737 MAX 9', 'koltuk': 179},
        {'tip': 'Boeing 757-200', 'koltuk': 176}, {'tip': 'Boeing 757-300', 'koltuk': 234},
        {'tip': 'Boeing 767-300ER', 'koltuk': 203}, {'tip': 'Boeing 777-200ER', 'koltuk': 276},
        {'tip': 'Boeing 777-300ER', 'koltuk': 362}, {'tip': 'Boeing 787-8', 'koltuk': 243},
        {'tip': 'Boeing 787-9', 'koltuk': 290}, {'tip': 'Boeing 787-10', 'koltuk': 318}
    ],
    'HA': [ 
        {'tip': 'Airbus A330-200', 'koltuk': 278}, {'tip': 'Airbus A321neo', 'koltuk': 189},
        {'tip': 'Boeing 717-200', 'koltuk': 128}, {'tip': 'Boeing 787-9', 'koltuk': 300}
    ],
    'AS': [ 
        {'tip': 'Boeing 737-700', 'koltuk': 143}, {'tip': 'Boeing 737-800', 'koltuk': 159},
        {'tip': 'Boeing 737-900ER', 'koltuk': 178}, {'tip': 'Boeing 737 MAX 8', 'koltuk': 159},
        {'tip': 'Boeing 737 MAX 9', 'koltuk': 178}, {'tip': 'Embraer 175', 'koltuk': 76}
    ],


    'WN': [ 
        {'tip': 'Boeing 737-700', 'koltuk': 143}, {'tip': 'Boeing 737-800', 'koltuk': 175},
        {'tip': 'Boeing 737 MAX 8', 'koltuk': 175}
    ],
    'B6': [ 
        {'tip': 'Airbus A220-300', 'koltuk': 140}, {'tip': 'Airbus A320-200', 'koltuk': 162},
        {'tip': 'Airbus A321-200', 'koltuk': 159}, {'tip': 'Airbus A321neo', 'koltuk': 160},
        {'tip': 'Airbus A321LR', 'koltuk': 138}
    ],
    'NK': [ 
        {'tip': 'Airbus A319-100', 'koltuk': 145}, {'tip': 'Airbus A320neo', 'koltuk': 182},
        {'tip': 'Airbus A321-200', 'koltuk': 228}, {'tip': 'Airbus A321neo', 'koltuk': 235}
    ],
    'F9': [ 
        {'tip': 'Airbus A320neo', 'koltuk': 186}, {'tip': 'Airbus A321-200', 'koltuk': 230},
        {'tip': 'Airbus A321neo', 'koltuk': 240}
    ],
    'G4': [ 
        {'tip': 'Airbus A319-100', 'koltuk': 156}, {'tip': 'Airbus A320-200', 'koltuk': 177},
        {'tip': 'Boeing 737 MAX 7', 'koltuk': 155}
    ],


    '9E': [{'tip': 'Bombardier CRJ-900', 'koltuk': 76}, {'tip': 'Bombardier CRJ-700', 'koltuk': 69}],
    'MQ': [{'tip': 'Embraer 175', 'koltuk': 76}, {'tip': 'Embraer 170', 'koltuk': 65}],
    'OO': [{'tip': 'Bombardier CRJ-200', 'koltuk': 50}, {'tip': 'Bombardier CRJ-700', 'koltuk': 70}, 
           {'tip': 'Bombardier CRJ-900', 'koltuk': 76}, {'tip': 'Embraer ERJ-175', 'koltuk': 76}],
    'YX': [{'tip': 'Embraer 175', 'koltuk': 76}, {'tip': 'Embraer 170', 'koltuk': 70}],
    'QX': [{'tip': 'Embraer 175', 'koltuk': 76}],
    'YV': [{'tip': 'Embraer 175', 'koltuk': 76}],
    'OH': [{'tip': 'Bombardier CRJ-900', 'koltuk': 76}, {'tip': 'Bombardier CRJ-700', 'koltuk': 69}],
    'EV': [{'tip': 'Embraer 175', 'koltuk': 76}, {'tip': 'Embraer ERJ-145', 'koltuk': 50}],

    'VX': [{'tip': 'Airbus A321neo', 'koltuk': 185}, {'tip': 'Airbus A320-200', 'koltuk': 149}, 
           {'tip': 'Airbus A319-100', 'koltuk': 119}],
    'US': [{'tip': 'Airbus A330-200', 'koltuk': 258}, {'tip': 'Airbus A321-200', 'koltuk': 190}, 
           {'tip': 'Airbus A319-100', 'koltuk': 124}],
    'FL': [{'tip': 'Boeing 737-700', 'koltuk': 137}, {'tip': 'Boeing 717-200', 'koltuk': 117}],
    'CO': [{'tip': 'Boeing 757-200', 'koltuk': 175}, {'tip': 'Boeing 737-800', 'koltuk': 160}],
    'NW': [{'tip': 'Boeing 747-400', 'koltuk': 403}, {'tip': 'Boeing 757-200', 'koltuk': 182}, 
           {'tip': 'Airbus A320-200', 'koltuk': 150}],
    'XE': [{'tip': 'Bombardier CRJ-700', 'koltuk': 69}, {'tip': 'Bombardier CRJ-200', 'koltuk': 50}, 
           {'tip': 'Embraer ERJ-145', 'koltuk': 50}]
}

def generate_filling_rates(num_rows, tiers):
    rates = []
    remaining_rows = num_rows
    for i, (ratio, min_val, max_val) in enumerate(tiers):
        count = math.floor(num_rows * ratio) if i < len(tiers) - 1 else remaining_rows
        remaining_rows -= count
        for _ in range(count):
            rates.append(round(random.uniform(min_val, max_val), 2) if min_val != max_val else min_val)
    random.shuffle(rates)
    return rates

def generate_vip_status(num_rows, count):
    status_list = ['No'] * num_rows
    if 0 < count < num_rows:
        vip_indices = random.sample(range(num_rows), k=count)
        for i in vip_indices:
            status_list[i] = 'Yes'
    return status_list

def find_carrier_column(df, column_list):
    for col_name in column_list:
        if col_name in df.columns:
            return col_name
    return None

def main():
    base_folder = os.getcwd()
    source_folder = os.path.join(base_folder, kaynak_klasor_adi)
    target_folder_v1 = os.path.join(base_folder, hedef_klasor_v1)
    target_folder_v2 = os.path.join(base_folder, hedef_klasor_v2)

    os.makedirs(target_folder_v1, exist_ok=True)
    os.makedirs(target_folder_v2, exist_ok=True)


    new_column_order = [
        hedef_sutun_ucak_tipi, 
        hedef_sutun_koltuk_sayisi, 
        hedef_sutun_yolcu_sayisi, 
        hedef_sutun_doluluk_orani, 
        hedef_sutun_vip_durumu
    ]

    print("İşlem başlıyor...")
    
    for filename in os.listdir(source_folder):
        if not filename.lower().endswith('.csv'):
            continue

        source_path = os.path.join(source_folder, filename)
        print(f"\n-> '{filename}' dosyası işleniyor...")

        try:
            df_original = pd.read_csv(source_path, low_memory=False)
            actual_carrier_column = find_carrier_column(df_original, olasi_kaynak_sutun_adlari)
            
            if not actual_carrier_column:
                continue
            
            num_rows = len(df_original)

            # --- Versiyon 1 ---
            df_v1 = df_original.copy()
            df_v1[hedef_sutun_ucak_tipi] = df_v1[actual_carrier_column].map(lambda x: havayolu_veritabani_v1.get(x, {'tip': 'Bilinmiyor'})['tip'])
            df_v1[hedef_sutun_koltuk_sayisi] = df_v1[actual_carrier_column].map(lambda x: havayolu_veritabani_v1.get(x, {'koltuk': 0})['koltuk'])
            df_v1[hedef_sutun_doluluk_orani] = generate_filling_rates(num_rows, doluluk_oran_katmanlari)
            df_v1[hedef_sutun_vip_durumu] = generate_vip_status(num_rows, vip_sayisi)
            df_v1[hedef_sutun_yolcu_sayisi] = (df_v1[hedef_sutun_koltuk_sayisi] * df_v1[hedef_sutun_doluluk_orani]).round().astype(int)

            original_cols = df_original.columns.tolist()
            df_v1 = df_v1[original_cols + new_column_order]
            df_v1.to_csv(os.path.join(target_folder_v1, filename), index=False)


            df_v2 = df_original.copy()
            aircraft_info = df_v2[actual_carrier_column].apply(lambda code: random.choice(havayolu_veritabani_v2.get(code, [{'tip': 'Bilinmiyor', 'koltuk': 0}])))
            df_v2[hedef_sutun_ucak_tipi] = [info['tip'] for info in aircraft_info]
            df_v2[hedef_sutun_koltuk_sayisi] = [info['koltuk'] for info in aircraft_info]
            df_v2[hedef_sutun_doluluk_orani] = generate_filling_rates(num_rows, doluluk_oran_katmanlari)
            df_v2[hedef_sutun_vip_durumu] = generate_vip_status(num_rows, vip_sayisi)
            df_v2[hedef_sutun_yolcu_sayisi] = (df_v2[hedef_sutun_koltuk_sayisi] * df_v2[hedef_sutun_doluluk_orani]).round().astype(int)
            
            df_v2 = df_v2[original_cols + new_column_order]
            df_v2.to_csv(os.path.join(target_folder_v2, filename), index=False)

        except Exception as e:
            print(f"!! '{filename}' hatası: {e}")

    print("\n--- TÜM İŞLEMLER TAMAMLANDI! ---")

if __name__ == "__main__":
    main()