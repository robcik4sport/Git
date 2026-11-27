#import
import random
import string
from itertools import cycle
# funkcja do szyfrowania 
def szyfrowanie(nazwa_zmiennej, master_key, tryb):
    znak_na_numer_master_key = [ord(ch)for ch in master_key]
    if tryb == "szyfruj":
        petla = cycle(znak_na_numer_master_key)
        znak_na_numer_nazwa_zmiennej = [ord(ch)for ch in nazwa_zmiennej]
        zakodowana_wartosc = [ch+next(petla)for ch in znak_na_numer_nazwa_zmiennej]
        return zakodowana_wartosc
        
    elif tryb =="rozszyfruj":
        print("Nazwa zmiennej: ",nazwa_zmiennej)
        petla = cycle(znak_na_numer_master_key)
        numer_na_znak = [int(x)-next(petla) for x in nazwa_zmiennej.split(",")]
        rozkodowana_wartosc = [chr(x)for x in numer_na_znak]
        rozkodowana_wartosc = "".join(rozkodowana_wartosc)
        return rozkodowana_wartosc
    else:    
        pass

# rozkodowanie funkcji
def preview_stored_password(master_key):
    with open("plik_z_haslami.vt","r" ) as f:
        odczytany_rekord =f.readlines()
    for i in range(len(odczytany_rekord)):
        odczytany_rekord[i] =[szyfrowanie(odczytany_rekord[i].split()[0],master_key,"rozszyfruj"),# Podana PLATFORMA 
                              szyfrowanie(odczytany_rekord[i].split()[1],master_key,"rozszyfruj"),# Podane LOGIN
                              szyfrowanie(odczytany_rekord[i].split()[2],master_key,"rozszyfruj")]# Podane HASLO
    prompt = ["ID  |","PLATFORMA    |","LOGIN    |","HASLO  |"]
    print(prompt[0],prompt[1],prompt[2],prompt[3])
    iterator =1
    for i in odczytany_rekord: 
        id =str(iterator)+"    "
        platforma = i[0]+(" " *(len(prompt[1])-len(i[0])+1))
        login = i[1]+(" " *(len(prompt[2])-len(i[1])+1))
        haslo = i[2]
        line = id+platforma+login+haslo
        print(line)
        iterator += 1
         
# Funkcja do zapisu hasła
def store_password(master_key,haslo=None):
    prompt = ["PLATFORMA: ", "LOGIN: ","HASLO: "]
    if haslo == None:
        nazwa_platformy = "".join(input(prompt[0]).split())
        nazwa_loginu = "".join(input(prompt[1]).split())
        haslo= "".join(input(prompt[2]).split())
    else:
        print(f"\nDostarcz nazwe platformy i loginu dla nastepujacego hasła {haslo}")
        nazwa_platformy = "".join(input(prompt[0]).split())
        nazwa_loginu = "".join(input(prompt[1]).split())

    zaszyfrowanie = [",".join([str(x)for x in szyfrowanie(nazwa_platformy,master_key,"szyfruj")]),
                     ",".join([str(x)for x in szyfrowanie(nazwa_loginu,master_key,"szyfruj")]),
                     ",".join([str(x)for x in szyfrowanie(haslo,master_key,"szyfruj")])] 
    ciag_zaszyfrowany = " ".join(zaszyfrowanie)
    with open("plik_z_haslami.vt","a") as f:
        f.write(ciag_zaszyfrowany+"\n")
    print("=======Zapis pomyslny:============")


# Funkcja do sprawdzania czy liczba podana jest z zakresu min max
def wprowadz_zakres(liczba_uzytkownika,opis,zakres_min,zakres_max):
    while True:
        if liczba_uzytkownika.isdigit(): 
            liczba_ok = int(liczba_uzytkownika)
            if zakres_min <= liczba_ok <= zakres_max:
                return liczba_uzytkownika
            else:
                print("Wartosc poza zakresem. Wprowadz jeszcze raz")
                liczba_uzytkownika = input(opis)
        else:
            print("Wprowadzona wartosc nie jest cyfra. Wprowadz jeszcze raz: ")
            liczba_uzytkownika = input("Wprowadz cyfre nie litere: ")


# Funkcja do Generowania nowego hasla
def generate_new_password(master_key):
    print("\nOkresl jaki jest zakres Twojego hasla\n"
           "\nIle cyfr, liter, znakow specjalnych\n")
    prompt = ["Liczba cyfr 0-10: ","Liczba liter 0-10: ","Znaki specjalne: "]
    while True:
        wprowadz_ilosc_cyfr = wprowadz_zakres(input(prompt[0]),prompt[0],0,10)
        wprowadz_ilosc_liter = wprowadz_zakres(input(prompt[1]),prompt[1],0,10)
        wprowadz_znaki_specjalne = wprowadz_zakres(input(prompt[2]),prompt[2],0,10)
        generuj_losowe_liczby ="".join([str(random.randint(0,9)) for _ in range(int(wprowadz_ilosc_cyfr))])
        generuj_losowe_litery = "".join([random.choice(string.ascii_letters) for _ in range(int(wprowadz_ilosc_liter))])
        generuj_znaki_specjalne = "".join([random.choice(string.punctuation) for _ in range(int(wprowadz_znaki_specjalne))])
        print(generuj_losowe_liczby)
        print(generuj_losowe_litery)
        print(generuj_znaki_specjalne)
      
        haslo = list(generuj_losowe_liczby+generuj_losowe_litery+generuj_znaki_specjalne)                                                                                                                                                                                                                                               
        random.shuffle(haslo)
        print(haslo)
        haslo = "".join(haslo)
        if haslo == "":
            haslo = "None"
        print("HASLO :",haslo)
        print("============Co dalej????????==============\n"
              "\n1.Ponowne haslo\n"
              "\n2.Zapis hasla w Vault\n"
              "\n3.Powrot do menu") 
        wprowadz_liczbe = input("Wprowadz od 1-3: ")
        if wprowadz_liczbe == "1":
            continue
        elif wprowadz_liczbe == "2":
            store_password(master_key,haslo)
            break
        else :
            break
        
# petla glowa
def main_menu(master_key):
    while True:
        print("\n-----Main Menu------\n"
                      "What you want to do \n"
                      "1.Generate new password.\n" \
                      "2.Store password.\n" \
                      "3.Preview stored password.\n" \
                      "4.Exit")
        wybor_programu = input("Wprowadz numer od 1 do 4: ")
        if wybor_programu == "1" :
            generate_new_password(master_key)
            continue
        elif wybor_programu == "2":
            store_password(master_key)
            continue
        elif wybor_programu == "3":
            preview_stored_password(master_key)
            continue
        elif wybor_programu =="4":
            print("exit")
            exit()
        else:
            print(" Niewlasciwa liczba. ")
        
# powitanie i master_key
print("======================================\n"
      "@@@@@@@@@@@@    VAULT  @@@@@@@@@@@@@ "
      "\n======================================\n")
print("\nWprowadz haslo Master_key : ")
master_key= input("Master Key: ")
if master_key !="":
    main_menu(master_key)
else:
    print("Nie wprowdziles klucza")
