import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os
from matplotlib.ticker import FuncFormatter
import math

KLASOR_YOLU = os.path.expanduser("~/Desktop/Pallas/ExcelÇalışmaları/analiz/tum_veriler") 
YASAKLI_YILLAR = [2020,2028, 2029, 2027] 

def ucus_formati(x, pos):
    if x >= 1e6:
        return f'{x*1e-6:.1f}M'
    return f'{int(x*1e-3)}K'

def veri_motoru():
    dosyalar = glob.glob(os.path.join(KLASOR_YOLU, "*.csv"))
    if not dosyalar:
        print(f"❌ HATA: {KLASOR_YOLU} dizininde CSV bulunamadı!")
        return None

    print(f">> {len(dosyalar)} dosya işleniyor...")
    toplam_ozet = []

    for f in dosyalar:
        try:
            with open(f, 'r', encoding='utf-8-sig') as t: line = t.readline()
            sep = ';' if ';' in line and ',' not in line else ','
            
            df_preview = pd.read_csv(f, sep=sep, nrows=1, header=None)
            is_header = not str(df_preview.iloc[0, 0]).replace('.', '').isdigit()
            
            df = pd.read_csv(f, sep=sep, low_memory=False, encoding='utf-8-sig', 
                             header=0 if is_header else None)
            
            if is_header:
                df.columns = [str(c).upper().strip() for c in df.columns]
                if 'FL_DATE' in df.columns:
                    d = pd.to_datetime(df['FL_DATE'], errors='coerce')
                    res = pd.DataFrame({'Y': d.dt.year, 'M': d.dt.month})
                elif 'YEAR' in df.columns:
                    res = pd.DataFrame({'Y': df['YEAR'], 'M': df['MONTH']})
                else: continue
            else:
                val = pd.to_numeric(df.iloc[0, 0], errors='coerce')
                if val > 200000:
                    y = df.iloc[:, 0].astype(str).str[:4].astype(int)
                    m = df.iloc[:, 0].astype(str).str[4:6].astype(int)
                else:
                    y = pd.to_numeric(df.iloc[:, 0], errors='coerce')
                    m_idx = 2 if pd.to_numeric(df.iloc[0, 1], errors='coerce') > 12 else 1
                    m = pd.to_numeric(df.iloc[:, m_idx], errors='coerce')
                res = pd.DataFrame({'Y': y, 'M': m})

            res = res.dropna().astype(int)
            res = res[~res['Y'].isin(YASAKLI_YILLAR)]
            ozet = res.groupby(['Y', 'M']).size().reset_index(name='Adet')
            toplam_ozet.append(ozet)
            print(f"✅ {os.path.basename(f)} eklendi.")

        except Exception as e:
            print(f"⚠️ {os.path.basename(f)} pas geçildi: {str(e)[:50]}")

    if not toplam_ozet: return None
    return pd.concat(toplam_ozet).groupby(['Y', 'M'])['Adet'].sum().reset_index()

def posteri_ciz_profesyonel(df):
    if df is None: return
    print(">> Dashboard oluşturuluyor, lütfen bekleyin...")

    yillar = sorted(df['Y'].unique())
    yil_sayisi = len(yillar)
    

    ay_renkleri = sns.color_palette("husl", 12) 
    

    sutun_sayisi = 4
    satir_sayisi = math.ceil(yil_sayisi / sutun_sayisi) + 2
    
    fig = plt.figure(figsize=(25, 6 * satir_sayisi), facecolor='#F8F9FA')
    gs = plt.GridSpec(satir_sayisi, sutun_sayisi, hspace=0.45, wspace=0.3)


    ax_main = fig.add_subplot(gs[0:2, :])
    

    df_plot = df.copy()
    df_plot['Y_Str'] = df_plot['Y'].astype(str)
    
    sns.barplot(
        data=df_plot, 
        x='M', 
        y='Adet', 
        hue='Y_Str', 
        palette="viridis", 
        ax=ax_main, 
        edgecolor='white',
        hue_order=[str(y) for y in yillar] 
    )
    
    ax_main.yaxis.set_major_formatter(FuncFormatter(ucus_formati))
    ax_main.set_title("AYLIK UÇUŞ HACMİ: TÜM YILLARIN KARŞILAŞTIRMASI", fontsize=30, fontweight='bold', pad=20)
    ax_main.set_xlabel("Aylar", fontsize=15)
    ax_main.set_ylabel("Uçuş Sayısı", fontsize=15)
    

    ax_main.legend(title="YILLAR", bbox_to_anchor=(1.01, 1), loc='upper left', ncol=2 if yil_sayisi > 8 else 1)


    aylar_isim = {1:'Oca', 2:'Şub', 3:'Mar', 4:'Nis', 5:'May', 6:'Haz', 
                  7:'Tem', 8:'Ağu', 9:'Eyl', 10:'Eki', 11:'Kas', 12:'Ara'}

    for i, yil in enumerate(yillar):
        row, col = (i // sutun_sayisi) + 2, i % sutun_sayisi
        ax = fig.add_subplot(gs[row, col])
        
        yil_data = df[df['Y'] == yil].sort_values('M')
        if yil_data.empty: continue
        
        toplam_ucus = yil_data['Adet'].sum()
        
        ax.pie(yil_data['Adet'], 
               labels=[aylar_isim[m] for m in yil_data['M']],
               colors=[ay_renkleri[m-1] for m in yil_data['M']],
               autopct='%1.1f%%', startangle=140, pctdistance=0.80,
               textprops={'fontsize': 8, 'fontweight': 'bold'},
               wedgeprops=dict(width=0.4, edgecolor='white', linewidth=1))
        
        ax.text(0, 0, f"{yil}\n{ucus_formati(toplam_ucus, None)}", ha='center', va='center', 
                fontsize=14, fontweight='bold', color='#2C3E50')
        ax.set_title(f"{yil} YILI DAĞILIMI", fontsize=16, fontweight='bold')


    plt.figtext(0.5, 0.01, f"Analiz Edilen Toplam Uçuş: {df['Adet'].sum():,} | Veri Kaynağı: tum_veriler", 
                ha="center", fontsize=12, bbox={"facecolor":"#E9ECEF", "alpha":0.5, "pad":5})

    cikti = os.path.join(KLASOR_YOLU, "DASHBOARD_YILLIK_DETAY.png")
    plt.savefig(cikti, dpi=300, bbox_inches='tight')
    plt.show()
    print(f"\n🚀 BAŞARILI! Poster kaydedildi: {cikti}")

if __name__ == "__main__":
    data = veri_motoru()
    posteri_ciz_profesyonel(data)