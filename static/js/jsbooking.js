// ===========================
// FUNGSI GENERATE PDF STRUK
// ===========================
function generateStrukPDF(data) {
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF();
    
    // Header
    doc.setFontSize(20);
    doc.setFont(undefined, 'bold');
    doc.text('NEO 2000 PRODUCTION', 105, 20, { align: 'center' });
    
    doc.setFontSize(10);
    doc.setFont(undefined, 'normal');
    doc.text('Jl. Tutul No.20b, Papringan, Caturtunggal, Kec. Depok, Kabupaten Sleman, Daerah Istimewa Yogyakarta 55281', 105, 28, { align: 'center' });
    doc.text('Telp: 0823-2801-7117', 105, 33, { align: 'center' });
    
    // Garis pemisah
    doc.setLineWidth(0.5);
    doc.line(20, 38, 190, 38);
    
    // Judul Struk
    doc.setFontSize(14);
    doc.setFont(undefined, 'bold');
    doc.text(data.jenis.toUpperCase(), 105, 48, { align: 'center' });
    
    // Detail booking
    doc.setFontSize(11);
    doc.setFont(undefined, 'normal');
    let y = 60;
    
    doc.text('Nama Penyewa:', 20, y);
    doc.text(data.nama, 70, y);
    y += 8;
    
    doc.text('No. WhatsApp:', 20, y);
    doc.text(data.nomorWa, 70, y);
    y += 8;
    
    if (data.alamat) {
        doc.text('Alamat:', 20, y);
        const splitAlamat = doc.splitTextToSize(data.alamat, 120);
        doc.text(splitAlamat, 70, y);
        y += (splitAlamat.length * 6) + 2;
    }
    
    doc.text('Tanggal:', 20, y);
    doc.text(data.tanggal, 70, y);
    y += 8;
    
    doc.text('Waktu:', 20, y);
    doc.text(data.waktu, 70, y);
    y += 8;
    
    if (data.detail) {
        doc.text('Detail:', 20, y);
        doc.text(data.detail, 70, y);
        y += 8;
    }
    
    // Garis sebelum total
    y += 2;
    doc.setLineWidth(0.3);
    doc.line(20, y, 190, y);
    y += 8;
    
    // Total
    doc.setFontSize(12);
    doc.setFont(undefined, 'bold');
    doc.text('TOTAL HARGA:', 20, y);
    doc.text(data.totalHarga, 190, y, { align: 'right' });
    
    // Garis bawah
    y += 5;
    doc.setLineWidth(0.5);
    doc.line(20, y, 190, y);
    
    // Footer
    y += 10;
    doc.setFontSize(9);
    doc.setFont(undefined, 'italic');
    doc.text('Terima kasih atas kepercayaan Anda!', 105, y, { align: 'center' });
    y += 5;
    doc.text('Simpan struk ini sebagai bukti pembayaran', 105, y, { align: 'center' });
    
    // Timestamp
    y += 10;
    const timestamp = new Date().toLocaleString('id-ID');
    doc.setFontSize(8);
    doc.text(`Dicetak: ${timestamp}`, 105, y, { align: 'center' });
    
    // Save PDF
    const filename = `Struk_${data.jenis}_${data.nama.replace(/\s/g, '_')}_${Date.now()}.pdf`;
    doc.save(filename);
}


// ===========================
// BOOKING STUDIO - SCRIPT WITH AVAILABILITY CHECK (DURASI)
// ===========================

document.addEventListener('DOMContentLoaded', function() {
    const dateInput = document.getElementById('studio-date');
    const timeSelect = document.getElementById('studio-time');
    const durationSelect = document.getElementById('studio-duration');
    const totalPriceElement = document.getElementById('total-price');
    const selectedDurationElement = document.getElementById('selected-duration');
    const selectedTimeElement = document.getElementById('selected-time');
    const selectedEndTimeElement = document.getElementById('selected-end-time');
    const form = document.getElementById('studio-booking-form');
    const qrModal = document.getElementById('qr-modal');
    const btnPaymentDone = document.getElementById('btn-payment-done');
    
    const PRICE_PER_HOUR = 35000;

    // Set minimum date to today
    if (dateInput) {
        const today = new Date().toISOString().split('T')[0];
        dateInput.setAttribute('min', today);
    }

    // ===========================
    // CEK KETERSEDIAAN JAM STUDIO
    // ===========================
    async function updateAvailableTimesStudio() {
        const tanggal = dateInput.value;
        
        if (!tanggal) {
            resetJamDropdown();
            return;
        }
        
        try {
            const response = await fetch(`/api/check-availability-studio?tanggal=${tanggal}`);
            const data = await response.json();
            const availableTimes = data.available_times || [];
            
            // Jam operasional studio: 10:00 - 23:00
            const operationalHours = ['10:00', '11:00', '12:00', '13:00', '14:00', '15:00', '16:00', '17:00', '18:00', '19:00', '20:00', '21:00', '22:00', '23:00'];
            
            // Update jam_mulai dropdown
            timeSelect.innerHTML = '<option value="">-- Pilih Jam --</option>';
            
            operationalHours.forEach(jam => {
                const opt = document.createElement('option');
                opt.value = jam;
                
                if (availableTimes.includes(jam)) {
                    opt.textContent = jam;
                } else {
                    opt.textContent = `${jam} (Tidak Tersedia)`;
                    opt.disabled = true;
                    opt.style.color = '#999';
                }
                
                timeSelect.appendChild(opt);
            });
            
        } catch (error) {
            console.error('Error checking availability:', error);
            alert('Gagal mengecek ketersediaan jam');
        }
    }
    
    function resetJamDropdown() {
        timeSelect.innerHTML = '<option value="">-- Pilih Jam --</option>';
        const operationalHours = ['10:00', '11:00', '12:00', '13:00', '14:00', '15:00', '16:00', '17:00', '18:00', '19:00', '20:00', '21:00', '22:00', '23:00'];
        
        operationalHours.forEach(jam => {
            const opt = document.createElement('option');
            opt.value = jam;
            opt.textContent = jam;
            timeSelect.appendChild(opt);
        });
    }

    // ===========================
    // CALCULATE TOTAL PRICE
    // ===========================
    function calculateTotal() {
        const duration = parseInt(durationSelect.value) || 0;
        const startTime = timeSelect.value;
        
        selectedDurationElement.textContent = duration > 0 ? `${duration} jam` : '0 jam';
        selectedTimeElement.textContent = startTime || '-';
        
        if (startTime && duration > 0) {
            const [hours, minutes] = startTime.split(':').map(Number);
            let endHour = hours + duration;
            
            if (endHour >= 24) {
                endHour = endHour - 24;
                selectedEndTimeElement.textContent = `${String(endHour).padStart(2, '0')}:00 (hari berikutnya)`;
            } else {
                selectedEndTimeElement.textContent = `${String(endHour).padStart(2, '0')}:00`;
            }
        } else {
            selectedEndTimeElement.textContent = '-';
        }
        
        const total = duration * PRICE_PER_HOUR;
        totalPriceElement.textContent = `Rp ${total.toLocaleString('id-ID')}`;
    }

    // ===========================
    // EVENT LISTENERS
    // ===========================
    if (dateInput) {
        dateInput.addEventListener('change', updateAvailableTimesStudio);
    }
    
    if (timeSelect) {
        timeSelect.addEventListener('change', calculateTotal);
    }
    
    if (durationSelect) {
        durationSelect.addEventListener('change', calculateTotal);
    }

    // ===========================
    // FORM SUBMIT - SHOW QR MODAL
    // ===========================
    if (form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            
            const duration = parseInt(durationSelect.value) || 0;
            const startTime = timeSelect.value;
            const nama = document.getElementById('studio-name').value;
            const tanggal = document.getElementById('studio-date').value;
            
            if (!startTime || duration === 0) {
                alert('Mohon pilih jam mulai dan durasi booking');
                return;
            }

            const [hours] = startTime.split(':').map(Number);
            const endHour = hours + duration;
            
            // Validasi jam operasional (maksimal sampai jam 24:00)
            if (endHour > 24) {
                alert('Durasi booking melebihi jam operasional studio (sampai 24:00)');
                return;
            }

            let endTimeDisplay = selectedEndTimeElement.textContent;
            
            const dateObj = new Date(tanggal);
            const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
            const tanggalFormatted = dateObj.toLocaleDateString('id-ID', options);
            
            document.getElementById('qr-nama').textContent = nama;
            document.getElementById('qr-tanggal').textContent = tanggalFormatted;
            document.getElementById('qr-waktu').textContent = `${startTime} - ${endTimeDisplay}`;
            document.getElementById('qr-total').textContent = totalPriceElement.textContent;
            
            qrModal.classList.add('active');
        });
    }

    // ===========================
    // PAYMENT DONE - SUBMIT TO SERVER + GENERATE PDF
    // ===========================
    if (btnPaymentDone) {
        btnPaymentDone.addEventListener('click', () => {
            const formData = new FormData(form);
            
            const jamMulai = timeSelect.value;
            const duration = parseInt(durationSelect.value);
            const [hours] = jamMulai.split(':').map(Number);
            let endHour = hours + duration;
            
            if (endHour >= 24) {
                endHour = endHour - 24;
            }
            
            const jamSelesai = `${String(endHour).padStart(2, '0')}:00`;
            
            // Append jam_selesai dan total_harga
            formData.append('jam_selesai', jamSelesai);
            formData.append('total_harga', duration * PRICE_PER_HOUR);
            
            // Disable button sementara
            btnPaymentDone.disabled = true;
            btnPaymentDone.textContent = 'Memproses...';
            
            fetch('/booking-studio', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                btnPaymentDone.disabled = false;
                btnPaymentDone.textContent = 'Selesai Bayar';
                
                if (data.success) {
                    // Generate PDF Struk
                    const pdfData = {
                        jenis: 'Booking Studio',
                        nama: document.getElementById('studio-name').value,
                        nomorWa: document.getElementById('studio-phone').value,
                        tanggal: document.getElementById('qr-tanggal').textContent,
                        waktu: document.getElementById('qr-waktu').textContent,
                        totalHarga: totalPriceElement.textContent
                    };
                    generateStrukPDF(pdfData);
                    
                    alert('Booking berhasil! Struk PDF akan otomatis terdownload.');
                    qrModal.classList.remove('active');
                    form.reset();
                    calculateTotal();
                    window.scrollTo({ top: 0, behavior: 'smooth' });
                } else {
                    alert('Terjadi kesalahan: ' + (data.message || 'Silakan coba lagi'));
                }
            })
            .catch(error => {
                console.error('Error:', error);
                btnPaymentDone.disabled = false;
                btnPaymentDone.textContent = 'Selesai Bayar';
                alert('Terjadi kesalahan saat menyimpan booking');
            });
        });
    }

    // Close modal on outside click
    if (qrModal) {
        window.addEventListener('click', (e) => {
            if (e.target === qrModal) {
                qrModal.classList.remove('active');
            }
        });
    }
});




// ===========================
// BOOKING PAKET ALAT - SCRIPT (FIXED)
// ===========================

let selectedPaket = null;
let paketData = [];

document.addEventListener('DOMContentLoaded', function() {
    // Ambil data paket dari template
    const paketDataElement = document.getElementById('paket-data');
    if (paketDataElement) {
        paketData = JSON.parse(paketDataElement.textContent);
    }

    // Set minimum date
    const dateInput = document.getElementById('paket-date');
    if (dateInput) {
        const today = new Date().toISOString().split('T')[0];
        dateInput.setAttribute('min', today);
    }

    const btnSubmitPaket = document.getElementById('btn-submit-paket');

    // Pilih paket
    document.querySelectorAll('.btn-pilih-paket').forEach(btn => {
        btn.addEventListener('click', function() {
            const paketId = this.dataset.paketId;
            selectedPaket = paketData.find(p => p.id_set_alat == paketId);
            
            // Update form
            document.getElementById('selected-paket-id').value = paketId;
            document.getElementById('selected-paket-name').textContent = `- ${selectedPaket.nama_set}`;
            document.getElementById('summary-paket').textContent = selectedPaket.nama_set;
            
            // Update durasi options dengan harga
            const durasi12 = document.querySelector('#paket-durasi-select option[value="12"]');
            const durasi24 = document.querySelector('#paket-durasi-select option[value="24"]');
            durasi12.dataset.harga = selectedPaket.harga_12_jam;
            durasi24.dataset.harga = selectedPaket.harga_24_jam;
            durasi12.textContent = `12 Jam - Rp ${selectedPaket.harga_12_jam.toLocaleString('id-ID')}`;
            durasi24.textContent = `24 Jam - Rp ${selectedPaket.harga_24_jam.toLocaleString('id-ID')}`;
            
            // Enable submit button
            if (btnSubmitPaket) {
                btnSubmitPaket.disabled = false;
                btnSubmitPaket.style.opacity = '1';
            }
            
            // Scroll ke form
            document.getElementById('form-paket').scrollIntoView({ behavior: 'smooth', block: 'start' });
            
            // Highlight selected card
            document.querySelectorAll('.paket-card-large').forEach(card => {
                card.classList.remove('selected');
            });
            this.closest('.paket-card-large').classList.add('selected');
            
            // Reset jam dropdown dan trigger update
            const timeSelect = document.getElementById('paket-time');
            if (timeSelect) {
                timeSelect.innerHTML = '<option value="">-- Pilih Jam --</option>';
            }
            
            // Trigger update available times jika tanggal dan durasi sudah dipilih
            updateAvailableTimes();
        });
    });

    // Durasi change - fetch available times
    const durasiSelect = document.getElementById('paket-durasi-select');
    const timeSelect = document.getElementById('paket-time');
    
    async function updateAvailableTimes() {
        const tanggal = dateInput.value;
        const durasi = durasiSelect.value;
        const paketId = document.getElementById('selected-paket-id').value;
        
        if (!tanggal || !durasi || !paketId) {
            timeSelect.innerHTML = '<option value="">-- Pilih tanggal, durasi, dan paket --</option>';
            return;
        }
        
        // Update summary
        document.getElementById('summary-durasi').textContent = `${durasi} Jam`;
        const dateObj = new Date(tanggal);
        const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
        document.getElementById('summary-tanggal').textContent = dateObj.toLocaleDateString('id-ID', options);
        
        // Fetch available times
        try {
            const response = await fetch(`/api/check-availability-paket?tanggal=${tanggal}&durasi=${durasi}&paket_id=${paketId}`);
            const data = await response.json();
            
            timeSelect.innerHTML = '';
            
            // Generate semua jam (00:00 - 23:00)
            for (let h = 0; h < 24; h++) {
                const jam = `${String(h).padStart(2, '0')}:00`;
                const opt = document.createElement('option');
                opt.value = jam;
                
                // Cek apakah jam ini tersedia
                if (data.available_times.includes(jam)) {
                    opt.textContent = jam;
                } else {
                    opt.textContent = `${jam} (Tidak Tersedia)`;
                    opt.disabled = true;
                    opt.style.color = '#999';
                }
                
                timeSelect.appendChild(opt);
            }
            
            if (data.available_times.length === 0) {
                timeSelect.innerHTML = '<option value="">Tidak ada jam tersedia</option>';
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Gagal mengecek ketersediaan waktu');
        }
    }

    if (dateInput) dateInput.addEventListener('change', updateAvailableTimes);
    if (durasiSelect) {
        durasiSelect.addEventListener('change', function() {
            updateAvailableTimes();
            updatePrice();
        });
    }

    // Update price
    function updatePrice() {
        const durasi = durasiSelect.value;
        if (!durasi || !selectedPaket) return;
        
        const harga = durasi == '12' ? selectedPaket.harga_12_jam : selectedPaket.harga_24_jam;
        document.getElementById('total-price-paket').textContent = `Rp ${harga.toLocaleString('id-ID')}`;
    }

    // Time change - update summary dan jam selesai
    if (timeSelect) {
        timeSelect.addEventListener('change', function() {
            const jamMulai = this.value;
            const durasi = parseInt(durasiSelect.value);
            
            if (jamMulai && durasi) {
                const [hours] = jamMulai.split(':').map(Number);
                let endHour = hours + durasi;
                
                // Handle lewat tengah malam
                if (endHour >= 24) {
                    endHour -= 24;
                }
                
                const jamSelesai = `${String(endHour).padStart(2, '0')}:00`;
                
                document.getElementById('selected-jam-selesai').value = jamSelesai;
                document.getElementById('summary-waktu').textContent = `${jamMulai} - ${jamSelesai}`;
            }
        });
    }

    // Form submit - show QR modal
    const form = document.getElementById('paket-booking-form');
    const qrModal = document.getElementById('qr-modal-paket');
    
    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            if (!timeSelect.value) {
                alert('Mohon pilih jam mulai');
                return;
            }
            
            // Validasi semua field terisi
            const namaPenyewa = document.getElementById('paket-name').value;
            const nomorWa = document.getElementById('paket-phone').value;
            const tanggalSewa = document.getElementById('paket-date').value;
            const jamMulai = document.getElementById('paket-time').value;
            const durasi = document.getElementById('paket-durasi-select').value;
            const jamSelesai = document.getElementById('selected-jam-selesai').value;
            const idSetAlat = document.getElementById('selected-paket-id').value;
            
            if (!namaPenyewa || !nomorWa || !tanggalSewa || !jamMulai || !jamSelesai || !durasi || !idSetAlat) {
                alert('Mohon lengkapi semua data!');
                return;
            }
            
            // Update QR modal
            document.getElementById('qr-nama-paket').textContent = namaPenyewa;
            document.getElementById('qr-paket').textContent = selectedPaket.nama_set;
            document.getElementById('qr-tanggal-paket').textContent = document.getElementById('summary-tanggal').textContent;
            document.getElementById('qr-waktu-paket').textContent = document.getElementById('summary-waktu').textContent;
            document.getElementById('qr-total-paket').textContent = document.getElementById('total-price-paket').textContent;
            
            qrModal.classList.add('active');
        });
    }

    // Payment done - submit to server + GENERATE PDF
    const btnPaymentDone = document.getElementById('btn-payment-done-paket');
    if (btnPaymentDone) {
        btnPaymentDone.addEventListener('click', function() {
            const formData = new FormData(form);
            
            // Disable button sementara
            btnPaymentDone.disabled = true;
            btnPaymentDone.textContent = 'Memproses...';
            
            fetch('/booking-alat-paket', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                // Enable button kembali
                btnPaymentDone.disabled = false;
                btnPaymentDone.textContent = 'Selesai Bayar';
                
                if (data.success) {
                    // Generate PDF Struk
                    const pdfData = {
                        jenis: 'Booking Paket Alat',
                        nama: document.getElementById('paket-name').value,
                        nomorWa: document.getElementById('paket-phone').value,
                        tanggal: document.getElementById('qr-tanggal-paket').textContent,
                        waktu: document.getElementById('qr-waktu-paket').textContent,
                        detail: selectedPaket.nama_set,
                        totalHarga: document.getElementById('qr-total-paket').textContent
                    };
                    generateStrukPDF(pdfData);
                    
                    alert('Booking berhasil! Struk PDF akan otomatis terdownload.');
                    qrModal.classList.remove('active');
                    form.reset();
                    
                    // Reset state
                    selectedPaket = null;
                    document.getElementById('selected-paket-name').textContent = '';
                    document.getElementById('summary-paket').textContent = '-';
                    document.getElementById('summary-durasi').textContent = '-';
                    document.getElementById('summary-tanggal').textContent = '-';
                    document.getElementById('summary-waktu').textContent = '-';
                    document.getElementById('total-price-paket').textContent = 'Rp 0';
                    
                    if (btnSubmitPaket) {
                        btnSubmitPaket.disabled = true;
                        btnSubmitPaket.style.opacity = '0.5';
                    }
                    
                    // Remove highlight
                    document.querySelectorAll('.paket-card-large').forEach(card => {
                        card.classList.remove('selected');
                    });
                    
                    window.scrollTo({ top: 0, behavior: 'smooth' });
                } else {
                    alert('Terjadi kesalahan: ' + (data.message || 'Silakan coba lagi'));
                }
            })
            .catch(error => {
                console.error('Error saat fetch:', error);
                btnPaymentDone.disabled = false;
                btnPaymentDone.textContent = 'Selesai Bayar';
                alert('Terjadi kesalahan saat menyimpan booking.');
            });
        });
    }

    // Close modal on outside click
    if (qrModal) {
        window.addEventListener('click', (e) => {
            if (e.target === qrModal) {
                qrModal.classList.remove('active');
            }
        });
    }
});