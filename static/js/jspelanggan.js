// ===========================
// GLOBAL VARIABLES
// ===========================
let cart = [];

// ===========================
// TAB SWITCHING
// ===========================
const tabButtons = document.querySelectorAll('.tab-btn');
const tabContents = document.querySelectorAll('.tab-content');

tabButtons.forEach(button => {
    button.addEventListener('click', () => {
        const targetTab = button.dataset.tab;
        
        // Remove active dari semua tab
        tabButtons.forEach(btn => btn.classList.remove('active'));
        tabContents.forEach(content => content.classList.remove('active'));
        
        // Add active ke tab yang diklik
        button.classList.add('active');
        document.getElementById(`tab-${targetTab}`).classList.add('active');
    });
});

// ===========================
// MOBILE MENU TOGGLE
// ===========================
const hamburger = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');

if (hamburger) {
    hamburger.addEventListener('click', () => {
        navMenu.classList.toggle('active');
    });
}

// ===========================
// CART FUNCTIONALITY - PAKET
// ===========================
const addPaketButtons = document.querySelectorAll('.btn-add-paket');

addPaketButtons.forEach(button => {
    button.addEventListener('click', () => {
        const paketId = button.dataset.paketId;
        const dropdown = document.querySelector(`.paket-dropdown[data-paket-id="${paketId}"]`);
        const selectedOption = dropdown.options[dropdown.selectedIndex];
        
        if (!selectedOption.value) {
            alert('Silakan pilih durasi terlebih dahulu!');
            return;
        }
        
        const itemData = {
            id: selectedOption.dataset.id,
            nama: selectedOption.dataset.nama,
            durasi: selectedOption.dataset.durasi,
            harga: parseInt(selectedOption.dataset.harga),
            type: 'paket'
        };
        
        // Cek apakah item sudah ada
        const existingIndex = cart.findIndex(item => 
            item.id === itemData.id && item.durasi === itemData.durasi && item.type === 'paket'
        );
        
        if (existingIndex > -1) {
            alert('Item ini sudah ada di keranjang!');
            return;
        }
        
        cart.push(itemData);
        dropdown.value = '';
        updateCartDisplay();
        
        // Visual feedback
        button.textContent = '✓ Ditambahkan';
        button.style.backgroundColor = '#10b981';
        setTimeout(() => {
            button.textContent = '+ Tambah';
            button.style.backgroundColor = '';
        }, 1000);
    });
});

// ===========================
// CART FUNCTIONALITY - SATUAN
// ===========================
const addItemButtons = document.querySelectorAll('.btn-add-item');

addItemButtons.forEach(button => {
    button.addEventListener('click', () => {
        const category = button.dataset.category;
        const dropdown = document.querySelector(`.alat-dropdown[data-category="${category}"]`);
        const selectedOption = dropdown.options[dropdown.selectedIndex];
        
        if (!selectedOption.value) {
            alert('Silakan pilih alat musik terlebih dahulu!');
            return;
        }
        
        const itemData = {
            id: selectedOption.dataset.id,
            nama: selectedOption.dataset.nama,
            kategori: selectedOption.dataset.kategori,
            durasi: selectedOption.dataset.durasi,
            harga: parseInt(selectedOption.dataset.harga),
            type: 'satuan'
        };
        
        // Cek apakah item sudah ada
        const existingIndex = cart.findIndex(item => 
            item.id === itemData.id && item.durasi === itemData.durasi && item.type === 'satuan'
        );
        
        if (existingIndex > -1) {
            alert('Item ini sudah ada di keranjang!');
            return;
        }
        
        cart.push(itemData);
        dropdown.value = '';
        updateCartDisplay(); // Ini akan trigger updateAvailableTimesSatuan()
        
        // Visual feedback
        button.textContent = '✓ Ditambahkan';
        button.style.backgroundColor = '#10b981';
        setTimeout(() => {
            button.textContent = '+ Tambah';
            button.style.backgroundColor = '';
        }, 1000);
    });
});

// ===========================
// UPDATE CART DISPLAY
// ===========================
function updateCartDisplay() {
    const cartList = document.getElementById('cart-list');
    const totalHarga = document.getElementById('total-harga');
    
    if (cart.length === 0) {
        cartList.innerHTML = '<p class="empty-message">Belum ada item dipilih</p>';
        totalHarga.textContent = 'Rp 0';
        updateCartData();
        
        // Reset dropdown jam
        const timeSelect = document.getElementById('jam-mulai');
        if (timeSelect) {
            timeSelect.innerHTML = '<option value="">-- Pilih tanggal & tambah alat dulu --</option>';
        }
        return;
    }
    
    let cartHTML = '';
    let total = 0;
    
    cart.forEach((item, index) => {
        total += item.harga;
        
        const typeLabel = item.type === 'paket' ? '📦 Paket' : '🎸 Satuan';
        const itemName = item.type === 'paket' 
            ? item.nama 
            : `${item.kategori} - ${item.nama}`;
        
        cartHTML += `
            <div class="cart-item">
                <div class="cart-item-info">
                    <h4>${typeLabel}: ${itemName}</h4>
                    <p>Durasi: ${item.durasi}</p>
                    <p class="cart-item-price">Rp ${formatRupiah(item.harga)}</p>
                </div>
                <button class="btn-remove-item" data-index="${index}">
                    Hapus
                </button>
            </div>
        `;
    });
    
    cartList.innerHTML = cartHTML;
    totalHarga.textContent = `Rp ${formatRupiah(total)}`;
    
    // Attach event listeners untuk tombol hapus
    document.querySelectorAll('.btn-remove-item').forEach(btn => {
        btn.addEventListener('click', () => {
            const index = parseInt(btn.dataset.index);
            cart.splice(index, 1);
            updateCartDisplay();
            
            // RE-CHECK availability setelah item dihapus
            updateAvailableTimesSatuan();
        });
    });
    
    updateCartData();
    
    // RE-CHECK availability setelah cart berubah
    updateAvailableTimesSatuan();
}

// ===========================
// UPDATE HIDDEN INPUT CART DATA
// ===========================
function updateCartData() {
    const cartDataInput = document.getElementById('cart-data');
    if (cartDataInput) {
        cartDataInput.value = JSON.stringify(cart);
    }
}

// ===========================
// FORMAT RUPIAH
// ===========================
function formatRupiah(angka) {
    return angka.toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
}

// ===========================
// CEK KETERSEDIAAN ALAT SATUAN - FIXED
// ===========================
async function updateAvailableTimesSatuan() {
    const tanggalInput = document.getElementById('tanggal-sewa');
    const timeSelect = document.getElementById('jam-mulai');

    if (!tanggalInput || !timeSelect) return;

    const tanggal = tanggalInput.value;
    
    // Reset jika belum ada tanggal atau cart kosong
    if (!tanggal || cart.length === 0) {
        timeSelect.innerHTML = '<option value="">-- Pilih tanggal & tambah alat dulu --</option>';
        return;
    }

    try {
        // Array untuk menyimpan jam yang available untuk SEMUA alat
        let allAvailableTimes = [];
        
        // Loop setiap item di cart (yang type satuan)
        const satuanItems = cart.filter(item => item.type === 'satuan');
        
        if (satuanItems.length === 0) {
            timeSelect.innerHTML = '<option value="">-- Tambah alat ke keranjang dulu --</option>';
            return;
        }
        
        for (let i = 0; i < satuanItems.length; i++) {
            const item = satuanItems[i];
            
            const idAlat = item.id;
            const durasiStr = item.durasi || '';
            const durasiInt = durasiStr.includes('24') ? 24 : 12;

            // Fetch availability untuk alat ini
            const res = await fetch(
                `/api/check-availability-satuan?id_alat=${idAlat}&tanggal=${tanggal}&durasi=${durasiInt}`
            );
            const data = await res.json();
            const available = data.available_times || [];

            // Untuk item pertama, set sebagai baseline
            if (i === 0) {
                allAvailableTimes = [...available];
            } else {
                // Untuk item selanjutnya, ambil INTERSECTION (jam yang sama-sama tersedia)
                allAvailableTimes = allAvailableTimes.filter(time => available.includes(time));
            }
        }

        // Populate dropdown dengan enable/disable sesuai availability
        timeSelect.innerHTML = '';

        for (let h = 0; h < 24; h++) {
            const jam = `${String(h).padStart(2, '0')}:00`;
            const opt = document.createElement('option');
            opt.value = jam;

            // Disable jika tidak available untuk SEMUA alat
            if (!allAvailableTimes.includes(jam)) {
                opt.disabled = true;
                opt.style.color = '#999';
                opt.textContent = `${jam} (Tidak Tersedia)`;
            } else {
                opt.textContent = jam;
            }

            timeSelect.appendChild(opt);
        }

        // Jika tidak ada jam tersedia sama sekali
        if (allAvailableTimes.length === 0) {
            const opt = document.createElement('option');
            opt.value = '';
            opt.textContent = 'Tidak ada jam tersedia untuk kombinasi alat ini';
            opt.disabled = true;
            opt.selected = true;
            timeSelect.innerHTML = '';
            timeSelect.appendChild(opt);
        }

    } catch (err) {
        console.error('Error checking availability:', err);
        timeSelect.innerHTML = '<option value="">Gagal memuat jam tersedia</option>';
    }
}

// ===========================
// FORM VALIDATION & QR MODAL - SATUAN
// ===========================
const bookingForm = document.getElementById('satuan-booking-form');
const qrModalSatuan = document.getElementById('qr-modal-satuan');

if (bookingForm) {
    bookingForm.addEventListener('submit', (e) => {
        e.preventDefault();
        
        if (cart.length === 0) {
            alert('Keranjang masih kosong! Silakan pilih alat musik terlebih dahulu.');
            return false;
        }
        
        const nama = document.getElementById('nama-pemesan').value.trim();
        const noHp = document.getElementById('no-hp').value.trim();
        const alamat = document.getElementById('alamat').value.trim();
        const tanggal = document.getElementById('tanggal-sewa').value;
        const jam = document.getElementById('jam-mulai').value;
        
        if (!nama || !noHp || !alamat || !tanggal || !jam) {
            alert('Mohon lengkapi semua data pemesan!');
            return false;
        }
        
        // Validasi nomor HP
        if (!/^08\d{8,11}$/.test(noHp)) {
            alert('Nomor HP harus diawali dengan 08 dan memiliki 10-13 digit!');
            return false;
        }
        
        updateCartData();
        
        // Format data untuk QR modal
        const totalHarga = cart.reduce((sum, item) => sum + item.harga, 0);
        const dateObj = new Date(tanggal);
        const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
        const tanggalFormatted = dateObj.toLocaleDateString('id-ID', options);
        
        // Update QR modal satuan
        document.getElementById('qr-nama-satuan').textContent = nama;
        document.getElementById('qr-tanggal-satuan').textContent = tanggalFormatted;
        document.getElementById('qr-waktu-satuan').textContent = jam;
        document.getElementById('qr-total-satuan').textContent = `Rp ${formatRupiah(totalHarga)}`;
        
        // Show QR modal
        qrModalSatuan.classList.add('show');
    });
}


// Payment done - satuan
const btnPaymentDoneSatuan = document.getElementById('btn-payment-done-satuan');
if (btnPaymentDoneSatuan) {
    btnPaymentDoneSatuan.addEventListener('click', function() {
        const formData = new FormData(bookingForm);
        
        // Disable button sementara
        btnPaymentDoneSatuan.disabled = true;
        btnPaymentDoneSatuan.textContent = 'Memproses...';
        
        fetch('/booking-alat-satuan', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            btnPaymentDoneSatuan.disabled = false;
            btnPaymentDoneSatuan.textContent = 'Selesai Bayar';
            
            if (data.success) {
                // Generate PDF Struk
                const totalHarga = cart.reduce((sum, item) => sum + item.harga, 0);
                
                // Buat daftar alat untuk detail
                const daftarAlat = cart.map(item => `${item.kategori} - ${item.nama} (${item.durasi})`).join(', ');
                
                const pdfData = {
                    jenis: 'Booking Alat Satuan',
                    nama: document.getElementById('nama-pemesan').value,
                    nomorWa: document.getElementById('no-hp').value,
                    alamat: document.getElementById('alamat').value,
                    tanggal: document.getElementById('qr-tanggal-satuan').textContent,
                    waktu: document.getElementById('qr-waktu-satuan').textContent,
                    detail: daftarAlat,
                    totalHarga: document.getElementById('qr-total-satuan').textContent
                };
                generateStrukPDF(pdfData);
                
                alert('Booking berhasil! Struk PDF akan otomatis terdownload.');
                qrModalSatuan.classList.remove('show');
                bookingForm.reset();
                cart = [];
                updateCartDisplay();
                window.scrollTo({ top: 0, behavior: 'smooth' });
            } else {
                alert('Terjadi kesalahan: ' + (data.message || 'Silakan coba lagi'));
            }
        })
        .catch(error => {
            console.error('Error:', error);
            btnPaymentDoneSatuan.disabled = false;
            btnPaymentDoneSatuan.textContent = 'Selesai Bayar';
            alert('Terjadi kesalahan saat menyimpan booking');
        });
    });
}

// Close modal satuan on outside click
if (qrModalSatuan) {
    window.addEventListener('click', (e) => {
        if (e.target === qrModalSatuan) {
            qrModalSatuan.classList.remove('show');
        }
    });
}

// ===========================
// DOM CONTENT LOADED
// ===========================
document.addEventListener('DOMContentLoaded', () => {
    // --- Set minimum date ---
    const tanggalInput = document.getElementById('tanggal-sewa');
    if (tanggalInput) {
        const today = new Date();
        const year = today.getFullYear();
        const month = String(today.getMonth() + 1).padStart(2, '0');
        const day = String(today.getDate()).padStart(2, '0');
        tanggalInput.min = `${year}-${month}-${day}`;
        
        // Cek availability saat tanggal berubah
        tanggalInput.addEventListener('change', updateAvailableTimesSatuan);
    }

    // --- Inisialisasi tampilan keranjang kalau ada ---
    if (document.getElementById('cart-list')) {
        updateCartDisplay();
    }

    // --- Jam selesai otomatis (alat SATUAN) ---
    const jamMulaiInput = document.getElementById('jam-mulai');
    const jamSelesaiHidden = document.getElementById('selected-jam-selesai-satuan');
    const summaryWaktu = document.getElementById('summary-waktu');

    if (jamMulaiInput && jamSelesaiHidden) {
        jamMulaiInput.addEventListener('change', function () {
            if (cart.length === 0) return;

            // Ambil durasi terpanjang dari cart (untuk alat satuan)
            const satuanItems = cart.filter(item => item.type === 'satuan');
            if (satuanItems.length === 0) return;
            
            const maxDurasi = Math.max(...satuanItems.map(item => {
                const durasiStr = item.durasi || '';
                return durasiStr.includes('24') ? 24 : 12;
            }));

            if (!this.value) return;

            const [startHourStr] = this.value.split(':');
            let endHour = parseInt(startHourStr, 10) + maxDurasi;

            if (endHour >= 24) {
                endHour -= 24;
            }

            const jamSelesai = `${String(endHour).padStart(2, '0')}:00`;

            jamSelesaiHidden.value = jamSelesai;

            if (summaryWaktu) {
                summaryWaktu.textContent = `${this.value} - ${jamSelesai}`;
            }
        });
    }
});