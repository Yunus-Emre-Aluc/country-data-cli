🌍 Country Information CLI Application

This project is a simple command-line interface (CLI) application developed using Python. It fetches country data from the REST Countries API based on the country name entered by the user and displays detailed information. It also saves the retrieved data into a local JSON file.

🚀 Features

🌐 Search countries by name
🏛️ Display capital city
👥 Show population data
🗣️ List official languages
💱 Get currency information
🌍 Region (continent) information
🏳️ Flag image URL
💾 Save searched countries into countries.json
🔁 Continuous menu system

🧰 Technologies Used

Python 3
requests library
json module
REST Countries API
https://restcountries.com/

📁 Project Structure

country-info-cli/
│
├── main.py
├── countries.json
└── README.md

⚙️ How It Works

The user selects an option from the menu:

1 → Search for a country
2 → Exit

The user enters a country name.

A request is sent to the API:

https://restcountries.com/v3.1/name/{country}

The received data is processed:

Capital
Population
Language(s)
Currency
Region
Flag
Result:
Displayed in the terminal
Saved into countries.json

▶️ Installation and Usage

1. Install required library
pip install requests
2. Run the application
python main.py

💡 Example Output

Country: Turkey  
Capital: Ankara  
Population: 85664944  
Language: ['Turkish']  
Currency: TRY  
Region: Asia  
Flag: https://flagcdn.com/w320/tr.png 

💾 Data Storage

All searched countries are stored in:

countries.json

Example data format:
[
  {
    "country name": "Turkey",
    "capital": "Ankara",
    "population": 85664944,
    "languages": ["Turkish"],
    "currency": "TRY",
    "region": "Asia",
    "flag": "https://flagcdn.com/w320/tr.png"
  }
]

⚠️ Notes

No API key is required
Internet connection is required
If a country is not found, the user should try again
JSON file is automatically created and updated

👨‍💻 Developer Notes

This project was created to practice the following concepts:

API usage (requests)
JSON data handling
File read/write operations
CLI application logic