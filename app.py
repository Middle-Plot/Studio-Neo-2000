from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import mysql.connector
import datetime

# Buat aplikasi Flask
app = Flask(__name__, 
            template_folder='Templates',
            static_folder='static')

# Secret key untuk session
app.secret_key = 'neo2000_secret_key_123'

# ===========================
# KONFIGURASI DATABASE
# ===========================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'neo_music'
}

# ===========================
# FUNGSI: Koneksi Database
# ===========================
def get_db_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except mysql.connector.Error as e:
        print(f"❌ Error koneksi: {e}")
        return None



# ===========================
# FUNGSI: Update Booked jadi Selesai (FIXED)
# ===========================
def auto_update_status():
    """Update otomatis status booking yang sudah lewat waktunya."""
    import datetime

    conn = get_db_connection()
    if not conn:
        return
    
    cursor = conn.cursor()

    # 1) Booking studio: TIDAK ADA KOLOM 'status', skip saja
    # Tabel booking_studio pakai 'status_bayar' bukan 'status'
    
    # 2) Paket alat: pakai tanggal_sewa + jam_selesai
    try:
        cursor.execute("""
            UPDATE transaksi_set_alat
            SET status = 'Selesai'
            WHERE status = 'Booked'
              AND TIMESTAMP(tanggal_sewa, jam_selesai) < NOW()
        """)
    except Exception as e:
        print("Update status paket gagal:", e)

    # 3) Alat satuan: hitung jam selesai dari jam_mulai + durasi (dalam jam)
    try:
        cursor.execute("""
            UPDATE transaksi_alat_satuan
            SET status = 'Selesai'
            WHERE status = 'Booked'
              AND TIMESTAMP(
                    tanggal_sewa,
                    ADDTIME(jam_mulai, SEC_TO_TIME(durasi * 3600))
                  ) < NOW()
        """)
    except Exception as e:
        print("Update status satuan gagal:", e)

    conn.commit()
    cursor.close()
    conn.close()

# ===========================
# FUNGSI: Ambil Data Paket Alat
# ===========================
def get_paket_alat():
    """Ambil data dari tabel set_alat"""
    conn = get_db_connection()
    if not conn:
        return []
    
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT 
                id_set_alat,
                nama_set,
                harga_12_jam,
                harga_24_jam
            FROM set_alat
            ORDER BY id_set_alat
        """)
        paket_list = cursor.fetchall()
        return paket_list
    except mysql.connector.Error as e:
        print(f"❌ Error: {e}")
        return []
    finally:
        cursor.close()
        conn.close()


# ===========================
# FUNGSI: Ambil Data Alat Satuan
# ===========================
def get_alat_satuan():
    """Ambil data dari tabel alat_satuan, grouped by kategori"""
    conn = get_db_connection()
    if not conn:
        return {}
    
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT 
                id_alat,
                nama_alat,
                kategori,
                jenis_alat,
                harga_sewa_12jam,
                harga_sewa_24jam
            FROM alat_satuan
            ORDER BY kategori, nama_alat
        """)
        alat_list = cursor.fetchall()
        
        # Kelompokkan per kategori
        alat_grouped = {}
        for alat in alat_list:
            kategori = alat['kategori']
            if kategori not in alat_grouped:
                alat_grouped[kategori] = []
            alat_grouped[kategori].append(alat)
        
        return alat_grouped
    except mysql.connector.Error as e:
        print(f"❌ Error: {e}")
        return {}
    finally:
        cursor.close()
        conn.close()


# ===========================
# FUNGSI: Total Harga Studio
# ===========================
def hitung_total_harga(jam_mulai, jam_selesai):
    """Hitung total harga berdasarkan durasi"""
    hm = datetime.datetime.combine(datetime.date.today(), jam_mulai)
    hs = datetime.datetime.combine(datetime.date.today(), jam_selesai)
    
    durasi = (hs - hm).seconds // 3600  # convert ke jam
    
    return durasi * 35000


# ===========================
# FUNGSI: Simple Exponential Smoothing
# ===========================
def ses_forecast(values, alpha: float):
    """
    Simple Exponential Smoothing.
    values: list angka (mis. jumlah transaksi per bulan)
    alpha: 0 < alpha < 1
    return: list forecast in-sample (panjang sama dengan values)
    """
    if not values:
        return []

    forecasts = [values[0]]  # forecast awal = data pertama
    for i in range(1, len(values)):
        f_t = alpha * values[i - 1] + (1 - alpha) * forecasts[i - 1]
        forecasts.append(f_t)
    return forecasts


def mse(actual, forecast):
    """
    Hitung Mean Squared Error untuk dua deret angka yang panjangnya sama.
    """
    if not actual or not forecast or len(actual) != len(forecast):
        return None
    n = len(actual)
    return sum((a - f) ** 2 for a, f in zip(actual, forecast)) / n


# ===========================
# FUNGSI: Cek bentrok studio
# ===========================
def cek_bentrok_studio(tanggal, jam_mulai, jam_selesai):
    """Cek apakah waktu booking studio bentrok"""
    conn = get_db_connection()
    if not conn:
        return False
        
    cursor = conn.cursor()

    query = """
    SELECT COUNT(*) 
    FROM booking_studio 
    WHERE tanggal = %s 
    AND (
        (jam_mulai < %s AND jam_selesai > %s)
    )
    """

    cursor.execute(query, (tanggal, jam_selesai, jam_mulai))
    (jumlah,) = cursor.fetchone()

    cursor.close()
    conn.close()

    return jumlah > 0


# ===========================
# ROUTES - HOME
# ===========================
@app.route('/')
def index():
    return render_template('index.html')


# ===========================
# ROUTES - BOOKING STUDIO (CUSTOMER)
# ===========================
@app.route('/booking-studio', methods=['GET', 'POST'])
def booking_studio():
    if request.method == 'POST':
        try:
            # Ambil data dari form
            nama_penyewa = request.form.get('nama_penyewa')
            no_wa = request.form.get('no_wa')
            tanggal = request.form.get('tanggal')
            jam_mulai = request.form.get('jam_mulai')
            jam_selesai = request.form.get('jam_selesai')
            total_harga = request.form.get('total_harga')
            
            # Simpan ke database
            conn = get_db_connection()
            if not conn:
                return jsonify({"success": False, "message": "Database connection failed"})
                
            cursor = conn.cursor()
            query = """
                INSERT INTO booking_studio 
                (nama_penyewa, no_wa, tanggal, jam_mulai, jam_selesai, total_harga) 
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (nama_penyewa, no_wa, tanggal, jam_mulai, jam_selesai, total_harga))
            conn.commit()
            cursor.close()
            conn.close()
            
            return jsonify({"success": True})
        except Exception as e:
            print(f"Error: {e}")
            return jsonify({"success": False, "message": str(e)})
    
    # GET request - tampilkan halaman
    return render_template('booking-studio.html')


# ===========================
# ROUTES - BOOKING ALAT (CUSTOMER)
# ===========================
@app.route('/booking-alat')
def booking_alat():
    """Tampilkan halaman booking alat dengan data paket dan alat satuan"""
    paket_list = get_paket_alat()
    alat_grouped = get_alat_satuan()
    
    return render_template('booking-alat.html', 
                         paket_list=paket_list,
                         alat_grouped=alat_grouped)


# ===========================
# ROUTES - SIMPAN BOOKING PAKET (COMPLETE)
# ===========================
@app.route ('/booking-alat-paket', methods=['POST'])
def booking_alat_paket():
    """Simpan booking paket alat ke database"""
    try:
        # Ambil data dari form
        id_set_alat = request.form.get('id_set_alat')
        tanggal_sewa = request.form.get('tanggal_sewa')
        jam_mulai = request.form.get('jam_mulai')
        jam_selesai = request.form.get('jam_selesai')
        durasi = request.form.get('durasi_select')
        nama_penyewa = request.form.get('nama_penyewa')
        nomor_wa = request.form.get('nomor_wa')
        
        # Debug print
        print("=== DEBUG BOOKING PAKET ===")
        print(f"id_set_alat: {id_set_alat}")
        print(f"tanggal_sewa: {tanggal_sewa}")
        print(f"jam_mulai: {jam_mulai}")
        print(f"jam_selesai: {jam_selesai}")
        print(f"durasi: {durasi}")
        print(f"nama_penyewa: {nama_penyewa}")
        print(f"nomor_wa: {nomor_wa}")
        print("===========================")
        
        # Validasi data
        if not all([id_set_alat, tanggal_sewa, jam_mulai, jam_selesai, durasi, nama_penyewa, nomor_wa]):
            missing = []
            if not id_set_alat: missing.append('id_set_alat')
            if not tanggal_sewa: missing.append('tanggal_sewa')
            if not jam_mulai: missing.append('jam_mulai')
            if not jam_selesai: missing.append('jam_selesai')
            if not durasi: missing.append('durasi')
            if not nama_penyewa: missing.append('nama_penyewa')
            if not nomor_wa: missing.append('nomor_wa')
            
            error_msg = f"Data tidak lengkap. Field yang kosong: {', '.join(missing)}"
            print(f"ERROR: {error_msg}")
            return jsonify({"success": False, "message": error_msg})
        
        conn = get_db_connection()
        if not conn:
            return jsonify({"success": False, "message": "Database connection failed"})
            
        cursor = conn.cursor()
        
        query = """
        INSERT INTO transaksi_set_alat 
        (id_set_alat, tanggal_sewa, jam_mulai, jam_selesai, durasi, status, nama_penyewa, nomor_wa) 
        VALUES (%s, %s, %s, %s, %s, 'Booked', %s, %s)
        """
        
        cursor.execute(query, (
            id_set_alat, 
            tanggal_sewa, 
            jam_mulai, 
            jam_selesai, 
            durasi, 
            nama_penyewa, 
            nomor_wa
        ))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("✓ Booking paket berhasil disimpan!")
        return jsonify({"success": True})
        
    except Exception as e:
        error_msg = str(e)
        print(f"❌ Error booking paket: {error_msg}")
        
        # Print traceback untuk detail error
        import traceback
        traceback.print_exc()
        
        return jsonify({"success": False, "message": error_msg})





# ===========================
# API - CEK KETERSEDIAAN PAKET
# ===========================
@app.route('/api/check-availability-paket')
def check_availability_paket():
    """API untuk cek jam yang tersedia untuk booking paket alat"""
    auto_update_status()  # Update status dulu
    
    tanggal = request.args.get('tanggal')
    durasi = int(request.args.get('durasi'))
    paket_id = request.args.get('paket_id')
    
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"available_times": []})
            
        cursor = conn.cursor(dictionary=True)
        
        # Ambil booking yang sudah ada di tanggal tersebut untuk paket ini
        query = """
        SELECT jam_mulai, jam_selesai 
        FROM transaksi_set_alat 
        WHERE tanggal_sewa = %s 
          AND id_set_alat = %s 
          AND status IN ('Booked', 'booked')
        """
        cursor.execute(query, (tanggal, paket_id))
        booked = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        # Generate semua jam yang mungkin (00:00, 01:00, ... 23:00)
        all_times = [f"{h:02d}:00" for h in range(24)]
        available_times = []

        for time in all_times:
            hour = int(time.split(':')[0])
            end_hour = hour + durasi

            is_available = True
            
            for book in booked:
                jm = book['jam_mulai']
                js = book['jam_selesai']

                # Handle berbagai tipe data dari MySQL
                if isinstance(jm, str):
                    booked_start = int(jm.split(':')[0])
                elif isinstance(jm, datetime.timedelta):
                    booked_start = jm.seconds // 3600
                else:
                    # datetime.time object
                    booked_start = jm.hour

                if isinstance(js, str):
                    booked_end = int(js.split(':')[0])
                elif isinstance(js, datetime.timedelta):
                    booked_end = js.seconds // 3600
                else:
                    # datetime.time object
                    booked_end = js.hour

                # Handle jam yang lewat tengah malam
                if booked_end < booked_start:
                    booked_end += 24
                
                if end_hour < hour:
                    end_hour += 24

                # Cek overlap (bentrok)
                # Overlap terjadi jika: NOT (end <= booked_start OR start >= booked_end)
                if not (end_hour <= booked_start or hour >= booked_end):
                    is_available = False
                    break

            if is_available:
                available_times.append(time)

        return jsonify({"available_times": available_times})
        
    except Exception as e:
        print(f"Error checking availability: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"available_times": []})

# ===========================
# API - CEK KETERSEDIAAN SATUAN
# ===========================
@app.route('/api/check-availability-satuan')
def check_availability_satuan():
    import datetime

    tanggal = request.args.get('tanggal')
    durasi = int(request.args.get('durasi'))
    id_alat = request.args.get('id_alat')

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT jam_mulai, durasi
            FROM transaksi_alat_satuan
            WHERE tanggal_sewa = %s
              AND id_alat = %s
        """, (tanggal, id_alat))

        booked = cursor.fetchall()
        cursor.close()
        conn.close()

        # jam kandidat: 00 - 23
        all_times = [f"{h:02d}:00" for h in range(24)]
        available = []

        def parse_hour(v):
            if isinstance(v, str):
                return int(v.split(':')[0])
            if isinstance(v, datetime.timedelta):
                return v.seconds // 3600
            if isinstance(v, datetime.time):
                return v.hour
            return int(str(v).split(':')[0])

        for t in all_times:
            start = int(t.split(":")[0])
            end = start + durasi

            ok = True
            for b in booked:
                bs = parse_hour(b['jam_mulai'])
                be = bs + int(b['durasi'])

                if not (end <= bs or start >= be):
                    ok = False
                    break

            if ok:
                available.append(t)

        return jsonify({"available_times": available})

    except Exception as e:
        print("ERR:", e)
        return jsonify({"available_times": []})


# ===========================
# API - CEK KETERSEDIAAN STUDIO
# ===========================
@app.route('/api/check-availability-studio')
def check_availability_studio():
    """API untuk cek jam yang tersedia untuk booking studio"""
    import datetime
    
    tanggal = request.args.get('tanggal')
    
    if not tanggal:
        return jsonify({"available_times": []})
    
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"available_times": []})
            
        cursor = conn.cursor(dictionary=True)
        
        # Ambil semua booking studio di tanggal tersebut
        query = """
        SELECT jam_mulai, jam_selesai 
        FROM booking_studio 
        WHERE tanggal = %s
        """
        cursor.execute(query, (tanggal,))
        booked = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        # Generate semua jam yang mungkin (00:00 - 23:00)
        all_times = []
        for h in range(24):
            all_times.append(f"{h:02d}:00")
        
        available_times = []
        
        for time in all_times:
            hour = int(time.split(':')[0])
            is_available = True
            
            for book in booked:
                jm = book['jam_mulai']
                js = book['jam_selesai']
                
                # Handle berbagai tipe data dari MySQL
                if isinstance(jm, str):
                    booked_start = int(jm.split(':')[0])
                elif isinstance(jm, datetime.timedelta):
                    booked_start = jm.seconds // 3600
                else:
                    # datetime.time object
                    booked_start = jm.hour
                
                if isinstance(js, str):
                    booked_end = int(js.split(':')[0])
                elif isinstance(js, datetime.timedelta):
                    booked_end = js.seconds // 3600
                else:
                    # datetime.time object
                    booked_end = js.hour
                
                # Handle jam yang lewat tengah malam
                if booked_end < booked_start:
                    booked_end += 24
                
                # Jam tidak tersedia jika berada di dalam range booking
                if hour >= booked_start and hour < booked_end:
                    is_available = False
                    break
            
            if is_available:
                available_times.append(time)
        
        return jsonify({"available_times": available_times})
        
    except Exception as e:
        print(f"Error checking studio availability: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"available_times": []})

# ===========================
# ROUTES - SIMPAN BOOKING SATUAN
# ===========================
@app.route('/booking-alat-satuan', methods=['POST'])
def booking_alat_satuan():
    """Simpan booking alat satuan ke database"""
    try:
        nama = request.form.get('nama_penyewa')
        nomor_wa = request.form.get('nomor_wa')
        alamat = request.form.get('alamat')
        tanggal_sewa = request.form.get('tanggal_sewa')
        jam_mulai = request.form.get('jam_mulai')
        cart_data = request.form.get('cart_data')
        
        # Parse cart data
        import json
        cart = json.loads(cart_data)
        
        conn = get_db_connection()
        if not conn:
            return jsonify({"success": False, "message": "Database connection failed"})
            
        cursor = conn.cursor()
        
        # Insert setiap item di cart
        for item in cart:
            query = """
            INSERT INTO transaksi_alat_satuan 
            (id_alat, nama_penyewa, nomor_wa, alamat, tanggal_sewa, jam_mulai, durasi, harga) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            durasi = '12' if '12 JAM' in item['durasi'] else '24'
            cursor.execute(query, (item['id'], nama, nomor_wa, alamat, tanggal_sewa, jam_mulai, durasi, item['harga']))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"success": True})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"success": False, "message": str(e)})


# ===========================
# ROUTES - LOGIN
# ===========================
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        try:
            conn = get_db_connection()
            if not conn:
                return render_template('login.html', error='Koneksi database gagal')
            
            cursor = conn.cursor(dictionary=True)
            
            # Cek username dan password di database
            query = "SELECT * FROM pengguna WHERE username = %s AND password = %s"
            cursor.execute(query, (username, password))
            user = cursor.fetchone()
            
            cursor.close()
            conn.close()
            
            if user:
                # Simpan session
                session['user_id'] = user['id_pengguna']  
                session['username'] = username
                
                # Login berhasil - cek role berdasarkan username
                if username == 'admin321':
                    return redirect(url_for('admin_dashboard'))
                elif username == 'owner321':
                    return redirect(url_for('owner_dashboard'))
                else:
                    return render_template('login.html', error='Akun tidak memiliki akses')
            else:
                return render_template('login.html', error='Username atau password salah')
                
        except Exception as e:
            print(f"Error login: {e}")
            return render_template('login.html', error='Terjadi kesalahan sistem')
    
    return render_template('login.html')


# ===========================
# ROUTES - ADMIN DASHBOARD
# ===========================
@app.route('/admin')
def admin_dashboard():
    if 'username' not in session or session['username'] != 'admin321':
        return redirect(url_for('login'))
    
    return render_template('admin.html', username=session['username'])


# ===========================
# ADMIN - KELOLA BOOKING STUDIO
# ===========================
@app.route('/admin/booking-studio')
def admin_booking_studio():
    if 'username' not in session or session['username'] != 'admin321':
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM booking_studio ORDER BY tanggal DESC, jam_mulai DESC")
    bookings = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('booking_studio.html', bookings=bookings)


@app.route('/admin/booking-studio/update/<int:id>', methods=['POST'])
def admin_update_booking_studio(id):
    if 'username' not in session:
        return jsonify({"success": False, "message": "Unauthorized"})
    
    status = request.form.get('status')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE booking_studio SET status = %s WHERE id_booking = %s", (status, id))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


@app.route('/admin/booking-studio/delete/<int:id>', methods=['POST'])
def admin_delete_booking_studio(id):
    if 'username' not in session:
        return jsonify({"success": False})
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM booking_studio WHERE id_booking = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - KELOLA TRANSAKSI PAKET
# ===========================
@app.route('/admin/transaksi-paket')
def admin_transaksi_paket():
    if 'username' not in session or session['username'] != 'admin321':
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT t.*, s.nama_set 
    FROM transaksi_set_alat t
    JOIN set_alat s ON t.id_set_alat = s.id_set_alat
    ORDER BY t.tanggal_sewa DESC
    """
    cursor.execute(query)
    transaksi = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('admin_transaksi_paket.html', transaksi=transaksi)


@app.route('/admin/transaksi-paket/delete/<int:id>', methods=['POST'])
def admin_delete_transaksi_paket(id):
    if 'username' not in session:
        return jsonify({"success": False})
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transaksi_set_alat WHERE id_transaksi_set = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - KELOLA TRANSAKSI SATUAN
# ===========================
@app.route('/admin/transaksi-satuan')
def admin_transaksi_satuan():
    if 'username' not in session or session['username'] != 'admin321':
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT t.*, a.nama_alat, a.kategori 
    FROM transaksi_alat_satuan t
    JOIN alat_satuan a ON t.id_alat = a.id_alat
    ORDER BY t.tanggal_sewa DESC
    """
    cursor.execute(query)
    transaksi = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('admin_transaksi_satuan.html', transaksi=transaksi)


@app.route('/admin/transaksi-satuan/delete/<int:id>', methods=['POST'])
def admin_delete_transaksi_satuan(id):
    if 'username' not in session:
        return jsonify({"success": False})
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transaksi_alat_satuan WHERE id_transaksi_satuan = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - KELOLA PAKET ALAT
# ===========================
@app.route('/admin/alat')
def admin_alat():
    if 'username' not in session or session['username'] != 'admin321':
        return redirect(url_for('login'))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM alat_satuan ORDER BY kategori, nama_alat")
    alat_list = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('admin-alat.html', alat_list=alat_list)


@app.route('/admin/paket-alat/add', methods=['POST'])
def admin_add_paket():
    if 'username' not in session:
        return jsonify({"success": False})
    
    nama_set = request.form.get('nama_set')
    harga_12 = request.form.get('harga_12_jam')
    harga_24 = request.form.get('harga_24_jam')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO set_alat (nama_set, harga_12_jam, harga_24_jam) VALUES (%s, %s, %s)", 
                   (nama_set, harga_12, harga_24))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


@app.route('/admin/paket-alat/delete/<int:id>', methods=['POST'])
def admin_delete_paket(id):
    if 'username' not in session:
        return jsonify({"success": False})
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM set_alat WHERE id_set_alat = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - KELOLA ALAT SATUAN
# ===========================
@app.route('/admin/alat-satuan')
def admin_alat_satuan_page():
    if 'username' not in session or session['username'] != 'admin321':
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM alat_satuan ORDER BY kategori, nama_alat")
    alat_list = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return render_template('admin_alat_satuan.html', alat_list=alat_list)


@app.route('/admin/alat-satuan/add', methods=['POST'])
def admin_add_alat():
    if 'username' not in session:
        return jsonify({"success": False, "message": "Unauthorized"})
    
    id_alat = request.form.get('id_alat')
    nama_alat = request.form.get('nama_alat')
    kategori = request.form.get('kategori')
    jenis_alat = request.form.get('jenis_alat')
    harga_12 = request.form.get('harga_12jam')
    harga_24 = request.form.get('harga_24jam')
    
    conn = get_db_connection()
    if not conn:
        return jsonify({"success": False, "message": "Database connection failed"})
    
    cursor = conn.cursor()
    
    try:
        # Cek apakah ID sudah ada
        cursor.execute("SELECT id_alat FROM alat_satuan WHERE id_alat = %s", (id_alat,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({"success": False, "message": f"ID {id_alat} sudah digunakan!"})
        
        # Insert dengan ID manual
        cursor.execute("""
            INSERT INTO alat_satuan 
            (id_alat, nama_alat, kategori, jenis_alat, harga_sewa_12jam, harga_sewa_24jam) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (id_alat, nama_alat, kategori, jenis_alat, harga_12, harga_24))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"success": True})
        
    except Exception as e:
        print(f"Error adding alat: {e}")
        cursor.close()
        conn.close()
        return jsonify({"success": False, "message": str(e)})


@app.route('/admin/alat-satuan/delete/<int:id>', methods=['POST'])
def admin_delete_alat(id):
    if 'username' not in session:
        return jsonify({"success": False})
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM alat_satuan WHERE id_alat = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# API untuk statistik dashboard
@app.route('/admin/api/stats')
def admin_stats():
    if 'username' not in session:
        return jsonify({"error": "Unauthorized"}), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify({
            "total_studio": 0,
            "total_paket": 0,
            "total_satuan": 0,
            "total_pendapatan": 0
        })
    
    cursor = conn.cursor()
    
    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year

    # Pendapatan studio bulan ini
    cursor.execute("""
        SELECT COALESCE(SUM(total_harga), 0)
        FROM booking_studio
        WHERE MONTH(tanggal) = %s AND YEAR(tanggal) = %s
    """, (current_month, current_year))
    pendapatan_studio = cursor.fetchone()[0]

    # Pendapatan paket alat bulan ini - FIXED (hapus duplikasi parameter)
    cursor.execute("""
        SELECT COALESCE(
            SUM(
                CASE 
                    WHEN t.durasi = 12 THEN s.harga_12_jam
                    WHEN t.durasi = 24 THEN s.harga_24_jam
                    ELSE 0
                END
            ), 0
        )
        FROM transaksi_set_alat t
        JOIN set_alat s ON t.id_set_alat = s.id_set_alat
        WHERE MONTH(t.tanggal_sewa) = %s AND YEAR(t.tanggal_sewa) = %s
    """, (current_month, current_year))
    pendapatan_paket = cursor.fetchone()[0]

    # Pendapatan alat satuan bulan ini
    cursor.execute("""
        SELECT COALESCE(SUM(harga), 0)
        FROM transaksi_alat_satuan
        WHERE MONTH(tanggal_sewa) = %s AND YEAR(tanggal_sewa) = %s
    """, (current_month, current_year))
    pendapatan_satuan = cursor.fetchone()[0]

    total_pendapatan = pendapatan_studio + pendapatan_paket + pendapatan_satuan

    cursor.close()
    conn.close()
    
    return jsonify({
        "total_studio": int(pendapatan_studio),
        "total_paket": int(pendapatan_paket),
        "total_satuan": int(pendapatan_satuan),
        "total_pendapatan": int(total_pendapatan)
    })


# Endpoint API 

# ===========================
# ADMIN - API STATS COUNT
# ===========================
@app.route('/admin/api/stats-count')
def admin_stats_count():
    if 'username' not in session:
        return jsonify({"error": "Unauthorized"}), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify({
            "selesai_studio": 0,
            "selesai_paket": 0,
            "selesai_satuan": 0,
            "proses_studio": 0,
            "proses_paket": 0,
            "proses_satuan": 0
        })
    
    cursor = conn.cursor()
    
    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year

    # SELESAI - Booking Studio
    cursor.execute("""
        SELECT COUNT(*)
        FROM booking_studio
        WHERE COALESCE(status_bayar, 'Proses') = 'Selesai'
          AND MONTH(tanggal) = %s 
          AND YEAR(tanggal) = %s
    """, (current_month, current_year))
    selesai_studio = cursor.fetchone()[0]

    # SELESAI - Paket Alat
    cursor.execute("""
        SELECT COUNT(*)
        FROM transaksi_set_alat
        WHERE COALESCE(status_bayar, 'Proses') = 'Selesai'
          AND MONTH(tanggal_sewa) = %s 
          AND YEAR(tanggal_sewa) = %s
    """, (current_month, current_year))
    selesai_paket = cursor.fetchone()[0]

    # SELESAI - Alat Satuan
    cursor.execute("""
        SELECT COUNT(*)
        FROM transaksi_alat_satuan
        WHERE COALESCE(status_bayar, 'Proses') = 'Selesai'
          AND MONTH(tanggal_sewa) = %s 
          AND YEAR(tanggal_sewa) = %s
    """, (current_month, current_year))
    selesai_satuan = cursor.fetchone()[0]

    # PROSES - Booking Studio
    cursor.execute("""
        SELECT COUNT(*)
        FROM booking_studio
        WHERE COALESCE(status_bayar, 'Proses') = 'Proses'
          AND MONTH(tanggal) = %s 
          AND YEAR(tanggal) = %s
    """, (current_month, current_year))
    proses_studio = cursor.fetchone()[0]

    # PROSES - Paket Alat
    cursor.execute("""
        SELECT COUNT(*)
        FROM transaksi_set_alat
        WHERE COALESCE(status_bayar, 'Proses') = 'Proses'
          AND MONTH(tanggal_sewa) = %s 
          AND YEAR(tanggal_sewa) = %s
    """, (current_month, current_year))
    proses_paket = cursor.fetchone()[0]

    # PROSES - Alat Satuan
    cursor.execute("""
        SELECT COUNT(*)
        FROM transaksi_alat_satuan
        WHERE COALESCE(status_bayar, 'Proses') = 'Proses'
          AND MONTH(tanggal_sewa) = %s 
          AND YEAR(tanggal_sewa) = %s
    """, (current_month, current_year))
    proses_satuan = cursor.fetchone()[0]

    cursor.close()
    conn.close()
    
    print(f"DEBUG Stats - Selesai Studio: {selesai_studio}, Proses Studio: {proses_studio}")  # Debug
    
    return jsonify({
        "selesai_studio": selesai_studio,
        "selesai_paket": selesai_paket,
        "selesai_satuan": selesai_satuan,
        "proses_studio": proses_studio,
        "proses_paket": proses_paket,
        "proses_satuan": proses_satuan
    })

# ===========================
# ADMIN - API BOOKING STUDIO
# ===========================
@app.route('/admin/api/booking-studio')
def admin_api_booking_studio():
    if 'username' not in session or session['username'] != 'admin321':
        return jsonify({"error": "Unauthorized"}), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify([])
        
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT 
            id_booking,
            nama_penyewa,
            no_wa,
            tanggal,
            TIME_FORMAT(jam_mulai, '%H:%i') AS jam_mulai,
            TIME_FORMAT(jam_selesai, '%H:%i') AS jam_selesai,
            total_harga,
            COALESCE(status_bayar, 'Proses') AS status_bayar
        FROM booking_studio
        ORDER BY tanggal DESC, jam_mulai DESC
    """)
    bookings = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return jsonify(bookings)


# ===========================
# ADMIN - API TRANSAKSI PAKET
# ===========================
@app.route('/admin/api/transaksi-paket')
def admin_api_transaksi_paket():
    if 'username' not in session or session['username'] != 'admin321':
        return jsonify({"error": "Unauthorized"}), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify([])
        
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT 
            t.id_transaksi_set AS id_transaksi,
            s.nama_set,
            t.nama_penyewa,
            t.nomor_wa,
            t.tanggal_sewa,
            TIME_FORMAT(t.jam_mulai, '%H:%i') AS jam_mulai,
            TIME_FORMAT(t.jam_selesai, '%H:%i') AS jam_selesai,
            t.durasi,
            COALESCE(t.status_bayar, 'Proses') AS status_bayar
        FROM transaksi_set_alat t
        JOIN set_alat s ON t.id_set_alat = s.id_set_alat
        ORDER BY t.tanggal_sewa DESC
    """)
    transaksi = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return jsonify(transaksi)


# ===========================
# ADMIN - API TRANSAKSI SATUAN
# ===========================
@app.route('/admin/api/transaksi-satuan')
def admin_api_transaksi_satuan():
    if 'username' not in session or session['username'] != 'admin321':
        return jsonify({"error": "Unauthorized"}), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify([])
        
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT 
            t.id_transaksi_satuan AS id_transaksi,
            a.nama_alat,
            a.kategori,
            t.nama_penyewa,
            t.nomor_wa,
            t.tanggal_sewa,
            t.durasi,
            t.harga,
            COALESCE(t.status_bayar, 'Proses') AS status_bayar
        FROM transaksi_alat_satuan t
        JOIN alat_satuan a ON t.id_alat = a.id_alat
        ORDER BY t.tanggal_sewa DESC
    """)
    transaksi = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return jsonify(transaksi)


# ===========================
# ADMIN - UPDATE STATUS BOOKING STUDIO
# ===========================
@app.route('/admin/studio/update-status/<int:id>', methods=['POST'])
def admin_update_status_studio(id):
    if 'username' not in session:
        return jsonify({"success": False, "message": "Unauthorized"})
    
    status = request.form.get('status')
    
    print(f"DEBUG: Updating studio ID {id} to status '{status}'")  # Debug
    
    conn = get_db_connection()
    if not conn:
        return jsonify({"success": False, "message": "Database connection failed"})
    
    cursor = conn.cursor()
    
    try:
        cursor.execute("UPDATE booking_studio SET status_bayar = %s WHERE id_booking = %s", (status, id))
        conn.commit()
        
        print(f"DEBUG: Updated {cursor.rowcount} rows")  # Debug
        
        cursor.close()
        conn.close()
        return jsonify({"success": True})
    except Exception as e:
        print(f"ERROR updating status: {e}")
        cursor.close()
        conn.close()
        return jsonify({"success": False, "message": str(e)})


# ===========================
# ADMIN - UPDATE STATUS PAKET
# ===========================
@app.route('/admin/paket/update-status/<int:id>', methods=['POST'])
def admin_update_status_paket(id):
    if 'username' not in session:
        return jsonify({"success": False, "message": "Unauthorized"})
    
    status = request.form.get('status')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE transaksi_set_alat SET status_bayar = %s WHERE id_transaksi_set = %s", (status, id))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - UPDATE STATUS SATUAN
# ===========================
@app.route('/admin/satuan/update-status/<int:id>', methods=['POST'])
def admin_update_status_satuan(id):
    if 'username' not in session:
        return jsonify({"success": False, "message": "Unauthorized"})
    
    status = request.form.get('status')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE transaksi_alat_satuan SET status_bayar = %s WHERE id_transaksi_satuan = %s", (status, id))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - DELETE BOOKING STUDIO
# ===========================
@app.route('/admin/studio/delete/<int:id>', methods=['POST'])
def admin_delete_studio(id):
    if 'username' not in session:
        return jsonify({"success": False})
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM booking_studio WHERE id_booking = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - DELETE TRANSAKSI PAKET
# ===========================
@app.route('/admin/paket/delete/<int:id>', methods=['POST'])
def admin_delete_paket_transaksi(id):
    if 'username' not in session:
        return jsonify({"success": False})
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transaksi_set_alat WHERE id_transaksi_set = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - DELETE TRANSAKSI SATUAN
# ===========================
@app.route('/admin/satuan/delete/<int:id>', methods=['POST'])
def admin_delete_satuan_transaksi(id):
    if 'username' not in session:
        return jsonify({"success": False})
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transaksi_alat_satuan WHERE id_transaksi_satuan = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"success": True})


# ===========================
# ADMIN - API PAKET ALAT (untuk kelola alat)
# ===========================
@app.route('/admin/api/paket-alat')
def admin_api_paket_alat():
    if 'username' not in session or session['username'] != 'admin321':
        return jsonify({"error": "Unauthorized"}), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify([])
        
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM set_alat ORDER BY id_set_alat")
    paket = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return jsonify(paket)


# ===========================
# ADMIN - API ALAT SATUAN (untuk kelola alat)
# ===========================
@app.route('/admin/api/alat-satuan')
def admin_api_alat_satuan():
    if 'username' not in session or session['username'] != 'admin321':
        return jsonify({"error": "Unauthorized"}), 401
    
    conn = get_db_connection()
    if not conn:
        return jsonify([])
        
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM alat_satuan ORDER BY kategori, nama_alat")
    alat = cursor.fetchall()
    cursor.close()
    conn.close()
    
    return jsonify(alat)



# ===========================
# ROUTES - OWNER DASHBOARD
# ===========================
@app.route('/owner')
def owner_dashboard():
    if 'username' not in session or session['username'] != 'owner321':
        return redirect(url_for('login'))
    
    auto_update_status() 
    return render_template('owner.html', username=session['username'])


# ===========================
# OWNER - API BOOKING STUDIO
# ===========================
@app.route('/owner/api/booking-studio')
def owner_booking_studio():
    if 'username' not in session or session['username'] != 'owner321':
        return jsonify({"error": "Unauthorized"}), 401
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id_booking AS id,
            nama_penyewa,
            no_wa AS kontak,
            tanggal AS tanggal_transaksi,
            TIME_FORMAT(jam_mulai, '%H:%i') AS jam_mulai,
            TIME_FORMAT(jam_selesai, '%H:%i') AS jam_selesai,
            total_harga,
            COALESCE(status_bayar, 'Proses') AS status
        FROM booking_studio
        ORDER BY tanggal DESC
    """)

    hasil = cursor.fetchall()
    cursor.close()
    conn.close()

    return jsonify({"data": hasil})


# ===========================
# OWNER - API TRANSAKSI PAKET
# ===========================
@app.route('/owner/api/transaksi-paket')
def owner_transaksi_paket():
    if 'username' not in session or session['username'] != 'owner321':
        return jsonify({"error": "Unauthorized"}), 401

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            t.id_transaksi_set AS id,
            t.nama_penyewa,
            t.nomor_wa AS kontak,
            t.tanggal_sewa AS tanggal_transaksi,
            TIME_FORMAT(t.jam_mulai, '%H:%i') AS jam_mulai,
            TIME_FORMAT(t.jam_selesai, '%H:%i') AS jam_selesai,
            CASE 
                WHEN t.durasi = 12 THEN s.harga_12_jam 
                ELSE s.harga_24_jam 
            END AS total_harga,
            COALESCE(t.status_bayar, 'Proses') AS status,
            s.nama_set AS detail
        FROM transaksi_set_alat t
        JOIN set_alat s ON s.id_set_alat = t.id_set_alat
        ORDER BY t.tanggal_sewa DESC
    """)

    hasil = cursor.fetchall()
    cursor.close()
    conn.close()

    return jsonify({"data": hasil})


# ===========================
# OWNER - API TRANSAKSI SATUAN
# ===========================
@app.route('/owner/api/transaksi-satuan')
def owner_transaksi_satuan():
    if 'username' not in session or session['username'] != 'owner321':
        return jsonify({"error": "Unauthorized"}), 401

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            t.id_transaksi_satuan AS id,
            t.nama_penyewa,
            t.nomor_wa AS kontak,
            t.tanggal_sewa AS tanggal_transaksi,
            TIME_FORMAT(t.jam_mulai, '%H:%i') AS jam_mulai,
            '-' AS jam_selesai,
            CASE 
                WHEN t.durasi = 12 THEN a.harga_sewa_12jam
                ELSE a.harga_sewa_24jam
            END AS total_harga,
            COALESCE(t.status_bayar, 'Proses') AS status,
            a.nama_alat AS detail
        FROM transaksi_alat_satuan t
        JOIN alat_satuan a ON a.id_alat = t.id_alat
        ORDER BY t.tanggal_sewa DESC
    """)

    hasil = cursor.fetchall()
    cursor.close()
    conn.close()

    return jsonify({"data": hasil})


# ===========================
# OWNER - API STATISTIK (FIXED)
# ===========================
@app.route('/owner/api/stats')
def owner_stats():
    if 'username' not in session or session['username'] != 'owner321':
        return jsonify({"error": "Unauthorized"}), 401
    
    auto_update_status()
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Ambil bulan dan tahun saat ini
    current_month = datetime.datetime.now().month
    current_year = datetime.datetime.now().year
    
    # Total booking studio bulan ini
    cursor.execute("""
        SELECT COUNT(*) FROM booking_studio 
        WHERE MONTH(tanggal) = %s AND YEAR(tanggal) = %s
    """, (current_month, current_year))
    booking_bulan_ini = cursor.fetchone()[0]
    
    # Total transaksi paket bulan ini
    cursor.execute("""
        SELECT COUNT(*) FROM transaksi_set_alat 
        WHERE MONTH(tanggal_sewa) = %s AND YEAR(tanggal_sewa) = %s
    """, (current_month, current_year))
    transaksi_paket = cursor.fetchone()[0]
    
    # Total transaksi satuan bulan ini
    cursor.execute("""
        SELECT COUNT(*) FROM transaksi_alat_satuan 
        WHERE MONTH(tanggal_sewa) = %s AND YEAR(tanggal_sewa) = %s
    """, (current_month, current_year))
    transaksi_satuan = cursor.fetchone()[0]
    
    total_transaksi = transaksi_paket + transaksi_satuan
    
    # Pendapatan bulan ini - BOOKING STUDIO
    cursor.execute("""
        SELECT COALESCE(SUM(total_harga), 0) FROM booking_studio 
        WHERE MONTH(tanggal) = %s AND YEAR(tanggal) = %s
    """, (current_month, current_year))
    pendapatan_studio = cursor.fetchone()[0]
    
    # Pendapatan bulan ini - PAKET ALAT
    cursor.execute("""
        SELECT COALESCE(
            SUM(
                CASE 
                    WHEN t.durasi = 12 THEN s.harga_12_jam
                    WHEN t.durasi = 24 THEN s.harga_24_jam
                    ELSE 0
                END
            ), 0
        )
        FROM transaksi_set_alat t
        JOIN set_alat s ON t.id_set_alat = s.id_set_alat
        WHERE MONTH(t.tanggal_sewa) = %s AND YEAR(t.tanggal_sewa) = %s
    """, (current_month, current_year))
    pendapatan_paket = cursor.fetchone()[0]
    
    # Pendapatan bulan ini - ALAT SATUAN
    cursor.execute("""
        SELECT COALESCE(
            SUM(
                CASE 
                    WHEN t.durasi = 12 THEN a.harga_sewa_12jam
                    WHEN t.durasi = 24 THEN a.harga_sewa_24jam
                    ELSE 0
                END
            ), 0
        )
        FROM transaksi_alat_satuan t
        JOIN alat_satuan a ON t.id_alat = a.id_alat
        WHERE MONTH(t.tanggal_sewa) = %s AND YEAR(t.tanggal_sewa) = %s
    """, (current_month, current_year))
    pendapatan_satuan = cursor.fetchone()[0]
    
    total_pendapatan = pendapatan_studio + pendapatan_paket + pendapatan_satuan
    
    cursor.close()
    conn.close()
    
    return jsonify({
        "booking_bulan_ini": booking_bulan_ini,
        "total_transaksi": total_transaksi,
        "total_pendapatan": int(total_pendapatan),
        "transaksi_paket": transaksi_paket,
        "transaksi_satuan": transaksi_satuan
    })


# ===========================
# OWNER - API FORECAST ALET SATUAN
# ===========================
@app.route('/owner/api/forecast-alat-satuan')
def owner_forecast_alat_satuan():
    if 'username' not in session or session['username'] != 'owner321':
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    # Ambil alpha dari query, default 0.5
    alpha_str = request.args.get('alpha', '0.5')
    try:
        alpha = float(alpha_str)
    except ValueError:
        alpha = 0.5

    # Clamp alpha supaya 0 < alpha < 1
    if alpha <= 0:
        alpha = 0.1
    if alpha >= 1:
        alpha = 0.9

    conn = get_db_connection()
    if not conn:
        return jsonify({"success": False, "message": "Gagal koneksi database"})

    cursor = conn.cursor()
    # Ambil jumlah transaksi alat satuan per bulan (yang sudah dibayar)
    cursor.execute("""
        SELECT DATE_FORMAT(tanggal_sewa, '%Y-%m') AS bulan, COUNT(*) AS jumlah
        FROM transaksi_alat_satuan
        WHERE status_bayar = 'Selesai'
        GROUP BY bulan
        ORDER BY bulan
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    labels = [r[0] for r in rows]
    actual = [int(r[1]) for r in rows]

    # Forecasting minimal 2 bulan
    if len(actual) < 2:
        return jsonify({
            "success": False,
            "message": "Data transaksi alat satuan belum cukup untuk forecasting (minimal 2 bulan).",
            "labels": labels,
            "actual": actual,
            "fitted": [],
            "alpha": alpha,
            "mse": None,
            "next_forecast": None
        })

    # Hitung SES in-sample
    fitted = ses_forecast(actual, alpha)
    mse_val = mse(actual, fitted)

    # Forecast bulan berikutnya (t+1)
    next_forecast = alpha * actual[-1] + (1 - alpha) * fitted[-1]

    return jsonify({
        "success": True,
        "labels": labels,           # ['2025-10', '2025-11', ...]
        "actual": actual,           # [jumlah_bulan1, jumlah_bulan2, ...]
        "fitted": fitted,           # forecast in-sample
        "alpha": alpha,
        "mse": mse_val,
        "next_forecast": next_forecast
    })


@app.route('/owner/api/forecast-per-kategori')
def owner_forecast_per_kategori():
    if 'username' not in session or session['username'] != 'owner321':
        return jsonify({"success": False, "message": "Unauthorized"}), 403

    # Ambil alpha dari query, default 0.5
    alpha_str = request.args.get('alpha', '0.5')
    try:
        alpha = float(alpha_str)
    except ValueError:
        alpha = 0.5

    # Clamp alpha supaya 0 < alpha < 1
    if alpha <= 0:
        alpha = 0.1
    if alpha >= 1:
        alpha = 0.9

    conn = get_db_connection()
    if not conn:
        return jsonify({"success": False, "message": "Gagal koneksi database"})

    cursor = conn.cursor()
    
    # Ambil jumlah transaksi per bulan dan per kategori
    cursor.execute("""
        SELECT 
            DATE_FORMAT(t.tanggal_sewa, '%Y-%m') AS bulan, 
            a.kategori,
            COUNT(*) AS jumlah
        FROM transaksi_alat_satuan t
        JOIN alat_satuan a ON t.id_alat = a.id_alat
        WHERE t.status_bayar = 'Selesai'
        GROUP BY bulan, a.kategori
        ORDER BY bulan, a.kategori
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    # Minimal 2 bulan untuk forecasting
    if len(rows) < 2:
        return jsonify({
            "success": False,
            "message": "Data transaksi belum cukup untuk forecasting per kategori (minimal 2 bulan).",
            "categories": []
        })

    # Kelompokkan data per kategori
    kategori_data = {}
    all_months = set()
    
    for bulan, kategori, jumlah in rows:
        all_months.add(bulan)
        if kategori not in kategori_data:
            kategori_data[kategori] = {}
        kategori_data[kategori][bulan] = int(jumlah)
    
    # Sort months chronologically
    sorted_months = sorted(list(all_months))
    
    # Hitung forecast untuk setiap kategori
    result_by_category = []
    
    for kategori, monthly_data in kategori_data.items():
        # Buat array actual dengan 0 untuk bulan yang tidak ada transaksi
        actual = [monthly_data.get(month, 0) for month in sorted_months]
        
        # Hitung SES in-sample
        fitted = ses_forecast(actual, alpha)
        mse_val = mse(actual, fitted)
        
        # Forecast bulan berikutnya (t+1)
        next_forecast = alpha * actual[-1] + (1 - alpha) * fitted[-1]
        
        result_by_category.append({
            "kategori": kategori,
            "labels": sorted_months,
            "actual": actual,
            "fitted": fitted,
            "mse": mse_val,
            "next_forecast": next_forecast
        })
    
    return jsonify({
        "success": True,
        "alpha": alpha,
        "categories": result_by_category,
        "all_months": sorted_months
    })

# ===========================
# LOGOUT
# ===========================
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


# ===========================
# RUN SERVER
# ===========================
if __name__ == '__main__':
    print("🎸 Neo 2000 Server running on http://localhost:5000")
    print("🔌 Routes:")
    print("   - / (Home)")
    print("   - /booking-studio (Customer)")
    print("   - /booking-alat (Customer)")
    print("   - /login (Admin/Owner Login)")
    print("   - /admin (Admin Dashboard)")
    print("   - /owner (Owner Dashboard)")
    app.run(debug=True, port=5000)