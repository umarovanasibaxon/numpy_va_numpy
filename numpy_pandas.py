# main.py
import pandas as pd
import numpy as np
import os

def run_group_analysis():
    """1-topshiriq: Guruh ro'yxati tahlili"""
    print("\n" + "="*60)
    print("1-TOPSHIRIQ: GURUH RO'YXATI MA'LUMOTLARINI TAHRIRLASH")
    print("="*60)
    
    # Guruh ro'yxati ma'lumotlari
    data = {
        'Ism': ['Ali', 'Sarvar', 'Gulnora', 'Jamshid', 'Nilufar', 'Bobur', 'Dilnoza'],
        'Familiya': ['Karimov', 'Rahmatov', 'Aliyeva', 'Hasanov', 'Toirova', 'Shodiyev', 'Azimova'],
        'Yosh': [20, 21, 19, 22, 20, 21, 19],
        'Baholar': [85, 92, 78, 88, 95, 82, 89],
        'Qatnashish': [True, True, False, True, True, False, True]
    }
    
    df = pd.DataFrame(data)
    print("\nOriginal ma'lumotlar:")
    print(df)
    
    # Statistik tahlil
    print("\nStatistik tahlil:")
    print(df.describe())
    
    # Baholar bo'yicha filtrlash
    print("\nBaho 85 dan yuqori talabalar:")
    yuqori_baho = df[df['Baholar'] > 85]
    print(yuqori_baho[['Ism', 'Baholar']])
    
    # NumPy hisob-kitoblari
    print("\nNumPy hisob-kitoblari:")
    baholar = df['Baholar'].values
    print(f"Baholar o'rtachasi: {np.mean(baholar):.2f}")
    print(f"Baholar standart og'ishi: {np.std(baholar):.2f}")
    
    # Yangi ustun qo'shish
    df['Natija'] = np.where(df['Baholar'] >= 90, 'Ajoyib', 
                           np.where(df['Baholar'] >= 80, 'Yaxshi', 'O\'rta'))
    print("\nNatija ustuni qo'shilgan jadval:")
    print(df)
    
    # Saqlash
    df.to_csv('group_royxati_natija.csv', index=False)
    print("\nMa'lumotlar 'group_royxati_natija.csv' fayliga saqlandi")
    
    return df

def run_cars_analysis():
    """2-topshiriq: Mashina markalari tahlili"""
    print("\n" + "="*60)
    print("2-TOPSHIRIQ: MASHINA MARKALARI MA'LUMOTLARINI TAHRIRLASH")
    print("="*60)
    
    # Mashina markalari ma'lumotlari
    data = {
        'Brend': ['Toyota', 'Honda', 'Hyundai', 'Chevrolet', 'Kia', 'BMW', 'Mercedes', 'Nissan', 'Ford', 'Volkswagen'],
        'Model': ['Camry', 'Accord', 'Santa Fe', 'Malibu', 'Sportage', 'X5', 'E-Class', 'Altima', 'Focus', 'Golf'],
        'Yil': [2022, 2021, 2023, 2020, 2022, 2023, 2021, 2022, 2020, 2021],
        'Narx': [35000, 32000, 40000, 28000, 31000, 75000, 68000, 29000, 25000, 27000],
        'Yoqilgi': ['Benzin', 'Benzin', 'Dizel', 'Benzin', 'Benzin', 'Dizel', 'Benzin', 'Benzin', 'Dizel', 'Benzin'],
        'Ot_kuchi': [203, 192, 277, 160, 187, 335, 255, 188, 150, 147]
    }
    
    df = pd.DataFrame(data)
    print("\nOriginal ma'lumotlar:")
    print(df)
    
    # Statistik tahlil
    print("\nNarxlar bo'yicha statistik tahlil:")
    print(df['Narx'].describe())
    
    # Guruhlash va filtrlash
    print("\nDizel mashinalar:")
    dizel_cars = df[df['Yoqilgi'] == 'Dizel']
    print(dizel_cars[['Brend', 'Model', 'Narx', 'Ot_kuchi']])
    
    # NumPy hisob-kitoblari
    print("\nNumPy hisob-kitoblari:")
    narxlar = df['Narx'].values
    ot_kuchi = df['Ot_kuchi'].values
    
    print(f"O'rtacha narx: ${np.mean(narxlar):.2f}")
    print(f"O'rtacha ot kuchi: {np.mean(ot_kuchi):.1f}")
    print(f"Narx va ot kuchi korrelyatsiyasi: {np.corrcoef(narxlar, ot_kuchi)[0,1]:.3f}")
    
    # Kategoriyalar qo'shish
    df['Narx_turi'] = np.where(df['Narx'] < 30000, 'Iqtisodiy',
                              np.where(df['Narx'] < 50000, "O'rtacha", 'Premium'))
    
    df['Quvvat'] = np.where(df['Ot_kuchi'] < 200, 'Oddiy', 'Kuchli')
    
    print("\nKategoriyalar qo'shilgan jadval:")
    print(df[['Brend', 'Model', 'Narx', 'Narx_turi', 'Ot_kuchi', 'Quvvat']])
    
    # Pivot jadval
    pivot = df.pivot_table(values='Narx', index='Yoqilgi', columns='Narx_turi', aggfunc='mean', fill_value=0)
    print("\nPivot jadval (Yoqilgi vs Narx turi):")
    print(pivot)
    
    # Saqlash
    df.to_csv('mashina_markalari_natija.csv', index=False)
    print("\nMa'lumotlar 'mashina_markalari_natija.csv' fayliga saqlandi")
    
    return df

def main():
    """Asosiy dastur"""
    print("PANDAS VA NUMPY KUTUBXONALARI BILAN MA'LUMOTLARNI TAHRIRLASH")
    print("="*60)
    
    # 1-topshiriqni bajarish
    group_data = run_group_analysis()
    
    # 2-topshiriqni bajarish
    cars_data = run_cars_analysis()
    
    print("\n" + "="*60)
    print("BARCHA TOPSHIRIQLAR MUVAFFAQIYATLI BAJARILDI!")
    print("="*60)

if __name__ == "__main__":
    main()
