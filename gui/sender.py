import requests 

import json 

# Django server URL (replace with your server's IP or domain) 

url = "http://127.0.0.1:8000/accounts/profile" 

  

# Machine ID and sensor data 

machine_id = 1  # Replace with your machine's ID in the Django database 
 
money_data = { 

    "notes_10": 5, 

    "notes_20": 10, 

    "notes_50": 3, 

    "notes_100": 2, 

    "notes_500": 1, 

    "$notes_1000": 0, 

    "coins_1": 15, 

    "coins_2": 7, 

    "coins_5": 8, 

    "coins_10": 4 

} 

# Prepare the payload 

payload = { 

    "machine_id": machine_id, 

    "money_data": money_data 

} 

  

# Send the data to the Django server 

try: 

    response = requests.post(url, json=payload)  # Send JSON data via POST request 

    if response.status_code == 200: 

        print("Data sent successfully:", response.json()) 

    else: 

        print("Failed to send data:", response.status_code, response.text) 

except Exception as e: 

    print("Error:", str(e)) 