print('== RESEPSIONIS RUMAH SAKIT ==')

antrian = [
    {'nama': 'siti', 'umur': 22, 'keluhan': 'melahirkan', 'poli': 'poli kandungan', 'pembayaran': 'BPJS', 'biaya': 0, 'kamar': 'Regular', 'status': 'rawat inap', 'petugas': 'Bapak satria (Shift Malam)'},
    {'nama': 'budi', 'umur': 45, 'keluhan': 'asma', 'poli': 'IGD', 'pembayaran': 'BPJS', 'biaya': 0, 'kamar': 'Regular', 'status': 'rawat inap', 'petugas': 'ibu dede (Shift Siang)'},
    {'nama': 'preki', 'umur': 34, 'keluhan': 'jiwa', 'poli': 'poli psikiater', 'pembayaran': 'Umum/Pribadi', 'biaya': 0, 'kamar': 'VIP', 'status': 'rawat inap', 'petugas': 'ibu Sari (Shift Pagi)'},]

shift_petugas={'pagi':['ibu Sari'],
               'siang':['Ibu dede'],
               'malam':['Bapak satria']}

darurat = {'kecelakaan', 'alergi', 'keracunan', 'pendarahan', 'asma'}

# ===== POLI =====
def tentukan_poli(keluhan, nama):
    if keluhan in darurat:
        poli = 'IGD'
        print(nama, 'DARURAT! LANGSUNG KE IGD!!!')
    elif keluhan == 'sakit gigi':
        poli = 'poli gigi'
    elif keluhan in ['melahirkan', 'kontraksi']:
        poli = 'poli kandungan'
    elif keluhan == 'sakit jiwa':
        poli = 'poli psikiater'
    elif keluhan == 'sakit mata':
        poli = 'poli mata'
    else:
        poli = 'poli umum'
    return poli

# ===== TAMPILKAN ANTRIAN - TABEL =====
def tampilkan_antrian():
    print('\n== DAFTAR DATA PASIEN ==')
    if len(antrian) == 0:
        print('Antrian kosong!')
        return
    print("No".ljust(4) + "| Nama".ljust(10) + "| Umur".ljust(6) + "| Keluhan".ljust(22) + "| Poli".ljust(16) + "| Status".ljust(12) + "| Bayar".ljust(14) + "| Tagihan".ljust(12) + "| Kamar".ljust(10) + "| Petugas")
    print("-" * 120)
    nomor = 1
    for data in antrian:
        no = str(nomor).ljust(4)
        nama = str(data['nama']).ljust(10)
        umur = str(data['umur']).ljust(6)
        keluhan = str(data['keluhan']).ljust(22)
        poli = str(data['poli']).ljust(16)
        status = str(data.get('status', 'rawat inap')).ljust(12)
        bayar = str(data.get('pembayaran')).ljust(14)
        tagihan = str("Rp " + str(data.get('biaya'))).ljust(12)
        kamar = str(data.get('kamar')).ljust(10)
        petugas = str(data.get('petugas','-'))
        print(no + "| " + nama + "| " + umur + "| " + keluhan + "| " + poli + "| " + status + "| " + bayar + "| " + tagihan + "| " + kamar + "| " + petugas)
        nomor = nomor + 1
    print("-" * 120)
    print("Detail Status Bayar:")
    print("Nama".ljust(10) + "| Status".ljust(12) + "| Status Bayar".ljust(30) + "| Tagihan")
    print("-" * 70)
    for data in antrian:
        print(str(data['nama']).ljust(10) + "| " + str(data.get('status','-')).ljust(12) + "| " + str(data.get('status_bayar','-')).ljust(30) + "| Rp " + str(data.get('biaya')))

# ===== TAMBAH PASIEN =====
def tambah_pasien():
    print('\n== TAMBAH PASIEN BARU ==')

    while True:
        nama = input('Masukkan nama pasien: ')
        if nama == '':
            print('Nama tidak boleh kosong! Isi ulang')
        else:
            try:
                int(nama)
                print('Nama tidak boleh angka! Isi pakai huruf ya!')
            except ValueError:
                break

    while True:
        try:
            umur = int(input('Umur pasien: '))
            if umur <= 0:
                print('Umur harus lebih dari 0')
            else:
                break
        except ValueError:
            print('Umur harus angka! Jangan huruf')

    while True:
        keluhan = input('Keluhan pasien: ').lower()
        if keluhan == '':
            print('Keluhan tidak boleh kosong')
        else:
            break

    pasien = {'nama': nama, 'umur': umur, 'keluhan': keluhan,}
    poli = tentukan_poli(keluhan, nama)
    pasien['poli'] = poli
    pasien['status'] = 'rawat inap'
    print('== HASIL PENENTUAN POLI ==')
    print("Nama".ljust(12) + "| Keluhan".ljust(15) + "| Poli")
    print("-" * 45)
    print(str(nama).ljust(12) + "| " + str(keluhan).ljust(15) + "| " + str(poli))

    if keluhan == 'kecelakaan':
        print('== PENGECEKAN KONDISI PASIEN ==')
        print("Pilihan".ljust(10) + "| Kondisi")
        print("-" * 28)
        print("1".ljust(10) + "| Masih hidup")
        print("2".ljust(10) + "| Meninggal")
        print("-" * 28)
        while True:
            kondisi = input('Pilih kondisi pasien (1/2): ')
            if kondisi == '1':
                pasien['keluhan'] = 'kecelakaan - masih hidup'
                pasien['poli'] = 'poli umum'
                pasien['status'] = 'Rawat Inap'
                print('Pasien masih hidup')
                break
            elif kondisi == '2':
                pasien['keluhan'] = 'kecelakaan - meninggal'
                pasien['poli'] = 'IGD'
                pasien['status'] = 'Pulang'
                print('Status meninggal berdasarkan pemeriksaan medis')
                break
            else:
                print('Pilihan tidak tersedia!')

    # ===== gawe bukak akses kmr drng tagihan asli
    print('== PENENTUAN KAMAR & STATUS PEMBAYARAN ==')
    print("Pilihan".ljust(10) + "| Metode Pembayaran")
    print("-" * 32)
    print("1".ljust(10) + "| BPJS")
    print("2".ljust(10) + "| Umum / Pribadi")
    print("-" * 32)
    while True:
        pembayaran = input('Pilih metode pembayaran (1/2): ')
        if pembayaran == '1':
            metode = 'BPJS'
            kamar = 'Regular'
            biaya = 0
            status_bayar = 'Ditanggung BPJS - Gratis'
            break
        elif pembayaran == '2':
            metode = 'Umum/Pribadi'
            kamar = 'VIP'
            biaya = 0
            status_bayar = 'Belum Lunas - Tagihan Berjalan'
            break
        else:
            print('Pilihan tidak tersedia!')

    print('\n== HASIL PENENTUAN KAMAR ==')
    print("Nama".ljust(12) + "| Metode".ljust(14) + "| Kamar".ljust(10) + "| Status Bayar")
    print("-" * 70)
    print(str(nama).ljust(12) + "| " + str(metode).ljust(14) + "| " + str(kamar).ljust(10) + "| " + str(status_bayar))
    print("-" * 70)
    if metode == 'Umum/Pribadi':
        print('Catatan: Tagihan dibayar saat pasien boleh pulang')

    pasien['pembayaran'] = metode
    pasien['biaya'] = biaya
    pasien['kamar'] = kamar
    pasien['status_bayar'] = status_bayar
    pasien['petugas']=petugas_yang_jaga()

    print('\n== PETUGAS YANG MELAYANI ==')
    print("Nama Pasien".ljust(12) + "| Dilayani Oleh")
    print("-" * 45)
    print(str(nama).ljust(12) + "| " + str(pasien['petugas']))

    antrian.append(pasien)
    print('== PASIEN MASUK ANTRIAN ==')
    print("Nama".ljust(12) + "| Nomor Antrian")
    print("-" * 30)
    print(str(nama).ljust(12) + "| " + str(len(antrian)))

# ===== UPDATE =====
def update_pasien():
    print('== UPDATE DATA PASIEN ==')
    if len(antrian) == 0:
        print('Antrian kosong!')
        return
    tampilkan_antrian()

    while True:
        try:
            nomor = int(input('Masukkan nomor pasien yang ingin diubah: '))
            if 1 <= nomor <= len(antrian):
                break
            else:
                print('Nomor pasien tidak tersedia! Coba lagi.')
        except ValueError:
            print('Nomor harus angka! Coba lagi.')

    pasien = antrian[nomor - 1]
    pasien['nama'] = input('Nama baru: ')
    while True:
        try:
            umur_baru = int(input('Umur baru: '))
            if umur_baru > 0:
                pasien['umur'] = umur_baru
                break
            else:
                print('Umur harus lebih dari 0!')
        except ValueError:
            print('Umur harus angka! Coba lagi.')
    pasien['keluhan'] = input('Keluhan baru: ').lower()
    pasien['poli'] = tentukan_poli(pasien['keluhan'], pasien['nama'])
    print('== HASIL UPDATE ==')
    print("Nama".ljust(12) + "| Umur".ljust(6) + "| Keluhan".ljust(15) + "| Poli")
    print("-" * 50)
    print(str(pasien['nama']).ljust(12) + "| " + str(pasien['umur']).ljust(6) + "| " + str(pasien['keluhan']).ljust(15) + "| " + str(pasien['poli']))
    print('Data pasien berhasil diperbarui!')

# ===== HAPUS PASIEN =====
def hapus_pasien():
    print('\n== HAPUS DATA PASIEN ==')
    if len(antrian) == 0:
        print('Antrian kosong!')
        return
    tampilkan_antrian()

    while True:
        try:
            nomor = int(input('Masukkan nomor pasien yang ingin dihapus: '))
            if 1 <= nomor <= len(antrian):
                break
            else:
                print('Nomor pasien tidak tersedia! Coba lagi.')
        except ValueError:
            print('Nomor harus angka! Coba lagi.')

    data = antrian.pop(nomor - 1)
    print('== HASIL HAPUS ==')
    print("Nama".ljust(12) + "| Status")
    print("-" * 30)
    print(str(data['nama']).ljust(12) + "| Dihapus")
    print('Data pasien', data['nama'], 'berhasil dihapus!')


# ===== MULAI PEMERIKSAAN + BAYAR PAS PULANG =====
def mulai_pemeriksaan():
    print('\n== MULAI PEMERIKSAAN ==')

    if len(antrian) == 0:
        print('Tidak ada pasien di antrian!')
        return

    tampilkan_antrian()

    # Memilih pasien berdasarkan nama
    nama_cari = input('Masukkan nama pasien yang ingin diperiksa: ').strip().lower()

    dipanggil = None

    for pasien in antrian:
        if pasien['nama'].lower() == nama_cari:
            dipanggil = pasien
            break

    # Jika pasien tidak ditemukan
    if dipanggil is None:
        print('Pasien tidak ditemukan dalam antrian!')
        return

    # Menampilkan data pasien yang dipilih
    print('\n== DATA PASIEN DIPANGGIL ==')
    print("Nama".ljust(12) + "| Umur".ljust(6) + "| Keluhan".ljust(22) + "| Poli".ljust(16) + "| Status".ljust(12) + "| Bayar".ljust(14) + "| Kamar".ljust(10) + "| Petugas")
    print("-" * 120)

    print(str(dipanggil['nama']).ljust(12) + "| " +
          str(dipanggil['umur']).ljust(6) + "| " +
          str(dipanggil['keluhan']).ljust(22) + "| " +
          str(dipanggil['poli']).ljust(16) + "| " +
          str(dipanggil.get('status', 'rawat inap')).ljust(12) + "| " +
          str(dipanggil.get('pembayaran')).ljust(14) + "| " +
          str(dipanggil.get('kamar')).ljust(10) + "| " +
          str(dipanggil.get('petugas', '-')))

    print("-" * 120)
    print('Selesai diperiksa')

    # Tanyakan apakah pasien boleh pulang
    while True:
        pulang = input('Apakah pasien sudah boleh pulang? (ya/tidak): ').lower()

        if pulang == 'ya':
            dipanggil['status'] = 'Pulang'

            print('\n== PEMBAYARAN TAGIHAN SAAT PULANG ==')
            print("Nama".ljust(12) + "| Kamar".ljust(10) + "| Metode".ljust(14) + "| Petugas")
            print("-" * 70)

            print(str(dipanggil['nama']).ljust(12) + "| " +
                  str(dipanggil['kamar']).ljust(10) + "| " +
                  str(dipanggil['pembayaran']).ljust(14) + "| " +
                  str(dipanggil.get('petugas', '-')))

            print("-" * 70)

            # Pembayaran BPJS
            if dipanggil['pembayaran'] == 'BPJS':
                dipanggil['biaya'] = 0
                dipanggil['status_bayar'] = 'Lunas - Ditanggung BPJS'

                print('\n== HASIL PEMBAYARAN ==')
                print("Nama".ljust(12) + "| Total Tagihan".ljust(16) + "| Status Bayar")
                print("-" * 60)

                print(str(dipanggil['nama']).ljust(12) + "| " +
                      str("Rp0").ljust(16) + "| Lunas - Ditanggung BPJS")

                print('Total tagihan: Rp0 (Gratis - Ditanggung BPJS)')

            # Pembayaran umum / pribadi
            else:
                while True:
                    try:
                        tagihan = int(input('Masukkan total tagihan selama dirawat (minimal 500000): '))

                        if tagihan < 500000:
                            print('Tagihan minimal Rp500000!')

                        else:
                            dipanggil['biaya'] = tagihan
                            dipanggil['status_bayar'] = 'Lunas'

                            print('\n== HASIL PEMBAYARAN ==')
                            print("Nama".ljust(12) + "| Total Tagihan".ljust(16) + "| Status Bayar")
                            print("-" * 60)

                            print(str(dipanggil['nama']).ljust(12) + "| " +
                                  str("Rp " + str(tagihan)).ljust(16) + "| Lunas")

                            print('Pembayaran berhasil!')
                            break

                    except ValueError:
                        print('Masukkan nominal menggunakan angka!')

            # Menghapus pasien yang sudah selesai diperiksa
            antrian.remove(dipanggil)

            print(dipanggil['nama'], 'boleh pulang!')
            break

        elif pulang == 'tidak':
            dipanggil['status'] = 'rawat inap'

            print('== PASIEN MASIH RAWAT INAP ==')
            print("Nama".ljust(12) + "| Status".ljust(12) + "| Kamar")
            print("-" * 40)

            print(str(dipanggil['nama']).ljust(12) + "| " +
                  str('rawat inap').ljust(12) + "| " +
                  str(dipanggil['kamar']))

            # Pasien tetap berada dalam antrian
            print('Pasien tetap berada dalam antrian')
            break

        else:
            print('Jawab ya / tidak aja!')

# ===== LIHAT & GANTI PETUGAS SHIFT =====
def tampilkan_petugas():
    print('== DAFTAR PETUGAS JAGA ==')
    print("Shift".ljust(10) + "| Jam Jaga".ljust(16) + "| Nama Petugas")
    print("-" * 45)
    print("Pagi".ljust(10) + "| 07.00 - 14.00".ljust(16) + "| " + ', '.join(shift_petugas['pagi']))
    print("Siang".ljust(10) + "| 14.00 - 21.00".ljust(16) + "| " + ', '.join(shift_petugas['siang']))
    print("Malam".ljust(10) + "| 21.00 - 07.00".ljust(16) + "| " + ', '.join(shift_petugas['malam']))
    print("-" * 45)

def ganti_petugas():
    tampilkan_petugas()
    print('Shift mana yang mau diganti?')
    print("Pilihan".ljust(10) + "| Shift")
    print("-" * 28)
    print("1".ljust(10) + "| Pagi")
    print("2".ljust(10) + "| Siang")
    print("3".ljust(10) + "| Malam")
    print("-" * 28)
    pilih_shift = input('Pilih (1/2/3): ')

    if pilih_shift == '1':
        shift = 'pagi'
    elif pilih_shift == '2':
        shift = 'siang'
    elif pilih_shift == '3':
        shift = 'malam'
    else:
        print('Pilihan tidak tersedia!')
        return

    nama_baru = input(f'Masukkan nama petugas baru untuk shift {shift}: ')
    if nama_baru == '':
        print('Nama tidak boleh kosong!')
        return

    shift_petugas[shift] = [nama_baru]
    print('== HASIL GANTI PETUGAS ==')
    print("Shift".ljust(10) + "| Petugas Baru")
    print("-" * 30)
    print(str(shift).ljust(10) + "| " + str(nama_baru))
    tampilkan_petugas()

def petugas_yang_jaga():
    # Ini buat nampilin siapa yang lagi jaga pas nambah pasien
    print('== PETUGAS YANG JAGA SAAT INI ==')
    print("Pilihan".ljust(10) + "| Shift".ljust(10) + "| Nama Petugas")
    print("-" * 40)
    print("1".ljust(10) + "| Pagi".ljust(10) + "| " + ', '.join(shift_petugas['pagi']))
    print("2".ljust(10) + "| Siang".ljust(10) + "| " + ', '.join(shift_petugas['siang']))
    print("3".ljust(10) + "| Malam".ljust(10) + "| " + ', '.join(shift_petugas['malam']))
    print("-" * 40)
    while True:
        pilih = input('Pilih shift yang sedang jaga (1/2/3): ')
        if pilih == '1':
            return f"{', '.join(shift_petugas['pagi'])} (Shift Pagi)"
        elif pilih == '2':
            return f"{', '.join(shift_petugas['siang'])} (Shift Siang)"
        elif pilih == '3':
            return f"{', '.join(shift_petugas['malam'])} (Shift Malam)"
        else:
            print('Pilihan tidak tersedia!')

# ===== MENU UTAMA - TABEL =====
while True:
    print('===== MENU RESEPSIONIS =====')
    print("No".ljust(4) + "| Menu")
    print("-" * 28)
    print("1".ljust(4) + "| Tambah Pasien")
    print("2".ljust(4) + "| Lihat Daftar Antrian")
    print("3".ljust(4) + "| Update Data Pasien")
    print("4".ljust(4) + "| Hapus Data Pasien")
    print("5".ljust(4) + "| Mulai Pemeriksaan")
    print("6".ljust(4) + "| Lihat Petugas Jaga")
    print("7".ljust(4) + "| Ganti Petugas Shift")
    print("8".ljust(4) + "| Keluar")
    print("-" * 28)
    pilih = input('Pilih menu (1-8): ')

    if pilih == '1':
        tambah_pasien()
    elif pilih == '2':
        tampilkan_antrian()
    elif pilih == '3':
        update_pasien()
    elif pilih == '4':
        hapus_pasien()
    elif pilih == '5':
        mulai_pemeriksaan()
    elif pilih == '6':
        tampilkan_petugas()
    elif pilih == '7':
        ganti_petugas()
    elif pilih == '8':
        print('Terima kasih! Program selesai.')
        break
    else:
        print('Pilihan tidak tersedia! Pilih 1-8 ya.')