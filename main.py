import requests
import json

FILE_NAME="countries.json"

while True:
    print("1-Continue\n2-Exit")
    choice=int(input("Enter your choice:"))

    if choice==1:
        with open(FILE_NAME,"r",encoding="utf-8") as file:
            new_data=json.load(file)

        country=input("Enter country:")
        api_url=f"https://restcountries.com/v3.1/name/{country}"

        result=requests.get(api_url)
        result=result.json()

        if not result:
            print("Country not found.. Try again...")
            continue

        capital=result[0]["capital"][0]
        population=result[0]["population"]
        language=list(result[0]["languages"].values())
        currency=list(result[0]["currencies"].keys())[0]
        region=result[0]["region"]
        flag=result[0]["flags"]["png"]

        print(f"""
Country:{country}
Capital:{capital}
Population:{population}
Language:{language}
Currency:{currency}
Region:{region}
Flag:{flag}
""")

        data={
            "country name":country,
            "capital":capital,
            "population":population,
            "language":language,
            "currency":currency,
            "region":region,
            "flag":flag
        }

        new_data.append(data)

        with open(FILE_NAME,"w",encoding="utf-8") as file:
            json.dump(new_data,file,ensure_ascii=False,indent=4)

    elif choice==2:
        print("Exiting...")
        break
    else:
        print("Invalid choice... Try again...")
        continue