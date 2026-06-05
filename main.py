import requests
import json

FILE_NAME="countries.json"

while True:
    print("1-Devam\n2-Cikis")
    secim=int(input("Secimini yap:"))

    if secim==1:
        with open(FILE_NAME,"r",encoding="utf-8") as file:
            new_data=json.load(file)

        ulke=input("Ulke gir:")
        api_url=f"https://restcountries.com/v3.1/name/{ulke}"

        result=requests.get(api_url)
        result=result.json()

        if not result:
            print("Ulke bulunamadi..Tekrar dene...")
            continue

        baskent=result[0]["capital"][0]
        nufus=result[0]["population"]
        dil=list(result[0]["languages"].values())
        para_birimi=list(result[0]["currencies"].keys())[0]
        bolge=result[0]["region"]
        bayrak=result[0]["flags"]["png"]

        print(f"""
Ulke:{ulke}
Baskent:{baskent}
Nufus:{nufus}
Dil:{dil}
Para birimi:{para_birimi}
Bolge:{bolge}
Bayrak:{bayrak}
""")

        data={
            "ulke adi":ulke,
            "baskent":baskent,
            "nufus":nufus,
            "dil":dil,
            "para birimi":para_birimi,
            "bolge":bolge,
            "bayrak":bayrak
        }

        new_data.append(data)

        with open(FILE_NAME,"w",encoding="utf-8") as file:
            json.dump(new_data,file,ensure_ascii=False,indent=4)

    elif secim==2:
        print("Cikis yapiliyor...")
        break
    else:
        print("Yanlis tercih...Tekrar dene...")
        continue