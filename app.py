from flask import Flask, render_template

app = Flask(__name__)

 #--Data--
data_portofolio =  {
    "nama": "Baron",
    "tentang": (
        " Halo, saya Baron. Saya adalah seorang mahasiswa untuk saat ini. "
        " Saya lulusan SMK Muhammadiyah pakem lulus di 2025. "
        " Saya pernah berpengalaman magang sebagai desain iklan."
        " Sekarang saya melanjutkan pendidikan di Kampus UNU Yogyakarta."
        " Saya terkadang suka hal baru(hal yang saya minati). "
        " Saya bisa diajak kerja sama dalam belajar maupun berkembang, "
        " Saya juga terkadang suka negosiasi."
    ),
    "pendidikan": [
        {
            "tahun": "2022 - 2025",
            "sekolah": "SMK Muhammadiyah pakem",
            "deskripsi": (
                "Di SMK Muhammadiyah Pakem, Saya mulai mengenal dunia komputer Saya juga pernah mengikuti ekstrakulikuler "
                "Saya juga pernah mengikuti ekstrakulikuler "
                "Saya juga di ajarkan beberapa aplikasi office dan desain "
            )
        },
        {
            "tahun": "2025 - 2026",
            "sekolah": "Universitas Nahdatlul Ulama",
            "deskripsi": (
                "Saya melanjutkan studi di Universitas Nahdlatul ulama Unruk mempelajari informatika "
                "secara formal. Selama kuliah saya mempelajari pemrograman web "
                "Mulai dari struktur, logika, bahasa pemrograman dan lainnya."
            )
        }
    ],
    "pengalaman": [
        {
            "tahun": "13 juli 2024 - 25 januari 2026",
            "posisi": "Desainer ",
            "deskripsi": (
                ' Saya pernah magang di perusahaan sebagai editing iklan. '
                ' Saya juga bertanggung jawab atas pengembangan konsep desain iklan, '
                ' pemilihan material, serta koordinasi dengan klien dan kontraktor agar hasil akhir. '
                ' sesuai dengan visi yang diinginkan. '
            )
        },
    ],
    "keahlian": [
        {
            "judul": "Keahlian",
            "deskripsi": (
                ' Baron mampu merancang tata letak elemen saat memuat desan iklan. '
                ' Saya selalu memperhatikan detai kecil. '
                ' Saya bisa di ajak kerja sama. '
            )
        },
        {
            "judul": "Pengembangan Konsep Desain",
            "deskripsi": (
                "Saya mampu membuat web statis "
                "Saya mampu memperbaiki bug sedikit sedikit"
                "Saya untuk saat ini juga masih belajar pemrograman web dan juga ingin belajar basisdata "
                "Dari sintak,struktur, dan bahasa pemrograman saya coba pelajari"
                "Setiap ada kesalahan "
            )
        }
    ],
    "karya": [
        {
            "judul": "karya 01",
            "nama_karya": "",
            "deskripsi": (
                "Ini adalah hasil karya dari editan saya  "
                "Saya berhasil menggabungkan beberapa elemen sebaik mungkin "
                "Agar visual begitu lebih menarik "
                "personal namun tetap bersih dan minimalis."
            )
        },
        {
            "judul": "karya 02",
            "nama_karya": "",
            "deskripsi": (
                "ini karya pemrograman web saya "
                "Dan basisdata saya membuat dabel "
                ""
                ""
            )
        }
    ],
        # DATA MANUAL UNTUK DASBOR ADMIN
    "dasbor": {
        "total_karya": 4,      
        "total_keahlian": 2,    
        "total_pengalaman": 1,  
        
        "info_karya": "karya desain yang telah diselesaikan.",
        "info_keahlian": "Bidang keahlian yang dikuasai.",
        "info_pengalaman": "Pengalaman kerja p."
    },
    "kontak": {
        "telepon": "telepon -> 999999999999",
        "email": "email -> asmrbrn7@gmail.com",
        "instagram": "instagram -> asmarabaron44",
        "website": ""
    }
    
}

#---routing halaman--

@app.route('/')
def home():
    return render_template('index.html', data=data_portofolio)

@app.route('/pendidikan')
def pendidikan():
    return render_template('pendidikan.html', data=data_portofolio)

@app.route('/pengalaman')
def pengalaman():
    return render_template('pengalaman.html', data=data_portofolio)

@app.route('/keahlian')
def keahlian():
    return render_template('keahlian.html', data=data_portofolio)

@app.route('/karya')
def karya():
    return render_template('karya.html', data=data_portofolio)

@app.route('/kontak')
def kontak():
    return render_template('kontak.html', data=data_portofolio)

@app.route('/admin')
def admin():
    return render_template('admin.html', data=data_portofolio, dasbor=data_portofolio['dasbor'])

if __name__ == '__main__':
    app.run(debug=True)