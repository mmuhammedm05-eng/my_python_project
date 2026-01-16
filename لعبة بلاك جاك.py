import random
import time
import os

def tørk_av_skjermen():
    os.system('cls' if os.name == 'nt' else  'clear')
def ascii():

    print('''
    

                                ▀▀█▀▀ ░█──░█ ░█▀▀▀ ░█▄─░█ ▀▀█▀▀ ░█──░█ 　 ░█▀▀▀█ ░█▄─░█ ░█▀▀▀ 
                                ─░█── ░█░█░█ ░█▀▀▀ ░█░█░█ ─░█── ░█▄▄▄█ 　 ░█──░█ ░█░█░█ ░█▀▀▀ 
                                ─░█── ░█▄▀▄█ ░█▄▄▄ ░█──▀█ ─░█── ──░█── 　 ░█▄▄▄█ ░█──▀█ ░█▄▄▄
                                                 ''')

def the_game():
    while True:
        ascii()
        print("""
Velg et spill for å begynne.......

1.Froggy
2.Twenty one
3.Snake
____________
    """)
        tallene=[]
        while True:
            velg=input(':')
            if velg.lower() != 'twenty one':
                print("Kommer snart!")
                time.sleep(2)
                print("Velg et annet spill")
                time.sleep(2)
                tørk_av_skjermen()
            else:
                break
        tørk_av_skjermen()
        print("Star tspill........")
        time.sleep(2)
        taller_fors=[1,2,3,4,5,6,7,8,9,10]
        første_tilfeldige_tall_fors =random.choice(taller_fors)
        tallene.append(første_tilfeldige_tall_fors)
        andre_tilfeldige_tall_fors = random.choice(taller_fors)
        tallene.append(andre_tilfeldige_tall_fors)
        totall_tall_fors=første_tilfeldige_tall_fors + andre_tilfeldige_tall_fors
        print(f"Kortene dine er[{første_tilfeldige_tall_fors},{andre_tilfeldige_tall_fors}],nåværende poengsum er:{totall_tall_fors}")
        tallene_ford = []
        første_tilfeldige_tall_ford=random.choice(taller_fors)
        tallene_ford.append(første_tilfeldige_tall_ford)
        andre_tilfeldige_tall_ford=random.choice(taller_fors)
        tallene_ford.append(andre_tilfeldige_tall_ford)
        totall_tall_fd=første_tilfeldige_tall_ford + andre_tilfeldige_tall_ford
        print(f"Datamaskiner første kort er {første_tilfeldige_tall_ford}")
        time.sleep(1)


        while totall_tall_fors<21 and totall_tall_fd<21:
            ny_kort=input("få et nytt kort? J/N :").lower()
            if ny_kort=='j':
                ny_tilfeldige_tall_fors=random.choice(taller_fors)
                tallene.append(ny_tilfeldige_tall_fors)
                totall_tall_fors+= ny_tilfeldige_tall_fors
                print(f"Kortere dine er [{tallene}],nåværende poengsum er:{totall_tall_fors}")
                time.sleep(2)
                print(f"Datamaskiner første kort er {første_tilfeldige_tall_ford}")

            elif ny_kort=='n':
                    while totall_tall_fd<17:
                        ny_tilfeldige_tall_ford = random.choice(taller_fors)
                        tallene_ford.append(ny_tilfeldige_tall_ford)
                        totall_tall_fd+=ny_tilfeldige_tall_ford
                        if totall_tall_fd>17:
                            break
            else:
                print("Vennligst skriv inn riktig bokstav.")

        if totall_tall_fors>21:
            print(f"Dine siste hånd:{tallene} med poengsum:{totall_tall_fors}")
            print(f"Datamaskiner siste hånd:{tallene_ford} med poengsum:{totall_tall_fd}")
            print(f"Du gikk over 21, du tapte 😔")

        elif totall_tall_fd > 21:
            print(f"Dine siste hånd:{tallene} med poengsum:{totall_tall_fors}")
            print(f"Datamaskiner siste hånd:{tallene_ford} med poengsum:{totall_tall_fd}")
            print(f"Datamaskinen gikk over 21, du vinner 🎯")


        elif totall_tall_fors>totall_tall_fd and totall_tall_fors<=21:
            print(f"Dine siste hånd:{tallene} med poengsum:{totall_tall_fors}")
            time.sleep(2)
            print(f"Datamaskiner siste hånd:{tallene_ford} med poengsum:{totall_tall_fd}")
            print(f"Du har flere poeng enn datamaskinen, du vinner 🎯")
            time.sleep(2)

        elif totall_tall_fors<totall_tall_fd and totall_tall_fd<=21:
            print(f"Dine siste hånd:{tallene} med poengsum:{totall_tall_fors}")
            print(f"Datamaskiner siste hånd:{tallene_ford} med poengsum:{totall_tall_fd}")
            print(f"Datamaskinen har flere poeng enn deg, du tapte 😔")
        else:
            print(f"Dine siste hånd:{tallene} med poengsum:{totall_tall_fors}")
            print(f"Datamaskiner siste hånd:{tallene_ford} med poengsum:{totall_tall_fd}")
            print("Tegne 👋😊")

        avsluttende_spørsmål=input("Vil du spille igjen? J/N").lower()
        if avsluttende_spørsmål=='n':
            print("Takk for spille. Ha det👋")
            break

the_game()
