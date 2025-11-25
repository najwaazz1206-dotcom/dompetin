import requests

# Pastikan URL ini sama dengan alamat backend Flask Anda
BASE_URL = "http://127.0.0.1:5000"

def register_app():
    while True:
        print("\n📝 --- PENDAFTARAN PENGGUNA BARU ---")
        print("Ketik 'exit' pada username untuk keluar program.\n")
        
        # 1. Input Data (Huruf terlihat jelas agar tidak salah ketik)
        username = input("Buat Username Baru : ")
        
        # Cek jika user ingin keluar
        if username.lower() == 'exit':
            print("Dadah! 👋")
            break

        password = input("Buat Password Baru : ")

        # Validasi: Tidak boleh kosong
        if not username or not password:
            print("❌ Error: Username dan Password harus diisi!")
            continue

        # 2. Siapkan data
        payload = {
            "username": username,
            "password": password
        }

        try:
            # 3. Kirim ke Backend
            print("⏳ Sedang mendaftarkan ke database...")
            response = requests.post(f"{BASE_URL}/register", json=payload)
            data = response.json()

            # 4. Cek Hasil
            if response.status_code == 200 or response.status_code == 201:
                print(f"✅ SUKSES: Akun '{username}' berhasil dibuat!")
                print("   Silakan beralih ke menu Login untuk masuk.")
            
            elif response.status_code == 409:
                print(f"⛔ GAGAL: Username '{username}' sudah dipakai orang lain.")
                print("   Silakan coba nama yang lain.")
            
            else:
                print(f"⚠️ GAGAL: {data.get('message', 'Terjadi kesalahan sistem')}")

        except requests.exceptions.ConnectionError:
            print("\n❌ FATAL ERROR: Tidak bisa menghubungi server.")
            print("   Pastikan file 'auth_routes.py' sedang berjalan di terminal lain!")
            break

if __name__ == "__main__":
    register_app()