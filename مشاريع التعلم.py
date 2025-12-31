import os
import time

def ekran_sil():
    os.system('cls' if os.name =='nt' else 'clear')

def para_birimleri_goster():
    print('''______________________

USD:1.00
EUR:0.84
NOK:10.00
TRY:42.8
_____________________
    ''')


def miktarı_doğrulayın(birinci_birim):
    kullanici_para = int(input("Paranizi miktari girin:"))
    while True:
        # سؤال المستخدم عن هل المبلغ المدخل صحيح؟
        if input(f"Siz {kullanici_para}.{birinci_birim}.Para girdiginiz. Girdiginiz para miktari'dan eminmisiniz? (e/h)")=='e':
            break
        else:
            kullanici_para = int(input("Paranizi miktari girin:"))
    return kullanici_para

#فانكشن تحسب تصريف العمل
def para_birimi_hesaplayan():
    while True:
        birinci_birim = input("Sende var olan para birimi gir:").upper()
        kullanici_para = miktarı_doğrulayın(birinci_birim)
        ekran_sil()
        ikinci_birim=input("Donusturmek istediginiz para birimi secin: ").upper()
        time.sleep(2)
        print("Isteğinizi analiz ediyoruz... lütfen bekleyin")
        time.sleep(2)
        print(f"{ikinci_birim} için mevcut en iyi kurları kontrol ediyoruz... lütfen bekleyin")
        time.sleep(2)
        print(f"{birinci_birim} için indirimli fiyat bakılıyor ... lütfen bekleyin")
        time.sleep(2)
        ekran_sil()
        if birinci_birim in para_birimleri and ikinci_birim in para_birimleri:
            print(f"{birinci_birim}'den {ikinci_birim}'ye dönüştürme işlemi hazırlanıyor... lütfen bekleyin")
            time.sleep(2)
            para_birim_degeri(ikinci_birim,birinci_birim,kullanici_para)
            break
        else:
            print('para birimi bulunmadi')
            ekran_sil()

    #عمل فانكشن لعملية التحويل

def para_birim_degeri(ikinci_birim,birinci_birim,kullanici_para):
    birim_degeri = para_birimleri[ikinci_birim] / para_birimleri[birinci_birim]
    print(f"Döviz kuru: 1.{birinci_birim} = {birim_degeri} {ikinci_birim} degirindedir.")
    aktarilan_tutar=kullanici_para*birim_degeri
    print(f"{kullanici_para} {birinci_birim} eşittir {aktarilan_tutar}")

para_birimleri={
    'USD':1.00,
    'EUR':0.84,
    'NOK':10.00,
    'TRY':42.8,
                }

while True:
    para_birimleri_goster()
    para_birimi_hesaplayan()
    kullanici_onayi = input("Bu işlemi kabul ediyor musunuz? (e/h) :").lower()
    if kullanici_onayi=='h':
        print(" işlem iptal edildi.")
    geri_donmek_soru=input("Başka bir dönüştürme işlemi yapmak ister misiniz?(e/h):").lower()
    if geri_donmek_soru=='h':
        break



