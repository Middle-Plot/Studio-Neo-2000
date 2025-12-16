-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Waktu pembuatan: 13 Des 2025 pada 17.42
-- Versi server: 10.4.32-MariaDB
-- Versi PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `neo_music`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `alat_satuan`
--

CREATE TABLE `alat_satuan` (
  `id_alat` varchar(10) NOT NULL,
  `nama_alat` varchar(100) NOT NULL,
  `kategori` varchar(50) NOT NULL,
  `jenis_alat` varchar(50) NOT NULL,
  `harga_sewa_12jam` int(11) NOT NULL,
  `harga_sewa_24jam` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `alat_satuan`
--

INSERT INTO `alat_satuan` (`id_alat`, `nama_alat`, `kategori`, `jenis_alat`, `harga_sewa_12jam`, `harga_sewa_24jam`) VALUES
('', 'Gitar ELektrik Jenis Baru', 'Gitar', 'Gitar', 60000, 80000),
('AM01', 'Marshall JCM 900 Head Custom', 'Ampli', 'gitar', 150000, 210000),
('AM02', 'Mesa Boogie Custom', 'Ampli', 'gitar', 150000, 210000),
('AM03', 'Marshall MG 100FX', 'Ampli', 'gitar', 170000, 240000),
('AM04', 'Marshall MG 100HDFX', 'Ampli', 'gitar', 170000, 240000),
('AM05', 'Marshall AVT50H', 'Ampli', 'gitar', 180000, 250000),
('AM06', 'Marshall AVT150H', 'Ampli', 'gitar', 200000, 280000),
('AM07', 'Laney Tabung', 'Ampli', 'gitar', 170000, 240000),
('AM08', 'Ibanez Tone Blaster 100', 'Ampli', 'gitar', 150000, 210000),
('AM09', 'Roland Cube 30X', 'Ampli', 'gitar', 100000, 140000),
('AM10', 'Gallien Krueger Backline 350', 'Ampli', 'bass', 170000, 240000),
('AM11', 'Trace Elioth', 'Ampli', 'bass', 150000, 210000),
('AM12', 'Kevin Studio Bass 100', 'Ampli', 'bass', 120000, 170000),
('AM13', 'Roland KC 350', 'Ampli', 'keyboard', 130000, 180000),
('AM14', 'Roland KC 350 (Unit Kedua)', 'Ampli', 'keyboard', 130000, 180000),
('BS01', 'Squire Jazz Bass California China', 'Bass', 'bass', 70000, 95000),
('BS02', 'Fender Jazz Bass', 'Bass', 'bass', 60000, 80000),
('BS03', 'Sehecter Omen Extreme 4 Aktif', 'Bass', 'bass', 75000, 105000),
('BS04', 'Musicman', 'Bass', 'bass', 80000, 110000),
('BS05', 'Yamaha TRBX174 Indonesia', 'Bass', 'bass', 60000, 80000),
('BS06', 'Sehecter Deluxe 5 Aktif', 'Bass', 'bass', 85000, 120000),
('BS07', 'Maison Korea 5S', 'Bass', 'bass', 85000, 120000),
('BS08', 'Cort B5 Korea', 'Bass', 'bass', 85000, 120000),
('BS09', 'Cort Akustik', 'Bass', 'bass', 80000, 110000),
('DR01', 'Yamaha Stage Custom', 'Drum', 'drum', 350000, 490000),
('DR02', 'Sonor Smart Force', 'Drum', 'drum', 300000, 420000),
('DR03', 'Tama Rockstar', 'Drum', 'drum', 300000, 420000),
('DR04', 'Tama Campur', 'Drum', 'drum', 250000, 350000),
('DR05', 'Yamaha DTX Elektrik', 'Drum', 'drum', 250000, 350000),
('FX01', 'ALV Booster', 'Efek', 'gitar', 20000, 30000),
('FX02', 'ALV Tremolo', 'Efek', 'gitar', 20000, 30000),
('FX03', 'Tom’sline GT EQ', 'Efek', 'gitar', 20000, 30000),
('FX04', 'Boss Metalzone MT-2', 'Efek', 'gitar', 25000, 35000),
('FX05', 'Boss Metalzone MT-2', 'Efek', 'gitar', 25000, 35000),
('FX06', 'Boss Metalzone MT-2', 'Efek', 'gitar', 25000, 35000),
('FX07', 'Boss Overdrive', 'Efek', 'gitar', 25000, 35000),
('FX08', 'Boss Digital Delay DD-2', 'Efek', 'gitar', 25000, 35000),
('FX09', 'Boss Flanger BF-2', 'Efek', 'gitar', 25000, 35000),
('FX10', 'Zoom Digital GFX-4', 'Efek', 'gitar', 70000, 90000),
('FX11', 'Behringer TO100', 'Efek', 'gitar', 25000, 35000),
('FX12', 'Behringer DR600', 'Efek', 'gitar', 25000, 35000),
('FX13', 'Behringer NR300', 'Efek', 'gitar', 25000, 35000),
('FX14', 'Behringer Equalizer', 'Efek', 'gitar', 25000, 35000),
('FX15', 'Behringer Tuner', 'Efek', 'gitar', 25000, 35000),
('FX16', 'Zoom B2', 'Efek', 'bass', 50000, 70000),
('GT01', 'Fender Telecaster Semi Holo', 'Gitar', 'gitar', 50000, 70000),
('GT02', 'Rockwell RLP22 Lespaul', 'Gitar', 'gitar', 55000, 75000),
('GT03', 'Ibanez Gio Merah', 'Gitar', 'gitar', 55000, 75000),
('GT04', 'Ibanez Gio Merah Seymour Duncan', 'Gitar', 'gitar', 55000, 75000),
('GT05', 'Ibanez Gio Hitam Up Down', 'Gitar', 'gitar', 60000, 80000),
('GT06', 'Epiphone Les Paul Custom Series', 'Gitar', 'gitar', 80000, 110000),
('GT07', 'Fender Jaguar', 'Gitar', 'gitar', 70000, 95000),
('GT08', 'Yamaha Pacifica', 'Gitar', 'gitar', 60000, 85000),
('GT09', 'Squire Telecaster', 'Gitar', 'gitar', 70000, 95000),
('GT10', 'Epiphone Holo', 'Gitar', 'gitar', 70000, 95000),
('GT11', 'Fender Stratocaster', 'Gitar', 'gitar', 50000, 70000),
('GT12', 'Akustik Cort', 'Gitar', 'gitar', 60000, 80000),
('GT13', 'Akustik Maison', 'Gitar', 'gitar', 65000, 90000),
('KB01', 'Yamaha PSR E343', 'Keyboard', 'keyboard', 90000, 125000),
('KB02', 'Yamaha PSR E443', 'Keyboard', 'keyboard', 120000, 170000),
('KB03', 'Yamaha PSR 2100', 'Keyboard', 'keyboard', 150000, 210000);

-- --------------------------------------------------------

--
-- Struktur dari tabel `booking_studio`
--

CREATE TABLE `booking_studio` (
  `id_booking` int(11) NOT NULL,
  `nama_penyewa` varchar(100) NOT NULL,
  `no_wa` varchar(20) NOT NULL,
  `tanggal` date NOT NULL,
  `jam_mulai` time NOT NULL,
  `jam_selesai` time NOT NULL,
  `total_harga` int(11) NOT NULL,
  `status_bayar` varchar(20) DEFAULT 'Proses'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `booking_studio`
--

INSERT INTO `booking_studio` (`id_booking`, `nama_penyewa`, `no_wa`, `tanggal`, `jam_mulai`, `jam_selesai`, `total_harga`, `status_bayar`) VALUES
(1, 'Innayah', '083812345678', '2025-12-05', '16:00:00', '18:00:00', 70000, 'Selesai'),
(2, 'Innayah', '083812345678', '2025-12-05', '19:00:00', '21:00:00', 70000, 'Selesai'),
(4, 'Rifda', '08321456987', '2025-12-10', '12:00:00', '15:00:00', 105000, 'Proses'),
(5, 'Fabi', '012457811122', '2025-12-11', '13:00:00', '15:00:00', 70000, 'Proses'),
(6, 'Hamzah', '012457811122', '2025-12-11', '13:00:00', '15:00:00', 70000, 'Selesai'),
(7, 'Innayah', '083812345678', '2025-12-25', '13:00:00', '16:00:00', 105000, 'Proses'),
(8, 'Hamzah', '012457811122', '2025-12-20', '16:00:00', '19:00:00', 105000, 'Proses'),
(9, 'Zain', '083812345678', '2025-12-20', '15:00:00', '18:00:00', 105000, 'Proses'),
(10, 'Nanda', '083812345678', '2025-12-20', '19:00:00', '22:00:00', 105000, 'Selesai'),
(11, 'Farida', '012457811122', '2025-12-20', '10:00:00', '12:00:00', 70000, 'Proses'),
(12, 'Rifda', '083812345678', '2025-12-15', '13:00:00', '16:00:00', 105000, 'Proses'),
(13, 'Sofia', '083812345678', '2025-12-26', '16:00:00', '18:00:00', 70000, 'Proses'),
(14, 'Lutfia', '083812345678', '2025-12-20', '12:00:00', '14:00:00', 70000, 'Proses'),
(15, 'Hamzah', '012457811122', '2025-12-11', '13:00:00', '15:00:00', 70000, 'Selesai');

-- --------------------------------------------------------

--
-- Struktur dari tabel `pelanggan`
--

CREATE TABLE `pelanggan` (
  `id_pelanggan` int(11) NOT NULL,
  `nama_pelanggan` varchar(100) NOT NULL,
  `nomor_wa` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Struktur dari tabel `pengguna`
--

CREATE TABLE `pengguna` (
  `id_pengguna` int(5) NOT NULL,
  `username` varchar(10) NOT NULL,
  `password` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `pengguna`
--

INSERT INTO `pengguna` (`id_pengguna`, `username`, `password`) VALUES
(1, 'admin321', 'admin321'),
(2, 'owner321', 'owner321');

-- --------------------------------------------------------

--
-- Struktur dari tabel `set_alat`
--

CREATE TABLE `set_alat` (
  `id_set_alat` int(11) NOT NULL,
  `nama_set` varchar(100) NOT NULL,
  `harga_12_jam` int(11) NOT NULL,
  `harga_24_jam` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `set_alat`
--

INSERT INTO `set_alat` (`id_set_alat`, `nama_set`, `harga_12_jam`, `harga_24_jam`) VALUES
(1, 'Paket 1', 450000, 700000),
(2, 'Paket 2', 550000, 900000),
(3, 'Paket 3', 700000, 1200000);

-- --------------------------------------------------------

--
-- Struktur dari tabel `transaksi_alat_satuan`
--

CREATE TABLE `transaksi_alat_satuan` (
  `id_transaksi_satuan` int(11) NOT NULL,
  `id_alat` varchar(10) NOT NULL,
  `nama_penyewa` varchar(100) NOT NULL,
  `tanggal_sewa` date NOT NULL,
  `jam_mulai` time NOT NULL,
  `durasi` enum('12','24') NOT NULL,
  `jam_selesai` time NOT NULL,
  `harga` int(11) NOT NULL,
  `nomor_wa` varchar(20) NOT NULL,
  `alamat` varchar(100) NOT NULL,
  `status` enum('Booked','Selesai','Batal') DEFAULT 'Booked',
  `catatan` text DEFAULT NULL,
  `status_bayar` varchar(20) NOT NULL DEFAULT 'Proses'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `transaksi_alat_satuan`
--

INSERT INTO `transaksi_alat_satuan` (`id_transaksi_satuan`, `id_alat`, `nama_penyewa`, `tanggal_sewa`, `jam_mulai`, `durasi`, `jam_selesai`, `harga`, `nomor_wa`, `alamat`, `status`, `catatan`, `status_bayar`) VALUES
(1, 'DR03', 'Lutfia', '2025-12-10', '10:00:00', '24', '00:00:00', 420000, '083812345678', 'Jalan-Jalan', 'Selesai', NULL, 'Selesai'),
(2, 'DR04', 'Sofia', '2025-12-10', '10:00:00', '24', '00:00:00', 350000, '083812345678', 'Jalan', 'Selesai', NULL, 'Selesai'),
(3, 'DR03', 'Zain', '2025-12-10', '10:00:00', '24', '00:00:00', 420000, '083812345678', 'Jalan-Jalan', 'Selesai', NULL, 'Proses'),
(4, 'GT13', 'Rifda', '2025-12-17', '13:00:00', '24', '00:00:00', 90000, '083812345678', 'Jalan-jalan', 'Booked', NULL, 'Selesai'),
(5, 'DR04', 'Nanda', '2025-12-10', '10:00:00', '24', '00:00:00', 350000, '08123789456', 'Jalan gang depan', 'Selesai', NULL, 'Selesai'),
(6, 'DR04', 'Nanda', '2025-12-10', '10:00:00', '24', '00:00:00', 350000, '08123789456', 'Jalan gang depan', 'Selesai', NULL, 'Proses'),
(7, 'DR03', 'Nanda', '2025-12-10', '10:00:00', '24', '00:00:00', 420000, '083812345678', 'Jalan gang depan', 'Selesai', NULL, 'Selesai'),
(80, 'AM01', 'Andi Pratama', '2025-10-01', '10:00:00', '', '22:00:00', 150000, '081234567801', 'Jl. Melati No. 1', 'Selesai', '', 'Selesai'),
(81, 'GT01', 'Andi Pratama', '2025-10-01', '10:00:00', '', '22:00:00', 60000, '081234567801', 'Jl. Melati No. 1', 'Selesai', '', 'Selesai'),
(82, 'DR01', 'Andi Pratama', '2025-10-01', '10:00:00', '', '22:00:00', 300000, '081234567801', 'Jl. Melati No. 1', 'Selesai', '', 'Selesai'),
(83, 'AM02', 'Budi Santoso', '2025-10-02', '12:00:00', '', '00:00:00', 150000, '081234567802', 'Jl. Mawar No. 2', 'Selesai', '', 'Selesai'),
(84, 'GT02', 'Budi Santoso', '2025-10-02', '12:00:00', '', '00:00:00', 65000, '081234567802', 'Jl. Mawar No. 2', 'Selesai', '', 'Selesai'),
(85, 'BS01', 'Budi Santoso', '2025-10-02', '12:00:00', '', '00:00:00', 75000, '081234567802', 'Jl. Mawar No. 2', 'Selesai', '', 'Selesai'),
(86, 'AM03', 'Citra Lestari', '2025-10-03', '14:00:00', '', '02:00:00', 170000, '081234567803', 'Jl. Anggrek No. 3', 'Selesai', '', 'Selesai'),
(87, 'GT03', 'Citra Lestari', '2025-10-03', '14:00:00', '', '02:00:00', 65000, '081234567803', 'Jl. Anggrek No. 3', 'Selesai', '', 'Selesai'),
(88, 'FX01', 'Citra Lestari', '2025-10-03', '14:00:00', '', '02:00:00', 40000, '081234567803', 'Jl. Anggrek No. 3', 'Selesai', '', 'Selesai'),
(89, 'AM04', 'Dedi Firmansyah', '2025-10-04', '16:00:00', '', '04:00:00', 170000, '081234567804', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(90, 'GT04', 'Dedi Firmansyah', '2025-10-04', '16:00:00', '', '04:00:00', 70000, '081234567804', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(91, 'DR02', 'Dedi Firmansyah', '2025-10-04', '16:00:00', '', '04:00:00', 300000, '081234567804', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(92, 'AM05', 'Eka Putra', '2025-10-05', '09:00:00', '', '21:00:00', 180000, '081234567805', 'Jl. Dahlia No. 5', 'Selesai', '', 'Selesai'),
(93, 'GT05', 'Eka Putra', '2025-10-05', '09:00:00', '', '21:00:00', 65000, '081234567805', 'Jl. Dahlia No. 5', 'Selesai', '', 'Selesai'),
(94, 'BS02', 'Eka Putra', '2025-10-05', '09:00:00', '', '21:00:00', 80000, '081234567805', 'Jl. Dahlia No. 5', 'Selesai', '', 'Selesai'),
(95, 'AM06', 'Fani Wulandari', '2025-10-06', '11:00:00', '', '23:00:00', 200000, '081234567806', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(96, 'GT06', 'Fani Wulandari', '2025-10-06', '11:00:00', '', '23:00:00', 70000, '081234567806', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(97, 'FX02', 'Fani Wulandari', '2025-10-06', '11:00:00', '', '23:00:00', 45000, '081234567806', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(98, 'AM07', 'Galih Saputra', '2025-10-07', '13:00:00', '', '01:00:00', 170000, '081234567807', 'Jl. Cemara No. 7', 'Selesai', '', 'Selesai'),
(99, 'GT07', 'Galih Saputra', '2025-10-07', '13:00:00', '', '01:00:00', 70000, '081234567807', 'Jl. Cemara No. 7', 'Selesai', '', 'Selesai'),
(100, 'DR03', 'Galih Saputra', '2025-10-07', '13:00:00', '', '01:00:00', 300000, '081234567807', 'Jl. Cemara No. 7', 'Selesai', '', 'Selesai'),
(101, 'AM08', 'Hana Kurnia', '2025-10-08', '15:00:00', '', '03:00:00', 150000, '081234567808', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(102, 'GT08', 'Hana Kurnia', '2025-10-08', '15:00:00', '', '03:00:00', 65000, '081234567808', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(103, 'BS03', 'Hana Kurnia', '2025-10-08', '15:00:00', '', '03:00:00', 80000, '081234567808', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(104, 'AM09', 'Indra Maulana', '2025-10-09', '10:00:00', '', '22:00:00', 100000, '081234567809', 'Jl. Kamboja No. 9', 'Selesai', '', 'Selesai'),
(105, 'GT09', 'Indra Maulana', '2025-10-09', '10:00:00', '', '22:00:00', 60000, '081234567809', 'Jl. Kamboja No. 9', 'Selesai', '', 'Selesai'),
(106, 'FX03', 'Indra Maulana', '2025-10-09', '10:00:00', '', '22:00:00', 40000, '081234567809', 'Jl. Kamboja No. 9', 'Selesai', '', 'Selesai'),
(107, 'AM10', 'Joko Widodo', '2025-10-10', '12:00:00', '', '00:00:00', 170000, '081234567810', 'Jl. Nusa Indah No. 10', 'Selesai', '', 'Selesai'),
(108, 'GT10', 'Joko Widodo', '2025-10-10', '12:00:00', '', '00:00:00', 70000, '081234567810', 'Jl. Nusa Indah No. 10', 'Selesai', '', 'Selesai'),
(109, 'DR04', 'Joko Widodo', '2025-10-10', '12:00:00', '', '00:00:00', 300000, '081234567810', 'Jl. Nusa Indah No. 10', 'Selesai', '', 'Selesai'),
(110, 'AM11', 'Kiki Amalia', '2025-10-11', '14:00:00', '', '02:00:00', 150000, '081234567811', 'Jl. Cempaka No. 11', 'Selesai', '', 'Selesai'),
(111, 'GT11', 'Kiki Amalia', '2025-10-11', '14:00:00', '', '02:00:00', 65000, '081234567811', 'Jl. Cempaka No. 11', 'Selesai', '', 'Selesai'),
(112, 'BS04', 'Kiki Amalia', '2025-10-11', '14:00:00', '', '02:00:00', 80000, '081234567811', 'Jl. Cempaka No. 11', 'Selesai', '', 'Selesai'),
(113, 'AM01', 'Andi Pratama', '2025-10-01', '10:00:00', '12', '22:00:00', 150000, '081234567801', 'Jl. Melati No. 1', 'Selesai', '', 'Selesai'),
(114, 'GT01', 'Andi Pratama', '2025-10-01', '10:00:00', '12', '22:00:00', 60000, '081234567801', 'Jl. Melati No. 1', 'Selesai', '', 'Selesai'),
(115, 'DR01', 'Andi Pratama', '2025-10-01', '10:00:00', '12', '22:00:00', 350000, '081234567801', 'Jl. Melati No. 1', 'Selesai', '', 'Selesai'),
(116, 'BS01', 'Budi Santoso', '2025-10-02', '14:00:00', '12', '02:00:00', 70000, '081234567802', 'Jl. Mawar No. 2', 'Selesai', '', 'Selesai'),
(117, 'FX01', 'Budi Santoso', '2025-10-02', '14:00:00', '12', '02:00:00', 20000, '081234567802', 'Jl. Mawar No. 2', 'Selesai', '', 'Selesai'),
(118, 'GT02', 'Citra Lestari', '2025-10-03', '09:00:00', '24', '09:00:00', 65000, '081234567803', 'Jl. Anggrek No. 3', 'Selesai', '', 'Selesai'),
(119, 'AM02', 'Dedi Firmansyah', '2025-10-04', '16:00:00', '12', '04:00:00', 150000, '081234567804', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(120, 'DR02', 'Dedi Firmansyah', '2025-10-04', '16:00:00', '12', '04:00:00', 300000, '081234567804', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(121, 'FX02', 'Dedi Firmansyah', '2025-10-04', '16:00:00', '12', '04:00:00', 25000, '081234567804', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(122, 'KB01', 'Eka Putra', '2025-10-05', '11:00:00', '12', '23:00:00', 90000, '081234567805', 'Jl. Dahlia No. 5', 'Selesai', '', 'Selesai'),
(123, 'GT03', 'Eka Putra', '2025-10-05', '11:00:00', '12', '23:00:00', 65000, '081234567805', 'Jl. Dahlia No. 5', 'Selesai', '', 'Selesai'),
(124, 'AM03', 'Fani Wulandari', '2025-10-06', '13:00:00', '12', '01:00:00', 170000, '081234567806', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(125, 'BS02', 'Fani Wulandari', '2025-10-06', '13:00:00', '12', '01:00:00', 60000, '081234567806', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(126, 'FX03', 'Fani Wulandari', '2025-10-06', '13:00:00', '12', '01:00:00', 20000, '081234567806', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(127, 'DR03', 'Galih Saputra', '2025-10-07', '10:00:00', '12', '22:00:00', 300000, '081234567807', 'Jl. Cemara No. 7', 'Selesai', '', 'Selesai'),
(128, 'AM04', 'Hana Kurnia', '2025-10-08', '15:00:00', '12', '03:00:00', 170000, '081234567808', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(129, 'GT04', 'Hana Kurnia', '2025-10-08', '15:00:00', '12', '03:00:00', 70000, '081234567808', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(130, 'FX04', 'Hana Kurnia', '2025-10-08', '15:00:00', '12', '03:00:00', 25000, '081234567808', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(131, 'BS03', 'Indra Maulana', '2025-10-09', '09:00:00', '24', '09:00:00', 75000, '081234567809', 'Jl. Kamboja No. 9', 'Selesai', '', 'Selesai'),
(132, 'FX05', 'Indra Maulana', '2025-10-09', '09:00:00', '24', '09:00:00', 25000, '081234567809', 'Jl. Kamboja No. 9', 'Selesai', '', 'Selesai'),
(133, 'AM05', 'Joko Widodo', '2025-10-10', '12:00:00', '12', '00:00:00', 180000, '081234567810', 'Jl. Nusa Indah No. 10', 'Selesai', '', 'Selesai'),
(134, 'GT05', 'Joko Widodo', '2025-10-10', '12:00:00', '12', '00:00:00', 65000, '081234567810', 'Jl. Nusa Indah No. 10', 'Selesai', '', 'Selesai'),
(135, 'DR04', 'Joko Widodo', '2025-10-10', '12:00:00', '12', '00:00:00', 250000, '081234567810', 'Jl. Nusa Indah No. 10', 'Selesai', '', 'Selesai'),
(136, 'KB02', 'Kiki Amalia', '2025-10-11', '14:00:00', '12', '02:00:00', 120000, '081234567811', 'Jl. Cempaka No. 11', 'Selesai', '', 'Selesai'),
(137, 'GT06', 'Lukman Hakim', '2025-10-12', '10:00:00', '12', '22:00:00', 65000, '081234567812', 'Jl. Anyelir No. 12', 'Selesai', '', 'Selesai'),
(138, 'FX06', 'Lukman Hakim', '2025-10-12', '10:00:00', '12', '22:00:00', 25000, '081234567812', 'Jl. Anyelir No. 12', 'Selesai', '', 'Selesai'),
(139, 'BS04', 'Lukman Hakim', '2025-10-12', '10:00:00', '12', '22:00:00', 80000, '081234567812', 'Jl. Anyelir No. 12', 'Selesai', '', 'Selesai'),
(140, 'AM06', 'Mega Sari', '2025-10-13', '13:00:00', '12', '01:00:00', 200000, '081234567813', 'Jl. Melati No. 1', 'Selesai', '', 'Selesai'),
(141, 'DR05', 'Mega Sari', '2025-10-13', '13:00:00', '12', '01:00:00', 300000, '081234567813', 'Jl. Melati No. 1', 'Selesai', '', 'Selesai'),
(142, 'GT07', 'Nanda Putri', '2025-10-14', '15:00:00', '12', '03:00:00', 70000, '081234567814', 'Jl. Mawar No. 2', 'Selesai', '', 'Selesai'),
(143, 'FX07', 'Nanda Putri', '2025-10-14', '15:00:00', '12', '03:00:00', 25000, '081234567814', 'Jl. Mawar No. 2', 'Selesai', '', 'Selesai'),
(144, 'KB03', 'Oki Prabowo', '2025-10-15', '09:00:00', '24', '09:00:00', 130000, '081234567815', 'Jl. Anggrek No. 3', 'Selesai', '', 'Selesai'),
(145, 'BS05', 'Oki Prabowo', '2025-10-15', '09:00:00', '24', '09:00:00', 60000, '081234567815', 'Jl. Anggrek No. 3', 'Selesai', '', 'Selesai'),
(146, 'AM07', 'Putri Ayu', '2025-11-01', '10:00:00', '12', '22:00:00', 170000, '081234567816', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(147, 'GT08', 'Putri Ayu', '2025-11-01', '10:00:00', '12', '22:00:00', 65000, '081234567816', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(148, 'FX08', 'Putri Ayu', '2025-11-01', '10:00:00', '12', '22:00:00', 25000, '081234567816', 'Jl. Kenanga No. 4', 'Selesai', '', 'Selesai'),
(149, 'BS06', 'Qori Ramadhan', '2025-11-02', '12:00:00', '12', '00:00:00', 85000, '081234567817', 'Jl. Dahlia No. 5', 'Selesai', '', 'Selesai'),
(150, 'FX09', 'Qori Ramadhan', '2025-11-02', '12:00:00', '12', '00:00:00', 25000, '081234567817', 'Jl. Dahlia No. 5', 'Selesai', '', 'Selesai'),
(151, 'AM08', 'Rina Marlina', '2025-11-03', '14:00:00', '12', '02:00:00', 150000, '081234567818', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(152, 'GT09', 'Rina Marlina', '2025-11-03', '14:00:00', '12', '02:00:00', 60000, '081234567818', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(153, 'DR02', 'Rina Marlina', '2025-11-03', '14:00:00', '12', '02:00:00', 300000, '081234567818', 'Jl. Flamboyan No. 6', 'Selesai', '', 'Selesai'),
(154, 'KB01', 'Surya Pratama', '2025-11-04', '09:00:00', '24', '09:00:00', 90000, '081234567819', 'Jl. Cemara No. 7', 'Selesai', '', 'Selesai'),
(155, 'GT10', 'Surya Pratama', '2025-11-04', '09:00:00', '24', '09:00:00', 70000, '081234567819', 'Jl. Cemara No. 7', 'Selesai', '', 'Selesai'),
(156, 'AM09', 'Tia Anggraini', '2025-11-05', '11:00:00', '12', '23:00:00', 100000, '081234567820', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(157, 'GT11', 'Tia Anggraini', '2025-11-05', '11:00:00', '12', '23:00:00', 65000, '081234567820', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(158, 'FX10', 'Tia Anggraini', '2025-11-05', '11:00:00', '12', '23:00:00', 70000, '081234567820', 'Jl. Teratai No. 8', 'Selesai', '', 'Selesai'),
(159, 'BS07', 'Umar Faruq', '2025-11-06', '13:00:00', '12', '01:00:00', 85000, '081234567821', 'Jl. Kamboja No. 9', 'Selesai', '', 'Selesai'),
(160, 'GT12', 'Umar Faruq', '2025-11-06', '13:00:00', '12', '01:00:00', 65000, '081234567821', 'Jl. Kamboja No. 9', 'Selesai', '', 'Selesai'),
(161, 'FX11', 'Umar Faruq', '2025-11-06', '13:00:00', '12', '01:00:00', 25000, '081234567821', 'Jl. Kamboja No. 9', 'Selesai', '', 'Selesai'),
(162, 'KB02', 'Vina Lestari', '2025-11-07', '10:00:00', '12', '22:00:00', 120000, '081234567822', 'Jl. Nusa Indah No. 10', 'Selesai', '', 'Selesai'),
(163, 'FX12', 'Vina Lestari', '2025-11-07', '10:00:00', '12', '22:00:00', 25000, '081234567822', 'Jl. Nusa Indah No. 10', 'Selesai', '', 'Selesai'),
(164, 'AM10', 'Wahyu Hidayat', '2025-11-08', '15:00:00', '12', '03:00:00', 170000, '081234567823', 'Jl. Cempaka No. 11', 'Selesai', '', 'Selesai'),
(165, 'GT13', 'Wahyu Hidayat', '2025-11-08', '15:00:00', '12', '03:00:00', 70000, '081234567823', 'Jl. Cempaka No. 11', 'Selesai', '', 'Selesai'),
(166, 'BS08', 'Wahyu Hidayat', '2025-11-08', '15:00:00', '12', '03:00:00', 85000, '081234567823', 'Jl. Cempaka No. 11', 'Selesai', '', 'Selesai'),
(167, 'KB03', 'Yuni Kartika', '2025-11-09', '09:00:00', '24', '09:00:00', 130000, '081234567824', 'Jl. Anyelir No. 12', 'Selesai', '', 'Selesai'),
(168, 'FX13', 'Yuni Kartika', '2025-11-09', '09:00:00', '24', '09:00:00', 25000, '081234567824', 'Jl. Anyelir No. 12', 'Selesai', '', 'Selesai'),
(169, 'DR03', 'Zaki Firmansyah', '2025-11-10', '12:00:00', '12', '00:00:00', 300000, '081234567825', 'Jl. Kenanga No. 13', 'Selesai', '', 'Selesai'),
(170, 'GT03', 'Zaki Firmansyah', '2025-11-10', '12:00:00', '12', '00:00:00', 65000, '081234567825', 'Jl. Kenanga No. 13', 'Selesai', '', 'Selesai'),
(171, 'FX14', 'Zaki Firmansyah', '2025-11-10', '12:00:00', '12', '00:00:00', 25000, '081234567825', 'Jl. Kenanga No. 13', 'Selesai', '', 'Selesai'),
(172, 'BS09', 'Agus Saputra', '2025-11-11', '11:00:00', '12', '23:00:00', 80000, '081234567826', 'Jl. Mawar No. 14', 'Selesai', '', 'Selesai'),
(173, 'FX15', 'Agus Saputra', '2025-11-11', '11:00:00', '12', '23:00:00', 25000, '081234567826', 'Jl. Mawar No. 14', 'Selesai', '', 'Selesai'),
(174, 'AM11', 'Bella Anjani', '2025-11-12', '13:00:00', '12', '01:00:00', 150000, '081234567827', 'Jl. Melati No. 15', 'Selesai', '', 'Selesai'),
(175, 'FX16', 'Bella Anjani', '2025-11-12', '13:00:00', '12', '01:00:00', 50000, '081234567827', 'Jl. Melati No. 15', 'Selesai', '', 'Selesai'),
(176, 'BS04', 'Arsya', '2025-12-17', '08:00:00', '12', '00:00:00', 80000, '083812345678', 'Jalan adalah pokoknya', 'Booked', NULL, 'Proses'),
(177, 'BS04', 'Rifda', '2025-12-17', '20:00:00', '12', '00:00:00', 80000, '083812345678', 'Jalan Sapen', 'Booked', NULL, 'Proses'),
(178, 'DR04', 'Rifda', '2025-12-17', '20:00:00', '12', '00:00:00', 250000, '083812345678', 'Jalan Sapen', 'Booked', NULL, 'Proses'),
(179, 'GT07', 'Farah', '2025-12-20', '06:00:00', '12', '00:00:00', 70000, '08123789456', 'Jalan Sapen', 'Booked', NULL, 'Proses'),
(180, 'KB01', 'Farah', '2025-12-20', '06:00:00', '12', '00:00:00', 90000, '08123789456', 'Jalan Sapen', 'Booked', NULL, 'Proses'),
(181, 'GT07', 'Fabi', '2025-12-20', '18:00:00', '24', '00:00:00', 95000, '08123789456', 'Jalan Perempatan', 'Booked', NULL, 'Proses');

-- --------------------------------------------------------

--
-- Struktur dari tabel `transaksi_set_alat`
--

CREATE TABLE `transaksi_set_alat` (
  `id_transaksi_set` int(11) NOT NULL,
  `id_set_alat` int(11) NOT NULL,
  `tanggal_sewa` date NOT NULL,
  `jam_mulai` time NOT NULL,
  `jam_selesai` time NOT NULL,
  `durasi` enum('12','24') NOT NULL,
  `status` enum('Booked','Available') DEFAULT 'Booked',
  `nama_penyewa` varchar(100) NOT NULL,
  `nomor_wa` varchar(20) NOT NULL,
  `status_bayar` varchar(20) NOT NULL DEFAULT 'Proses'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `transaksi_set_alat`
--

INSERT INTO `transaksi_set_alat` (`id_transaksi_set`, `id_set_alat`, `tanggal_sewa`, `jam_mulai`, `jam_selesai`, `durasi`, `status`, `nama_penyewa`, `nomor_wa`, `status_bayar`) VALUES
(1, 3, '2025-12-03', '17:00:00', '29:00:00', '12', '', 'Innayah', '083812345678', 'Selesai'),
(2, 1, '2025-12-10', '18:00:00', '30:00:00', '12', '', 'Hamzah', '08123789456', 'Selesai'),
(3, 3, '2025-12-10', '06:00:00', '30:00:00', '24', '', 'Lutfia', '083812345678', 'Selesai'),
(4, 1, '2025-12-16', '08:00:00', '20:00:00', '12', 'Booked', 'Sofia', '083812345678', 'Proses'),
(5, 1, '2025-12-15', '08:00:00', '08:00:00', '24', 'Booked', 'Nanda', '08123789456', 'Proses'),
(6, 2, '2025-12-16', '09:00:00', '21:00:00', '12', 'Booked', 'Hamzah', '08123789456', 'Proses'),
(7, 1, '2025-12-20', '08:00:00', '20:00:00', '12', 'Booked', 'Zain', '083812345678', 'Selesai'),
(8, 3, '2025-12-20', '06:00:00', '18:00:00', '12', 'Booked', 'Farid', '08123789456', 'Proses'),
(9, 3, '2025-12-20', '18:00:00', '18:00:00', '12', 'Booked', 'Frida', '08123789456', 'Proses');

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `alat_satuan`
--
ALTER TABLE `alat_satuan`
  ADD PRIMARY KEY (`id_alat`);

--
-- Indeks untuk tabel `booking_studio`
--
ALTER TABLE `booking_studio`
  ADD PRIMARY KEY (`id_booking`);

--
-- Indeks untuk tabel `pelanggan`
--
ALTER TABLE `pelanggan`
  ADD PRIMARY KEY (`id_pelanggan`),
  ADD UNIQUE KEY `nomor_wa` (`nomor_wa`);

--
-- Indeks untuk tabel `pengguna`
--
ALTER TABLE `pengguna`
  ADD PRIMARY KEY (`id_pengguna`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `password` (`password`);

--
-- Indeks untuk tabel `set_alat`
--
ALTER TABLE `set_alat`
  ADD PRIMARY KEY (`id_set_alat`);

--
-- Indeks untuk tabel `transaksi_alat_satuan`
--
ALTER TABLE `transaksi_alat_satuan`
  ADD PRIMARY KEY (`id_transaksi_satuan`),
  ADD KEY `id_alat` (`id_alat`);

--
-- Indeks untuk tabel `transaksi_set_alat`
--
ALTER TABLE `transaksi_set_alat`
  ADD PRIMARY KEY (`id_transaksi_set`),
  ADD KEY `id_set_alat` (`id_set_alat`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `booking_studio`
--
ALTER TABLE `booking_studio`
  MODIFY `id_booking` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT untuk tabel `pelanggan`
--
ALTER TABLE `pelanggan`
  MODIFY `id_pelanggan` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT untuk tabel `pengguna`
--
ALTER TABLE `pengguna`
  MODIFY `id_pengguna` int(5) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT untuk tabel `set_alat`
--
ALTER TABLE `set_alat`
  MODIFY `id_set_alat` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT untuk tabel `transaksi_alat_satuan`
--
ALTER TABLE `transaksi_alat_satuan`
  MODIFY `id_transaksi_satuan` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=182;

--
-- AUTO_INCREMENT untuk tabel `transaksi_set_alat`
--
ALTER TABLE `transaksi_set_alat`
  MODIFY `id_transaksi_set` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `transaksi_alat_satuan`
--
ALTER TABLE `transaksi_alat_satuan`
  ADD CONSTRAINT `transaksi_alat_satuan_ibfk_1` FOREIGN KEY (`id_alat`) REFERENCES `alat_satuan` (`id_alat`);

--
-- Ketidakleluasaan untuk tabel `transaksi_set_alat`
--
ALTER TABLE `transaksi_set_alat`
  ADD CONSTRAINT `transaksi_set_alat_ibfk_1` FOREIGN KEY (`id_set_alat`) REFERENCES `set_alat` (`id_set_alat`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
