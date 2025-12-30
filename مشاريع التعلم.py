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
        if input(f"Siz {kullanici_para}.{birinci_birim}.Para girdiginiz. Girdiginiz para miktari dan eminmisiniz? (e/h)")=='e':
            break
        else:
            kullanici_para = int(input("Paranizi miktari girin:"))
    return kullanici_para
print('merhaba')


#فانكشن تحسب تصريف العمل
def para_birimi_hesaplayan():
    birinci_birim = input("Sende var olna para birimi gir:").upper()
    kullanici_para = miktarı_doğrulayın(birinci_birim)
    ekran_sil()
    ikinci_birim=input("Donusturmek istediginiz para birimi secin: ").upper()

    if birinci_birim and ikinci_birim in para_birimleri:
      para_birim_degeri(ikinci_birim,birinci_birim,kullanici_para)
    else:
        print('para birimi bulunmadi')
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
    break
#بقي فقط كتابة فانكشن الوقت ومسح الشاشة في الاماكن الصحيحة

