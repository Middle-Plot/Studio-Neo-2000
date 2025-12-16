// ===========================
// TAB SWITCHING
// ===========================
function showTab(tabName) {
    // Hide all sections
    document.querySelectorAll('.content-section').forEach(section => {
        section.classList.remove('active');
    });
    
    // Remove active from all menu items
    document.querySelectorAll('.menu-item').forEach(item => {
        item.classList.remove('active');
    });
    
    // Show selected section
    document.getElementById(tabName).classList.add('active');
    
    // Set active menu item
    event.target.classList.add('active');
    
    // Update header
    if (tabName === 'dashboard') {
        document.getElementById('page-title').textContent = 'Dashboard Analisis';
        document.getElementById('page-subtitle').textContent = 'Statistik bulan ini';
    } else if (tabName === 'transaksi') {
        document.getElementById('page-title').textContent = 'Semua Transaksi';
        document.getElementById('page-subtitle').textContent = 'Data transaksi studio, paket, dan satuan';
    }
}

// ===========================
// LOAD STATISTICS
// ===========================
function loadStatistics() {
    fetch('/owner/api/stats')
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            return response.json();
        })
        .then(data => {
            console.log('Statistics loaded:', data);
            
            // Update cards
            document.getElementById('booking-count').textContent = data.booking_bulan_ini || 0;
            document.getElementById('transaksi-count').textContent = data.total_transaksi || 0;
            document.getElementById('paket-count').textContent = data.transaksi_paket || 0;
            document.getElementById('satuan-count').textContent = data.transaksi_satuan || 0;
            
            // Format pendapatan
            const pendapatan = new Intl.NumberFormat('id-ID', {
                style: 'currency',
                currency: 'IDR',
                minimumFractionDigits: 0
            }).format(data.total_pendapatan || 0);
            
            document.getElementById('pendapatan-total').textContent = pendapatan;
        })
        .catch(error => {
            console.error('Error loading statistics:', error);
            // Set default values on error
            document.getElementById('booking-count').textContent = '0';
            document.getElementById('transaksi-count').textContent = '0';
            document.getElementById('paket-count').textContent = '0';
            document.getElementById('satuan-count').textContent = '0';
            document.getElementById('pendapatan-total').textContent = 'Rp 0';
        });
}

// ===========================
// LOAD BOOKING STUDIO
// ===========================
function loadStudio() {
    fetch('/owner/api/booking-studio')
        .then(res => {
            if (!res.ok) throw new Error('Failed to fetch');
            return res.json();
        })
        .then(data => {
            console.log('Studio data:', data);
            fillStudioTable(data.data);
        })
        .catch(err => {
            console.error('Error loading studio:', err);
            document.getElementById('table-studio').innerHTML = 
                '<tr><td colspan="7" class="loading">Error memuat data</td></tr>';
        });
}

function fillStudioTable(data) {
    const tbody = document.getElementById('table-studio');

    if (!data || data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="loading">Tidak ada data</td></tr>';
        return;
    }

    let html = "";
    data.forEach((row, i) => {
        const tgl = new Date(row.tanggal_transaksi).toLocaleDateString("id-ID", {
            day: '2-digit',
            month: 'short',
            year: 'numeric'
        });

        const harga = new Intl.NumberFormat('id-ID', {
            style: 'currency',
            currency: 'IDR',
            minimumFractionDigits: 0
        }).format(row.total_harga || 0);

        // Status badge
        let statusBadge = '';
        if (row.status === 'Lunas') {
            statusBadge = '<span class="badge badge-lunas">✅ Lunas</span>';
        } else {
            statusBadge = '<span class="badge badge-proses">⏳ Proses</span>';
        }

        html += `
            <tr>
                <td>${i + 1}</td>
                <td>${row.nama_penyewa}</td>
                <td>${row.kontak}</td>
                <td>${tgl}</td>
                <td>${row.jam_mulai} - ${row.jam_selesai}</td>
                <td><strong>${harga}</strong></td>
                <td>${statusBadge}</td>
            </tr>
        `;
    });

    tbody.innerHTML = html;
}

// ===========================
// LOAD TRANSAKSI PAKET
// ===========================
function loadPaket() {
    fetch('/owner/api/transaksi-paket')
        .then(res => {
            if (!res.ok) throw new Error('Failed to fetch');
            return res.json();
        })
        .then(data => {
            console.log('Paket data:', data);
            fillPaketTable(data.data);
        })
        .catch(err => {
            console.error('Error loading paket:', err);
            document.getElementById('table-paket').innerHTML = 
                '<tr><td colspan="8" class="loading">Error memuat data</td></tr>';
        });
}

function fillPaketTable(data) {
    const tbody = document.getElementById('table-paket');

    if (!data || data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="8" class="loading">Tidak ada data</td></tr>';
        return;
    }

    let html = "";
    data.forEach((row, i) => {
        const tgl = new Date(row.tanggal_transaksi).toLocaleDateString("id-ID", {
            day: '2-digit',
            month: 'short',
            year: 'numeric'
        });

        const harga = new Intl.NumberFormat('id-ID', {
            style: 'currency',
            currency: 'IDR',
            minimumFractionDigits: 0
        }).format(row.total_harga || 0);

        // Status badge
        let statusBadge = '';
        if (row.status === 'Lunas') {
            statusBadge = '<span class="badge badge-lunas">✅ Lunas</span>';
        } else {
            statusBadge = '<span class="badge badge-proses">⏳ Proses</span>';
        }

        html += `
            <tr>
                <td>${i + 1}</td>
                <td>${row.nama_penyewa}</td>
                <td>${row.kontak}</td>
                <td>${tgl}</td>
                <td>${row.jam_mulai} - ${row.jam_selesai}</td>
                <td>${row.detail}</td>
                <td><strong>${harga}</strong></td>
                <td>${statusBadge}</td>
            </tr>
        `;
    });

    tbody.innerHTML = html;
}

// ===========================
// LOAD TRANSAKSI SATUAN
// ===========================
function loadSatuan() {
    fetch('/owner/api/transaksi-satuan')
        .then(res => {
            if (!res.ok) throw new Error('Failed to fetch');
            return res.json();
        })
        .then(data => {
            console.log('Satuan data:', data);
            fillSatuanTable(data.data);
        })
        .catch(err => {
            console.error('Error loading satuan:', err);
            document.getElementById('table-satuan').innerHTML = 
                '<tr><td colspan="8" class="loading">Error memuat data</td></tr>';
        });
}

function fillSatuanTable(data) {
    const tbody = document.getElementById('table-satuan');

    if (!data || data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="8" class="loading">Tidak ada data</td></tr>';
        return;
    }

    let html = "";
    data.forEach((row, i) => {
        const tgl = new Date(row.tanggal_transaksi).toLocaleDateString("id-ID", {
            day: '2-digit',
            month: 'short',
            year: 'numeric'
        });

        const harga = new Intl.NumberFormat('id-ID', {
            style: 'currency',
            currency: 'IDR',
            minimumFractionDigits: 0
        }).format(row.total_harga || 0);

        // Status badge
        let statusBadge = '';
        if (row.status === 'Lunas') {
            statusBadge = '<span class="badge badge-lunas">✅ Lunas</span>';
        } else {
            statusBadge = '<span class="badge badge-proses">⏳ Proses</span>';
        }

        html += `
            <tr>
                <td>${i + 1}</td>
                <td>${row.nama_penyewa}</td>
                <td>${row.kontak}</td>
                <td>${tgl}</td>
                <td>${row.jam_mulai}</td>
                <td>${row.detail}</td>
                <td><strong>${harga}</strong></td>
                <td>${statusBadge}</td>
            </tr>
        `;
    });

    tbody.innerHTML = html;
}


// ===========================
// FORECASTING ALAT SATUAN
// ===========================
function loadForecastAlatSatuan() {
    const alphaInput = document.getElementById('alpha-input');
    const tbody = document.getElementById('forecast-table-body');
    const alphaLabel = document.getElementById('forecast-alpha');
    const mseLabel = document.getElementById('forecast-mse');
    const nextLabel = document.getElementById('forecast-next');

    if (!alphaInput || !tbody) return;

    let alpha = parseFloat(alphaInput.value || '0.5');
    if (isNaN(alpha)) alpha = 0.5;
    if (alpha <= 0) alpha = 0.1;
    if (alpha >= 1) alpha = 0.9;
    alphaInput.value = alpha.toFixed(1);

    // tampilkan sementara loading
    tbody.innerHTML = `
        <tr>
            <td colspan="3" class="loading">Memuat data forecasting...</td>
        </tr>
    `;

    fetch(`/owner/api/forecast-alat-satuan?alpha=${alpha}`)
        .then(res => res.json())
        .then(data => {
            if (alphaLabel) alphaLabel.textContent = data.alpha.toFixed(2);

            if (!data.success) {
                if (mseLabel) mseLabel.textContent = '-';
                if (nextLabel) nextLabel.textContent = '-';
                tbody.innerHTML = `
                    <tr>
                        <td colspan="3" class="loading">
                            ${data.message || 'Data belum cukup untuk forecasting'}
                        </td>
                    </tr>
                `;
                return;
            }

            if (mseLabel && data.mse !== null) {
                mseLabel.textContent = data.mse.toFixed(2);
            } else if (mseLabel) {
                mseLabel.textContent = '-';
            }

            if (nextLabel && data.next_forecast !== null) {
                nextLabel.textContent = data.next_forecast.toFixed(2);
            }

            tbody.innerHTML = '';

            data.labels.forEach((bulan, idx) => {
                const tr = document.createElement('tr');
                const actual = data.actual[idx];
                const fitted = data.fitted[idx];

                tr.innerHTML = `
                    <td>${bulan}</td>
                    <td>${actual}</td>
                    <td>${fitted !== null ? fitted.toFixed(2) : '-'}</td>
                `;
                tbody.appendChild(tr);
            });
        })
        .catch(err => {
            console.error('Error forecast:', err);
            tbody.innerHTML = `
                <tr>
                    <td colspan="3" class="loading">Gagal memuat data forecasting</td>
                </tr>
            `;
        });
}


// ===========================
// INIT ON PAGE LOAD
// ===========================
document.addEventListener('DOMContentLoaded', function() {
    // Load statistics for dashboard
    loadStatistics();
    
    // Load transaksi data
    loadTransaksi();

    // Load awal forecasting alat satuan
    loadForecastAlatSatuan();

    // Event untuk tombol & input alpha
    const btnForecast = document.getElementById('btn-forecast');
    const alphaInput = document.getElementById('alpha-input');

    if (btnForecast) {
        btnForecast.addEventListener('click', function() {
            loadForecastAlatSatuan();
        });
    }

    if (alphaInput) {
        alphaInput.addEventListener('change', function() {
            loadForecastAlatSatuan();
        });
    }
    
    // Refresh statistics every 30 seconds
    setInterval(loadStatistics, 30000);
    
    // Refresh transaksi every 60 seconds
    setInterval(loadTransaksi, 60000);
});
