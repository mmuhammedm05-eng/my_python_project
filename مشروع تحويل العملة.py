import os
import time

para_birimleri={
    'USD':1.00,
    'EUR':0.84,
    'NOK':10.00,
    'TRY':42.8,
                }

def ekran_sil():
    os.system('cls' if os.name =='nt' else 'clear')

def para_birimleri_goster():
    print("________________")
    for element in para_birimleri:
        print(f'{element}: {para_birimleri[element]} ')
    print("________________\n")

#فانكشن تحسب تصريف العمل
def para_birimi_hesaplayan():
    para_birimleri_goster()
    birinci_birim = input("Sende var olan para birimi gir:").upper()
    kullanici_para = float(input("Paranizi miktari girin:"))
    while True:
        # سؤال المستخدم عن هل المبلغ المدخل صحيح؟
        if input(
                f"Siz {kullanici_para}.{birinci_birim}.Para girdiginiz. Girdiginiz para miktari'dan eminmisiniz? (e/h)").lower() == 'e':
            break
        else:
            kullanici_para = int(input("Paranizi miktari girin:"))
    ekran_sil()
    para_birimleri_goster()
    ikinci_birim=input("Donusturmek istediginiz para birimi secin: ").upper()
    time.sleep(2)
    print("Isteğinizi analiz ediyoruz... lütfen bekleyin")
    time.sleep(2)
    print(f"{ikinci_birim} için mevcut en iyi kurları kontrol ediyoruz... lütfen bekleyin")
    time.sleep(2)
    print(f"{birinci_birim} için indirimli fiyat bakılıyor ... lütfen bekleyin")
    time.sleep(2)
    ekran_sil()
    if birinci_birim not in para_birimleri or ikinci_birim not in para_birimleri:
        print('para birimi bulunmadi')
        ekran_sil()
        time.sleep(2)
        para_birimi_hesaplayan()

    birim_degeri = para_birimleri[ikinci_birim] / para_birimleri[birinci_birim]
    print(f"Döviz kuru: 1.{birinci_birim} = {round(birim_degeri,3)} {ikinci_birim} degirindedir.")
    aktarilan_tutar = kullanici_para * birim_degeri
    print(f"{kullanici_para} {birinci_birim} eşittir {round(aktarilan_tutar)} {ikinci_birim}")
    kullanici_onayi = input("Bu işlemi kabul ediyor musunuz? (e/h) :").lower()
    if kullanici_onayi == 'h':
        print(" işlem iptal edildi.")
    else:
        print("Islem tamamlandi.")

    geri_donmek_soru = input("Başka bir dönüştürme işlemi yapmak ister misiniz?(e/h):").lower()
    if geri_donmek_soru == 'e':
        para_birimi_hesaplayan()
    else:
        print("Bizi kullandiginiz icin tesekkurler.")

para_birimi_hesaplayan()





