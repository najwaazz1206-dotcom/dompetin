import requests

BASE_URL = "http://127.0.0.1:5000"

print("--- 1. Mencoba Register ---")
payload = {"username": "user_baru", "password": "password123"}
response = requests.post(f"{BASE_URL}/register", json=payload)
print(f"Status: {response.status_code}")
print(f"Response: {response.json()}\n")

print("--- 2. Mencoba Login ---")
response = requests.post(f"{BASE_URL}/login", json=payload)
data = response.json()

if 'token' in data:
    token = data['token']
    print(f"Login Sukses! Token: {token[:20]}... (disingkat)\n")
    
    print("--- 3. Mencoba Akses Dashboard ---")
    headers = {'x-access-token': token}
    dash_response = requests.get(f"{BASE_URL}/dashboard", headers=headers)
    print(f"Status: {dash_response.status_code}")
    print(f"Isi Dashboard: {dash_response.json()}")
else:
    print("Login Gagal:", data)