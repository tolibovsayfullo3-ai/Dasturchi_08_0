import pandas as pd
from datetime import datetime

PRODUCTS = {
    1: {"nomi": "Noutbuk", "narxi": 7500000},
    2: {"nomi": "Telefon", "narxi": 4500000},
    3: {"nomi": "Quloqchin", "narxi": 350000},
    4: {"nomi": "Mishka", "narxi": 120000},
    5: {"nomi": "Klaviatura", "narxi": 250000}
}

def magazin():
    savatcha = []
    
    print("--- ONLINE MAGAZINGA XUSH KELIBSIZ! ---")
    
    while True:
        print("\nBizning mahsulotlar:")
        print("-" * 40)
        print(f"{'ID':<5} | {'Mahsulot nomi':<15} | {'Narxi (so\'m)':<10}")
        print("-" * 40)
        for p_id, info in PRODUCTS.items():
            print(f"{p_id:<5} | {info['nomi']:<15} | {info['narxi']:<10}")
        print("-" * 40)
    
        tanlov = input("\nOlmoqchi bo'lgan mahsulot ID raqamini kiriting (chiqish uchun 'q' bosing): ")
        
        if tanlov.lower() == 'q':
            break
            
        if tanlov.isdigit():
            p_id = int(tanlov)
            if p_id in PRODUCTS:
                miqdor_str = input(f"'{PRODUCTS[p_id]['nomi']}' dan nechta olasiz?: ")
                if miqdor_str.isdigit():
                    miqdor = int(miqdor_str)
                    
                    narx = PRODUCTS[p_id]['narxi']
                    umumiy_narx = narx * miqdor
                    
                    savatcha.append({
                        "Mahsulot": PRODUCTS[p_id]['nomi'],
                        "Dona narxi": narx,
                        "Miqdori": miqdor,
                        "Umumiy narx": umumiy_narx
                    })
                    print(f"✅ Savatchaga qo'shildi: {miqdor} dona {PRODUCTS[p_id]['nomi']}")
                else:
                    print("❌ Noto'g'ri miqdor kiritildi!")
            else:
                print("❌ Bunday ID raqamli mahsulot yo'q!")
        else:
            print("❌ Noto'g'ri buyruq!")

    if savatcha:
        df = pd.DataFrame(savatcha)
        jami_summa = df["Umumiy narx"].sum()
        
        fayl_nomi = f"savatcha_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        df.to_excel(fayl_nomi, index=False)
        
        print("\n" + "="*40)
        print(f"🛒 Xarid uchun rahmat! Ma'lumotlar '{fayl_nomi}' fayliga saqlandi.")
        print(f"💰 Jami to'lov summasi: {jami_summa:,} so'm")
        print("="*40)
    else:
        print("\n🛒 Savatchangiz bo'sh. Xarid amalga oshirilmadi.")

if __name__ == "__main__":
    magazin()