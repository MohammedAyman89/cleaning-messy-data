import requests
url = "https://api.open-meteo.com/v1/forecast"
try:
    response = requests.get(url, 
        params={"latitude": 30.0444, "longitude": 31.2357, "hourly": "temperature_2m", "timezone": "Africa/Cairo"}, 
        timeout=10)

    if response.status_code == 200:
        print(f"Status code: {response.status_code}")
        data = response.json()
        
        print("Top-level keys in the JSON response:")
        for top_level_key in data.keys():
            print(top_level_key)
        
        print("FIRST 3 hourly temperature values and their timestamps:")
        for i in range(3):
            print(f"{data['hourly']['time'][i]}: {data['hourly']['temperature_2m'][i]}°C")
        
    else:
        print(f"Error: {response.status_code}")
        
except requests.exceptions.Timeout:
    print("Request timed out")
    
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")