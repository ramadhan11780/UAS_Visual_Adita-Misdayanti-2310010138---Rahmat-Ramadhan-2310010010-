-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 18, 2026 at 05:23 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `abseni_pegawai`
--

-- --------------------------------------------------------

--
-- Table structure for table `absensi`
--

CREATE TABLE `absensi` (
  `id` int(11) NOT NULL,
  `pegawai_id` int(11) NOT NULL,
  `tanggal` date NOT NULL,
  `status_kehadiran` enum('hadir','terlambat','izin','sakit','cuti','alpha') DEFAULT NULL,
  `jam_masuk` time DEFAULT NULL,
  `jam_keluar` time DEFAULT NULL,
  `lokasi_masuk` varchar(255) DEFAULT NULL,
  `lokasi_keluar` varchar(255) DEFAULT NULL,
  `foto_masuk` varchar(255) DEFAULT NULL,
  `latitude_masuk` decimal(10,8) DEFAULT NULL,
  `longitude_masuk` decimal(11,8) DEFAULT NULL,
  `foto_keluar` varchar(255) DEFAULT NULL,
  `latitude_keluar` decimal(10,8) DEFAULT NULL,
  `longitude_keluar` decimal(11,8) DEFAULT NULL,
  `durasi` int(11) DEFAULT NULL COMMENT 'dalam menit',
  `status` enum('hadir','terlambat','pulang_cepat','tidak_masuk','sakit','izin','cuti') DEFAULT 'hadir',
  `catatan` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `absensi`
--

INSERT INTO `absensi` (`id`, `pegawai_id`, `tanggal`, `status_kehadiran`, `jam_masuk`, `jam_keluar`, `lokasi_masuk`, `lokasi_keluar`, `foto_masuk`, `latitude_masuk`, `longitude_masuk`, `foto_keluar`, `latitude_keluar`, `longitude_keluar`, `durasi`, `status`, `catatan`, `created_at`) VALUES
(1, 10, '2026-01-11', 'hadir', '15:50:16', NULL, NULL, NULL, NULL, -3.31939840, 114.61918720, NULL, NULL, NULL, NULL, 'hadir', NULL, '2026-01-11 14:50:16'),
(2, 10, '2026-01-14', 'hadir', '15:40:12', NULL, NULL, NULL, NULL, 0.00000000, 0.00000000, NULL, NULL, NULL, NULL, 'hadir', NULL, '2026-01-14 14:40:12');

-- --------------------------------------------------------

--
-- Table structure for table `cuti`
--

CREATE TABLE `cuti` (
  `id` int(11) NOT NULL,
  `pegawai_id` int(11) NOT NULL,
  `jenis_cuti_id` int(11) NOT NULL,
  `tanggal_mulai` date NOT NULL,
  `tanggal_selesai` date NOT NULL,
  `durasi` int(11) NOT NULL COMMENT 'dalam hari',
  `alasan` text NOT NULL,
  `status` enum('menunggu','disetujui','ditolak') DEFAULT 'menunggu',
  `approved_by` int(11) DEFAULT NULL,
  `approved_at` timestamp NULL DEFAULT NULL,
  `catatan` text DEFAULT NULL,
  `dokumen_pendukung` varchar(255) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `status_persetujuan` enum('pending','disetujui','ditolak') DEFAULT 'pending'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cuti`
--

INSERT INTO `cuti` (`id`, `pegawai_id`, `jenis_cuti_id`, `tanggal_mulai`, `tanggal_selesai`, `durasi`, `alasan`, `status`, `approved_by`, `approved_at`, `catatan`, `dokumen_pendukung`, `created_at`, `status_persetujuan`) VALUES
(1, 10, 1, '2026-01-14', '2026-01-29', 12, 'sakit', 'menunggu', 1, '2026-01-11 15:25:38', NULL, NULL, '2026-01-11 15:16:36', 'disetujui'),
(2, 10, 3, '2026-01-18', '2026-01-20', 2, 'untuk melahirkan', 'menunggu', NULL, NULL, NULL, NULL, '2026-01-14 14:42:49', 'pending');

-- --------------------------------------------------------

--
-- Table structure for table `divisi`
--

CREATE TABLE `divisi` (
  `id` int(11) NOT NULL,
  `kode` varchar(20) NOT NULL,
  `nama_divisi` varchar(100) NOT NULL,
  `deskripsi` text DEFAULT NULL,
  `kepala_divisi_id` int(11) DEFAULT NULL,
  `status` enum('aktif','non-aktif') DEFAULT 'aktif',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `divisi`
--

INSERT INTO `divisi` (`id`, `kode`, `nama_divisi`, `deskripsi`, `kepala_divisi_id`, `status`, `created_at`) VALUES
(1, 'MKT-001', 'Marketing', 'Pemasaran & Promosi', NULL, 'aktif', '2025-12-18 14:24:42'),
(2, 'IT-002', 'IT Support', 'Teknologi Informasi', NULL, 'aktif', '2025-12-18 14:24:42'),
(3, 'FIN-003', 'Finance', 'Keuangan & Akuntansi', NULL, 'aktif', '2025-12-18 14:24:42'),
(4, 'HR-004', 'Human Resources', 'SDM & Recruitment', NULL, 'aktif', '2025-12-18 14:24:42');

-- --------------------------------------------------------

--
-- Table structure for table `jabatan`
--

CREATE TABLE `jabatan` (
  `id` int(11) NOT NULL,
  `kode` varchar(20) NOT NULL,
  `nama_jabatan` varchar(100) NOT NULL,
  `deskripsi` text DEFAULT NULL,
  `gaji_pokok` int(11) DEFAULT NULL,
  `tunjangan` int(11) DEFAULT NULL,
  `status` enum('aktif','non-aktif') DEFAULT 'aktif',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `jabatan`
--

INSERT INTO `jabatan` (`id`, `kode`, `nama_jabatan`, `deskripsi`, `gaji_pokok`, `tunjangan`, `status`, `created_at`) VALUES
(1, 'IT', 'Senior Software Engineer', 'Bertanggung jawab atas pengembangan software', 8000000, 2000000, 'aktif', '2025-12-18 14:24:56'),
(2, 'HR', 'HR Manager', 'Mengelola sumber daya manusia', 7500000, 1500000, 'aktif', '2025-12-18 14:24:56'),
(3, 'MKT', 'Marketing Specialist', 'Merencanakan dan mengelola kampanye marketing', 6000000, 1000000, 'aktif', '2025-12-18 14:24:56'),
(4, 'FIN', 'Finance Staff', 'Membantu pengelolaan laporan keuangan', 5000000, 500000, 'aktif', '2025-12-18 14:24:56');

-- --------------------------------------------------------

--
-- Table structure for table `jadwal_shift`
--

CREATE TABLE `jadwal_shift` (
  `id` int(11) NOT NULL,
  `pegawai_id` int(11) NOT NULL,
  `shift_id` int(11) NOT NULL,
  `tanggal` date NOT NULL,
  `status` enum('aktif','non-aktif') DEFAULT 'aktif',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `jenis_cuti`
--

CREATE TABLE `jenis_cuti` (
  `id` int(11) NOT NULL,
  `nama_cuti` varchar(100) DEFAULT NULL,
  `kode` varchar(20) NOT NULL,
  `nama` varchar(100) NOT NULL,
  `deskripsi` text DEFAULT NULL,
  `durasi_maksimal` int(11) DEFAULT NULL COMMENT 'dalam hari, null = unlimited',
  `dibuat_pada` date DEFAULT NULL,
  `status` enum('aktif','non-aktif') DEFAULT 'aktif',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `jenis_cuti`
--

INSERT INTO `jenis_cuti` (`id`, `nama_cuti`, `kode`, `nama`, `deskripsi`, `durasi_maksimal`, `dibuat_pada`, `status`, `created_at`) VALUES
(1, NULL, 'CT-01', 'Cuti Tahunan', 'Jatah cuti reguler tahunan', 12, '2024-01-01', 'aktif', '2025-12-18 14:25:30'),
(2, NULL, 'CS-01', 'Cuti Sakit', 'Dengan surat dokter', NULL, '2024-01-01', 'aktif', '2025-12-18 14:25:30'),
(3, NULL, 'CM-01', 'Cuti Melahirkan', 'Khusus pegawai wanita', 90, '2024-02-15', 'aktif', '2025-12-18 14:25:30'),
(4, NULL, 'CN-01', 'Cuti Menikah', 'Pernikahan pertama', 3, '2024-03-20', 'aktif', '2025-12-18 14:25:30'),
(5, NULL, 'CB-05', 'Cuti Besar', 'Setelah 5 tahun masa kerja', 30, '2024-04-10', 'non-aktif', '2025-12-18 14:25:30');

-- --------------------------------------------------------

--
-- Table structure for table `lembur`
--

CREATE TABLE `lembur` (
  `id` int(11) NOT NULL,
  `pegawai_id` int(11) NOT NULL,
  `tanggal` date NOT NULL,
  `jam_mulai` time NOT NULL,
  `jam_selesai` time NOT NULL,
  `durasi` int(11) NOT NULL COMMENT 'dalam jam',
  `keterangan` text NOT NULL,
  `status` enum('menunggu','disetujui','ditolak') DEFAULT 'menunggu',
  `approved_by` int(11) DEFAULT NULL,
  `approved_at` timestamp NULL DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `status_persetujuan` enum('pending','disetujui','ditolak') DEFAULT 'pending'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `pegawai`
--

CREATE TABLE `pegawai` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `nik` varchar(50) NOT NULL,
  `nama_lengkap` varchar(100) NOT NULL,
  `foto` varchar(255) DEFAULT NULL,
  `jenis_kelamin` enum('L','P') NOT NULL,
  `tempat_lahir` varchar(100) DEFAULT NULL,
  `tanggal_lahir` date DEFAULT NULL,
  `alamat` text DEFAULT NULL,
  `no_telpon` varchar(20) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `divisi_id` int(11) DEFAULT NULL,
  `jabatan_id` int(11) DEFAULT NULL,
  `tanggal_masuk` date DEFAULT NULL,
  `status_pegawai` enum('tetap','kontrak','magang') DEFAULT 'kontrak',
  `status` enum('aktif','non-aktif','cuti') DEFAULT 'aktif',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pegawai`
--

INSERT INTO `pegawai` (`id`, `user_id`, `nik`, `nama_lengkap`, `foto`, `jenis_kelamin`, `tempat_lahir`, `tanggal_lahir`, `alamat`, `no_telpon`, `email`, `divisi_id`, `jabatan_id`, `tanggal_masuk`, `status_pegawai`, `status`, `created_at`) VALUES
(10, 11, '2310010138', 'Adita Misdayanti', '2310010138_1767807441.jpeg', 'P', NULL, '2005-07-25', 'barabai', '082155446770', 'aditamisdayanti@gmail.com', 2, 1, '0000-00-00', '', 'aktif', '2026-01-07 17:18:38'),
(13, 24, '63867773758555', 'Radeva Fadheya Nurha', NULL, 'P', NULL, '2025-05-24', '', '08757644535', 'radeva@gmail.com', 1, 3, '2026-01-14', '', 'aktif', '2026-01-14 14:36:14');

-- --------------------------------------------------------

--
-- Table structure for table `penggajian`
--

CREATE TABLE `penggajian` (
  `id_gaji` int(11) NOT NULL,
  `id_pegawai` int(11) DEFAULT NULL,
  `bulan` varchar(20) DEFAULT NULL,
  `tahun` char(4) DEFAULT NULL,
  `potongan` int(11) DEFAULT 0,
  `bonus` int(11) DEFAULT 0,
  `total_gaji` int(11) DEFAULT NULL,
  `tanggal_bayar` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `pengumuman`
--

CREATE TABLE `pengumuman` (
  `id` int(11) NOT NULL,
  `judul` varchar(200) NOT NULL,
  `isi` text NOT NULL,
  `tanggal` date NOT NULL,
  `target` enum('semua','divisi','pegawai_tertentu') DEFAULT 'semua',
  `status` enum('aktif','terjadwal','draft') DEFAULT 'aktif',
  `created_by` int(11) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pengumuman`
--

INSERT INTO `pengumuman` (`id`, `judul`, `isi`, `tanggal`, `target`, `status`, `created_by`, `created_at`) VALUES
(1, 'cuti', 'kita akan mengadakan cuti bersama', '2026-01-14', 'semua', 'aktif', 1, '2026-01-14 08:40:38');

-- --------------------------------------------------------

--
-- Table structure for table `saldo_cuti`
--

CREATE TABLE `saldo_cuti` (
  `id` int(11) NOT NULL,
  `pegawai_id` int(11) NOT NULL,
  `jenis_cuti_id` int(11) NOT NULL,
  `tahun` year(4) NOT NULL,
  `saldo_awal` int(11) DEFAULT 12,
  `saldo_terpakai` int(11) DEFAULT 0,
  `saldo_tersisa` int(11) DEFAULT 12,
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `saldo_cuti`
--

INSERT INTO `saldo_cuti` (`id`, `pegawai_id`, `jenis_cuti_id`, `tahun`, `saldo_awal`, `saldo_terpakai`, `saldo_tersisa`, `updated_at`) VALUES
(1, 10, 1, '2026', 12, 12, 0, '2026-01-11 15:25:38'),
(2, 10, 2, '2026', 12, 0, 12, '2026-01-07 17:18:38'),
(3, 10, 3, '2026', 90, 0, 90, '2026-01-07 17:18:38'),
(4, 10, 4, '2026', 3, 0, 3, '2026-01-07 17:18:38'),
(13, 13, 1, '2026', 12, 0, 12, '2026-01-14 14:36:14'),
(14, 13, 2, '2026', 12, 0, 12, '2026-01-14 14:36:14'),
(15, 13, 3, '2026', 90, 0, 90, '2026-01-14 14:36:14'),
(16, 13, 4, '2026', 3, 0, 3, '2026-01-14 14:36:14');

-- --------------------------------------------------------

--
-- Table structure for table `shift`
--

CREATE TABLE `shift` (
  `id` int(11) NOT NULL,
  `nama` varchar(50) NOT NULL,
  `kode` varchar(20) NOT NULL,
  `jam_masuk` time NOT NULL,
  `jam_keluar` time NOT NULL,
  `durasi` int(11) NOT NULL COMMENT 'dalam menit',
  `toleransi` int(11) DEFAULT 15 COMMENT 'toleransi keterlambatan dalam menit',
  `status` enum('aktif','non-aktif') DEFAULT 'aktif',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `toleransi_terlambat` int(11) DEFAULT 15 COMMENT 'Toleransi keterlambatan dalam menit'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `shift`
--

INSERT INTO `shift` (`id`, `nama`, `kode`, `jam_masuk`, `jam_keluar`, `durasi`, `toleransi`, `status`, `created_at`, `toleransi_terlambat`) VALUES
(1, 'Shift Pagi', 'PAGI', '08:00:00', '17:00:00', 540, 15, 'aktif', '2025-12-18 14:25:13', 15),
(2, 'Shift Siang', 'SIANG', '13:00:00', '21:00:00', 480, 10, 'aktif', '2025-12-18 14:25:13', 15),
(3, 'Shift Malam', 'MALAM', '22:00:00', '06:00:00', 480, 5, 'aktif', '2025-12-18 14:25:13', 15),
(4, 'Shift Lebaran', 'LEBARAN', '09:00:00', '14:00:00', 300, 30, 'aktif', '2025-12-18 14:25:13', 15),
(5, 'Shift Weekend', 'WEEKEND', '10:00:00', '15:00:00', 300, 0, 'aktif', '2025-12-18 14:25:13', 15);

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `pegawai_id` int(11) DEFAULT NULL,
  `username` varchar(50) NOT NULL,
  `fullname` varchar(100) DEFAULT NULL,
  `nama_lengkap` varchar(100) DEFAULT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `nik` varchar(50) DEFAULT NULL,
  `role` enum('admin','pegawai') DEFAULT 'pegawai',
  `status` enum('aktif','non-aktif') DEFAULT 'aktif',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `pegawai_id`, `username`, `fullname`, `nama_lengkap`, `email`, `password`, `nik`, `role`, `status`, `created_at`, `updated_at`) VALUES
(1, NULL, 'admin', NULL, NULL, 'admin@company.com', '$2y$10$DfLth9yYBBzmJCXrWTcFfugu9mXDVkte/f.vRUA36XNIibwHWPPhO', NULL, 'admin', 'aktif', '2025-12-18 14:24:27', '2025-12-18 15:55:00'),
(11, NULL, 'adita.misdayanti', 'Adita Misdayanti', NULL, '', '$2y$10$FQwroUQ.ZUixaRyjVPRRbOBlBLGcroPWjOf.hPt5O6p7cvMxa5RJa', '2310010138', 'pegawai', 'aktif', '2026-01-07 17:18:38', '2026-01-07 17:47:18'),
(24, NULL, 'radeva.fadheya.nurha', 'Radeva Fadheya Nurha', NULL, '', '$2y$10$cuheBS/qWKL2HQzQctRIKe.RmBZJbF3Io520/9f6dN/yoG/9RVLcG', '63867773758555', 'pegawai', 'aktif', '2026-01-14 14:36:14', '2026-01-14 14:36:14');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `absensi`
--
ALTER TABLE `absensi`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_pegawai_tanggal` (`pegawai_id`,`tanggal`);

--
-- Indexes for table `cuti`
--
ALTER TABLE `cuti`
  ADD PRIMARY KEY (`id`),
  ADD KEY `pegawai_id` (`pegawai_id`),
  ADD KEY `jenis_cuti_id` (`jenis_cuti_id`),
  ADD KEY `approved_by` (`approved_by`);

--
-- Indexes for table `divisi`
--
ALTER TABLE `divisi`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `kode` (`kode`);

--
-- Indexes for table `jabatan`
--
ALTER TABLE `jabatan`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `kode` (`kode`);

--
-- Indexes for table `jadwal_shift`
--
ALTER TABLE `jadwal_shift`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_pegawai_tanggal` (`pegawai_id`,`tanggal`),
  ADD KEY `shift_id` (`shift_id`);

--
-- Indexes for table `jenis_cuti`
--
ALTER TABLE `jenis_cuti`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `kode` (`kode`);

--
-- Indexes for table `lembur`
--
ALTER TABLE `lembur`
  ADD PRIMARY KEY (`id`),
  ADD KEY `pegawai_id` (`pegawai_id`),
  ADD KEY `approved_by` (`approved_by`);

--
-- Indexes for table `pegawai`
--
ALTER TABLE `pegawai`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nip` (`nik`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `divisi_id` (`divisi_id`),
  ADD KEY `jabatan_id` (`jabatan_id`);

--
-- Indexes for table `penggajian`
--
ALTER TABLE `penggajian`
  ADD PRIMARY KEY (`id_gaji`);

--
-- Indexes for table `pengumuman`
--
ALTER TABLE `pengumuman`
  ADD PRIMARY KEY (`id`),
  ADD KEY `created_by` (`created_by`);

--
-- Indexes for table `saldo_cuti`
--
ALTER TABLE `saldo_cuti`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_pegawai_jenis_tahun` (`pegawai_id`,`jenis_cuti_id`,`tahun`),
  ADD KEY `jenis_cuti_id` (`jenis_cuti_id`);

--
-- Indexes for table `shift`
--
ALTER TABLE `shift`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `kode` (`kode`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD KEY `idx_pegawai_id` (`pegawai_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `absensi`
--
ALTER TABLE `absensi`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `cuti`
--
ALTER TABLE `cuti`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `divisi`
--
ALTER TABLE `divisi`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `jabatan`
--
ALTER TABLE `jabatan`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `jadwal_shift`
--
ALTER TABLE `jadwal_shift`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `jenis_cuti`
--
ALTER TABLE `jenis_cuti`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `lembur`
--
ALTER TABLE `lembur`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `pegawai`
--
ALTER TABLE `pegawai`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- AUTO_INCREMENT for table `penggajian`
--
ALTER TABLE `penggajian`
  MODIFY `id_gaji` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `pengumuman`
--
ALTER TABLE `pengumuman`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `saldo_cuti`
--
ALTER TABLE `saldo_cuti`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT for table `shift`
--
ALTER TABLE `shift`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=25;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `absensi`
--
ALTER TABLE `absensi`
  ADD CONSTRAINT `absensi_ibfk_1` FOREIGN KEY (`pegawai_id`) REFERENCES `pegawai` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `cuti`
--
ALTER TABLE `cuti`
  ADD CONSTRAINT `cuti_ibfk_1` FOREIGN KEY (`pegawai_id`) REFERENCES `pegawai` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `cuti_ibfk_2` FOREIGN KEY (`jenis_cuti_id`) REFERENCES `jenis_cuti` (`id`),
  ADD CONSTRAINT `cuti_ibfk_3` FOREIGN KEY (`approved_by`) REFERENCES `users` (`id`);

--
-- Constraints for table `jadwal_shift`
--
ALTER TABLE `jadwal_shift`
  ADD CONSTRAINT `jadwal_shift_ibfk_1` FOREIGN KEY (`pegawai_id`) REFERENCES `pegawai` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `jadwal_shift_ibfk_2` FOREIGN KEY (`shift_id`) REFERENCES `shift` (`id`);

--
-- Constraints for table `lembur`
--
ALTER TABLE `lembur`
  ADD CONSTRAINT `lembur_ibfk_1` FOREIGN KEY (`pegawai_id`) REFERENCES `pegawai` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `lembur_ibfk_2` FOREIGN KEY (`approved_by`) REFERENCES `users` (`id`);

--
-- Constraints for table `pegawai`
--
ALTER TABLE `pegawai`
  ADD CONSTRAINT `pegawai_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `pegawai_ibfk_2` FOREIGN KEY (`divisi_id`) REFERENCES `divisi` (`id`),
  ADD CONSTRAINT `pegawai_ibfk_3` FOREIGN KEY (`jabatan_id`) REFERENCES `jabatan` (`id`);

--
-- Constraints for table `pengumuman`
--
ALTER TABLE `pengumuman`
  ADD CONSTRAINT `pengumuman_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`);

--
-- Constraints for table `saldo_cuti`
--
ALTER TABLE `saldo_cuti`
  ADD CONSTRAINT `saldo_cuti_ibfk_1` FOREIGN KEY (`pegawai_id`) REFERENCES `pegawai` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `saldo_cuti_ibfk_2` FOREIGN KEY (`jenis_cuti_id`) REFERENCES `jenis_cuti` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
