dogru_sifre="2834"

hak = 3

while hak > 0:
    sifre_gir=input("Lütfen 4 haneli şifreyi giriniz ")

    if sifre_gir == dogru_sifre:
        print("DOĞRU ŞİFRE,HOŞ GELDİNİZ")
        break
    else:
        hak = hak - 1
        
        if hak == 0 :
            print("HAKKINIZ DOLDU,SİSTEM OTOMATİK ÇIKIŞ YAPIYOR...")
            break
        else:
            if len(sifre_gir) != 4:
                print("---4 HANELİ GİRİNİZ---")
            else:
                print("YANLIŞ ŞİFRE")

                print(f"KALAN HAKKINIZ : ",{hak})
                print("-" * 30)