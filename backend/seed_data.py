"""
Comprehensive seed data for JenazahkuSunnah application
Including detailed guides with 4 mazhab comparisons
"""

import uuid
from datetime import datetime, timezone

def get_comprehensive_guides():
    """Return comprehensive guides data with mazhab comparisons"""
    
    guides = [
        # 1. SEBELUM KEMATIAN
        {
            "id": str(uuid.uuid4()),
            "title": "Tanda-Tanda Hampir Meninggal & Talqin",
            "category": "sebelum_kematian",
            "step_number": 1,
            "content": """TINDAKAN KETIKA ORANG SAKIT HAMPIR MENINGGAL:

1. TALQIN KALIMAH SYAHADAH
   • Dekatkan telinga si sakit dan bacakan kalimah syahadah dengan lembut
   • Jangan paksa atau suruh menyebut, cukup dengan membacakan
   • Ulang beberapa kali dengan nada yang menenangkan

2. ARAH KIBLAT
   • Baringkan si sakit menghadap kiblat (sebelah kanan)
   • Jika sukar, terlentang dengan kepala sedikit tinggi menghadap kiblat
   
3. BACAAN AL-QURAN
   • Surah Yasin - memudahkan keluarnya nyawa
   • Surah Ar-Ra'd ayat 28 - memberi ketenangan
   • Al-Fatihah dan ayat-ayat pilihan lain

4. SUASANA
   • Tenangkan suasana, elakkan tangisan kuat
   • Hadirkan orang soleh untuk berdoa
   • Pastikan bilik wangi dan bersih""",
            "arabic_text": "لَا إِلَٰهَ إِلَّا ٱللَّٰهُ مُحَمَّدٌ رَسُولُ ٱللَّٰهِ",
            "translation": "Tiada tuhan melainkan Allah, Muhammad adalah pesuruh Allah",
            "dalil": """DALIL DARI AL-QURAN & HADIS:

1. Hadis Talqin:
"Talqinkanlah orang-orang yang hampir mati di kalangan kalian dengan La ilaha illallah" (HR. Muslim)

2. Hadis Surah Yasin:
"Bacakanlah Yasin kepada orang-orang yang hampir mati di kalangan kalian" (HR. Abu Daud & Ibn Majah)

3. Rasulullah SAW sendiri mentalqinkan pamannya Abu Talib ketika hampir meninggal.""",
            "mazhab_comparison": [
                {
                    "mazhab": "syafie",
                    "pendapat": "Sunat mentalqinkan dengan bacaan yang lembut tanpa memaksa. Jika si sakit bercakap perkara lain selepas talqin, ulangi talqin dengan lembut. Menghadap kiblat adalah mustahab."
                },
                {
                    "mazhab": "hanafi",
                    "pendapat": "Sunat mentalqinkan sekali. Jika si sakit sudah menyebut dan tidak bercakap lagi, tidak perlu diulangi. Talqin yang berulang kali boleh menyusahkan si sakit."
                },
                {
                    "mazhab": "maliki",
                    "pendapat": "Disunatkan mentalqinkan dengan syarat tidak menyusahkan. Jika talqin menyebabkan si sakit resah atau marah, hendaklah ditinggalkan. Keutamaan adalah ketenangan si sakit."
                },
                {
                    "mazhab": "hanbali",
                    "pendapat": "Wajib mentalqinkan jika si sakit mampu bercakap dan memahami. Jika tidak mampu, cukup dengan membacakan di sisinya. Talqin adalah tanggungjawab ahli keluarga."
                }
            ],
            "notes": "Perbezaan utama: Hanafi (sekali cukup), Syafie (ulang jika bercakap lain), Maliki (prioriti ketenangan), Hanbali (wajib jika mampu). Semua mazhab sepakat talqin adalah amalan baik.",
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        
        # 2. SELEPAS KEMATIAN
        {
            "id": str(uuid.uuid4()),
            "title": "Tindakan Segera Selepas Kematian",
            "category": "selepas_kematian",
            "step_number": 2,
            "content": """LANGKAH-LANGKAH SEGERA SELEPAS KEMATIAN:

1. MENENTUKAN KEMATIAN
   • Pastikan tiada nadi dan nafas
   • Tunggu beberapa minit untuk kepastian
   • Hubungi doktor untuk sijil kematian (jika di hospital)

2. TUTUP MATA & LURUSKAN ANGGOTA
   • Tutup kelopak mata dengan lembut
   • Luruskan kedua-dua tangan di sisi badan
   • Luruskan kaki
   • Ikat rahang dengan kain lembut (elakkan mulut terbuka)

3. TUTUP DENGAN KAIN PUTIH
   • Tutup seluruh badan dengan kain putih bersih
   • Letakkan benda berat di atas perut (elakkan kembung)

4. BERITAHU AHLI KELUARGA
   • Hubungi ahli keluarga terdekat
   • Maklumkan masjid/surau untuk pengaturan
   • Segerakan urusan jenazah (jangan lambatkan)

5. BACAAN & DOA
   • Bacakan Al-Fatihah, Yasin, dan Ar-Ra'd
   • Doa: "Inna lillahi wa inna ilaihi raji'un"
   • Perbanyakkan istighfar untuk si mati""",
            "arabic_text": "إِنَّا لِلَّهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ",
            "translation": "Sesungguhnya kami adalah milik Allah dan kepada-Nya kami kembali",
            "dalil": """DALIL & HUKUM:

1. Dari Ummu Salamah r.a.:
"Rasulullah SAW masuk menjumpai Abu Salamah (yang telah meninggal), lalu beliau memejamkan kedua matanya" (HR. Muslim)

2. Rasulullah SAW bersabda:
"Segerakanlah jenazah (untuk dikebumikan)" (HR. Bukhari & Muslim)

3. Al-Quran Surah Al-Baqarah ayat 156 tentang membaca inna lillahi...""",
            "mazhab_comparison": [
                {
                    "mazhab": "syafie",
                    "pendapat": "Wajib menutup aurat jenazah serta-merta. Sunat memejamkan mata, melurus anggota, dan mengikat rahang. Segera uruskan jenazah dalam 24 jam jika tiada uzur."
                },
                {
                    "mazhab": "hanafi",
                    "pendapat": "Wajib fardhu kifayah menutup aurat. Sunat meluruskan anggota dalam masa 1-2 jam sebelum keras (rigor mortis). Jenazah hendaklah dikebumikan sebelum Maghrib jika meninggal sebelum Zohor."
                },
                {
                    "mazhab": "maliki",
                    "pendapat": "Wajib menutup dan menjaga kehormatan jenazah. Makruh melambatkan pengebumian tanpa sebab. Namun makruh juga tergesa-gesa sehingga ahli keluarga terdekat tidak sempat hadir."
                },
                {
                    "mazhab": "hanbali",
                    "pendapat": "Wajib kifayah tutup aurat dan segerakan pengebumian. Harus melambatkan sedikit untuk menunggu ahli keluarga atau untuk kepastian kematian (beberapa jam), tetapi tidak lebih dari sehari."
                }
            ],
            "notes": "Semua mazhab sepakat perlunya menyegerakan pengurusan jenazah. Perbezaan hanya pada had masa dan kaedah. Dalam konteks Malaysia, urusan dalam 24 jam adalah praktikal.",
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        
        # 3. MEMANDIKAN JENAZAH
        {
            "id": str(uuid.uuid4()),
            "title": "Cara Memandikan Jenazah (Lengkap 4 Mazhab)",
            "category": "memandikan",
            "step_number": 3,
            "content": """PANDUAN LENGKAP MEMANDIKAN JENAZAH:

PERSIAPAN:
• Tempat: bilik tertutup, bersih, ada air mengalir
• Pemandi: Muslim, baligh, berakal, amanah
• Lelaki mandikan lelaki, perempuan mandikan perempuan
• Suami boleh mandikan isteri, isteri boleh mandikan suami
• Alatan: air suci bersih, sabun/daun bidara, kain penutup aurat

LANGKAH-LANGKAH MEMANDIKAN:

1. NIAT
   Niat memandikan jenazah kerana Allah Ta'ala

2. TUTUP AURAT
   • Tanggalkan pakaian di bawah kain penutup
   • Aurat mesti tertutup sepanjang mandian
   • Lelaki: pusat hingga lutut | Perempuan: seluruh badan kecuali muka

3. TEKAN PERUT PERLAHAN
   • Keluarkan kotoran dari perut
   • Lap dengan kain, tidak perlu basuh
   • Jika keluar najis ketika mandi, lap sahaja

4. WUDHU
   • Basuh muka, tangan, kepala (lap), kaki
   • Tidak perlu kumur dan istinsyaq (masukkan air ke hidung)
   • Jika mulut terbuka, basuh bahagian luar sahaja

5. MANDI SEBENAR (3x, 5x, atau 7x - GANJIL)

   MANDIAN PERTAMA:
   • Basuh kepala dengan sabun/daun bidara
   • Dari sebelah kanan ke kiri
   • Seluruh badan dari atas ke bawah

   MANDIAN KEDUA:
   • Ulang seperti pertama
   • Pastikan air sampai ke semua bahagian

   MANDIAN KETIGA:
   • Jika masih ada bau, tambah kapur barus sedikit
   • Mandian akhir dengan air bersih
   • (Boleh tambah ke 5x atau 7x jika perlu)

6. KERINGKAN
   • Lap dengan tuala bersih
   • Keringkan rambut
   • Sisir rambut perempuan, buat 3 jalinan letakkan di belakang

7. WANGIKAN
   • Sapukan minyak wangi atau kapur barus
   • Pada bahagian sujud: dahi, hidung, tangan, lutut, kaki
   • Boleh letak sedikit kapas berkapur barus di lubang badan

PERKARA MAKRUH:
• Cukur rambut atau potong kuku
• Sisir rambut lelaki
• Buang kumis atau janggut

JIKA SUSAH DIMANDIKAN:
• Syahid perang tidak dimandikan
• Mati terbakar teruk - tayamum sahaja
• Mati dalam musibah besar - jika khawatir bahaya, tayamum""",
            "arabic_text": "اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ وَعَافِهِ وَاعْفُ عَنْهُ",
            "translation": "Ya Allah, ampunilah dia, rahmatilah dia, sihatkanlah dia, maafkanlah dia",
            "dalil": """DALIL DARI HADIS:

1. "Mandikanlah mereka (jenazah) ganjil: 3x, 5x, atau 7x" (HR. Bukhari & Muslim)

2. "Mulailah dengan bahagian kanan" (HR. Bukhari & Muslim)

3. "Letakkan kapur barus pada mandian terakhir" (HR. Bukhari & Muslim)

4. Ummul Mukminin Aisyah r.a. berkata: "Seandainya aku tahu apa yang aku tahu sekarang, tidak akan memandikan Rasulullah melainkan isteri-isterinya sahaja" (HR. Abu Daud)""",
            "mazhab_comparison": [
                {
                    "mazhab": "syafie",
                    "pendapat": "Wajib: (1) Niat, (2) Menghilangkan najis, (3) Menyiram seluruh badan dengan air. Sunat: Ganjil (3/5/7x), mulai kanan, wudhu dahulu, gunakan bidara dan kapur barus. Air musta'mal (bekas mandi jenazah) adalah suci."
                },
                {
                    "mazhab": "hanafi",
                    "pendapat": "Fardhu kifayah mandi jenazah. Wajib menyeluruh air ke seluruh badan. Sunat 3x (wajib, sunat, nafl). Tidak perlu wudhu dahulu. Air bekas mandi jenazah adalah musta'mal (suci tapi tidak menyucikan). Boleh mandi lebih 7x jika perlu."
                },
                {
                    "mazhab": "maliki",
                    "pendapat": "Wajib kifayah. Syarat wajib: air sampai ke seluruh badan dengan niat. Sunat mulakan dengan wudhu. Tidak mesti ganjil, boleh genap juga. Daun bidara atau sabun adalah sunat. Air bekas mandi jenazah adalah suci dan menyucikan."
                },
                {
                    "mazhab": "hanbali",
                    "pendapat": "Fardhu kifayah. Cara seperti mandi hadas: niat, siram air ke seluruh badan. Wajib mulai dengan bahagian kanan. Bilangan ganjil adalah sunat. Wudhu dahulu adalah sunat muakkad. Jika keluar najis, mandian dikira sah, cukup lap sahaja."
                }
            ],
            "notes": "PERBEZAAN PENTING: Syafie (wajib niat), Hanafi (3 jenis mandian), Maliki (tidak mesti ganjil), Hanbali (wajib mulai kanan). Semua mazhab wajibkan air sampai ke seluruh badan. Di Malaysia ikut Syafie: niat wajib, ganjil, mulai kanan.",
            "created_at": datetime.now(timezone.utc).isoformat()
        },

        # 4. MENGAFANKAN
        {
            "id": str(uuid.uuid4()),
            "title": "Mengafankan Jenazah & Bilangan Kain Kafan",
            "category": "mengafan",
            "step_number": 4,
            "content": """PANDUAN KAFAN JENAZAH:

BILANGAN KAIN KAFAN:

LELAKI - 3 HELAI:
1. IZAR (kain dalam) - dari kepala hingga kaki
2. QAMIS (baju) - dari bahu hingga betis
3. LIFAFAH (kain luar) - bungkus keseluruhan

PEREMPUAN - 5 HELAI:
1. IZAR (kain dalam)
2. QAMIS (baju)
3. KHIMAR (tudung kepala)
4. HIMAR (kain dada)
5. LIFAFAH (kain luar pembungkus)

SYARAT KAIN KAFAN:
• Kain putih, bersih, tidak telus
• Boleh kain lain jika putih tiada (hijau/lain)
• Panjang: lebih tinggi dari jenazah (boleh ikat atas bawah)
• Lebar: boleh lilit dan bertindih
• Sunat: kapas atau linen
• Makruh: sutera (lelaki), kain bercorak, mahal berlebihan

CARA MENGAFANKAN LELAKI:

1. BENTANGKAN 3 KAIN
   • Lifafah (terluar) di bawah
   • Izar (tengah) di atas lifafah
   • Qamis (baju) paling atas

2. LETAKKAN JENAZAH
   • Angkat jenazah, letakkan di atas qamis
   • Pakaikan qamis dari kepala
   • Pastikan qamis tutup dari bahu ke betis

3. LILITKAN IZAR
   • Bahagian kiri izar ke kanan jenazah
   • Kemudian bahagian kanan izar ke kiri
   • Pastikan seluruh badan terbungkus

4. LILITKAN LIFAFAH
   • Bahagian kiri lifafah ke kanan
   • Bahagian kanan lifafah ke kiri
   • Lifafah bertindih dan menutup keseluruhan

5. IKAT KAFAN
   • Ikat di bahagian kepala (atas)
   • Ikat di bahagian kaki (bawah)
   • Boleh ikat 3-5 tempat (leher, pinggang, lutut)
   • Ikatan dipotong sebelum kebumian

CARA MENGAFANKAN PEREMPUAN:

1. Tambahan KHIMAR dan HIMAR
2. Khimar (tudung) untuk tutup kepala & rambut
3. Himar (kain dada) lilit di dada
4. Cara lain sama seperti lelaki
5. Rambut perempuan dijadikan 2 jalinan, letakkan di dada

KANAK-KANAK:
• Baligh: sama seperti dewasa
• Belum baligh: cukup 1 kain (lifafah sahaja)
• Bayi: boleh 1 atau 3 helai

WANGIKAN KAFAN:
• Sapukan minyak wangi atau kapur barus pada kain
• Terutama di bahagian sujud
• Boleh bubuh di dalam kafan antara lapisan

KAFAN MAHAL:
• Makruh membazir untuk kafan
• Sederhana sudah memadai
• Israf adalah bertentangan ajaran Islam""",
            "arabic_text": "كُلُّ نَفْسٍ ذَائِقَةُ الْمَوْتِ",
            "translation": "Setiap yang bernyawa akan merasai mati",
            "dalil": """DALIL BILANGAN KAFAN:

1. Hadis Aisyah r.a.:
"Rasulullah SAW dikafankan dengan 3 helai kain putih dari Yaman, tidak ada qamis dan serban" (HR. Bukhari & Muslim)

2. Hadis tentang perempuan:
"Kafankanlah perempuan dengan 5 helai kain" (HR. Abu Daud & Hakim - hasan)

3. Dari Ibnu Abbas r.a.:
"Seorang lelaki yang ihram mati... kafankanlah dia dengan 2 kain ihramnya" (HR. Bukhari & Muslim)

4. Imam Syafie dalam kitab Al-Umm menyatakan perempuan dikafankan dengan 5 helai.""",
            "mazhab_comparison": [
                {
                    "mazhab": "syafie",
                    "pendapat": "WAJIB: Lelaki 3 helai (izar, qamis, lifafah). Perempuan 5 helai (tambah khimar & himar). Kanak baligh sama dewasa. Belum baligh: 1 helai cukup. Kain putih adalah syarat wajib jika mampu."
                },
                {
                    "mazhab": "hanafi",
                    "pendapat": "WAJIB: Cukup 1 helai yang tutup seluruh badan. SUNAT: Lelaki 3 helai, Perempuan 5 helai. Qamis dikira sunat bukan wajib. Boleh kafan tanpa qamis (hanya 2 kain: izar & lifafah). Kain putih adalah sunat."
                },
                {
                    "mazhab": "maliki",
                    "pendapat": "WAJIB: Sehelai kain yang cukup menutupi. SUNAT MUAKKAD: Lelaki 3 helai, Perempuan 5 helai. Warna putih adalah sunat, boleh warna lain. Perempuan: khimar wajib, himar sunat. Qamis untuk lelaki adalah sunat."
                },
                {
                    "mazhab": "hanbali",
                    "pendapat": "WAJIB: Kafan yang menutup aurat. SUNAT: Lelaki 3 helai, Perempuan 5 helai. Boleh kurang dari ini jika keperluan (tidak mampu). Lebih dari ini makruh. Qamis lelaki dan khimar perempuan adalah sunat muakkad."
                }
            ],
            "notes": "PERBEZAAN UTAMA: Syafie mewajibkan 3/5 helai. Hanafi, Maliki, Hanbali: 1 helai cukup, 3/5 helai adalah sunat. Di Malaysia ikut Syafie. Dalam kesusahan, boleh pakai pendapat Hanafi (1 kain cukup). Semua mazhab: putih paling afdhal.",
            "created_at": datetime.now(timezone.utc).isoformat()
        },

        # 5. SOLAT JENAZAH
        {
            "id": str(uuid.uuid4()),
            "title": "Solat Jenazah - Rukun, Sunat & Perbezaan Mazhab",
            "category": "solat_jenazah",
            "step_number": 5,
            "content": """PANDUAN LENGKAP SOLAT JENAZAH:

SYARAT SAH SOLAT JENAZAH:
1. Islam (tidak solat jenazah bukan Islam)
2. Jenazah sudah dimandikan & dikafankan
3. Menghadap kiblat
4. Jenazah berada di hadapan imam/makmum
5. Menutup aurat jenazah
6. Niat di hati

RUKUN SOLAT JENAZAH (MAZHAB SYAFIE):
1. Niat di hati
2. Takbiratul Ihram (takbir pertama dengan angkat tangan)
3. Berdiri (jika mampu)
4. 4 takbir
5. Membaca Al-Fatihah
6. Membaca selawat kepada Nabi
7. Mendoakan si mati
8. Memberi salam

CARA SOLAT JENAZAH (STEP BY STEP):

1. TAKBIR PERTAMA (Takbiratul Ihram)
   • Angkat tangan, niat dalam hati
   • Niat: "Sahaja aku solat fardhu kifayah solat jenazah bagi si mati ini, makmum kepada imam, kerana Allah Ta'ala"
   • Letakkan tangan kanan atas kiri di dada

2. SELEPAS TAKBIR PERTAMA - BACA AL-FATIHAH
   • Baca Al-Fatihah lengkap dengan perlahan
   • Bismillahirrahmanirrahim...
   • Aamiin

3. TAKBIR KEDUA
   • Takbir (tanpa angkat tangan lagi)
   • Terus letakkan tangan kanan atas kiri

4. SELEPAS TAKBIR KEDUA - BACA SELAWAT
   • Allahumma solli 'ala Muhammad...
   • Boleh selawat pendek atau panjang (Ibrahimiyyah)

5. TAKBIR KETIGA
   • Takbir (tanpa angkat tangan)

6. SELEPAS TAKBIR KETIGA - DOA UNTUK SI MATI
   
   DOA JIKA LELAKI/PEREMPUAN DEWASA:
   اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ وَعَافِهِ وَاعْفُ عَنْهُ وَأَكْرِمْ نُزُلَهُ
   وَوَسِّعْ مُدْخَلَهُ وَاغْسِلْهُ بِالْمَاءِ وَالثَّلْجِ وَالْبَرَدِ
   
   "Ya Allah, ampunilah dia, rahmatilah dia, sihatkanlah dia, maafkanlah dia, muliakan tempat tinggalnya, lapangkan kuburnya, mandikan dia dengan air, salji dan embun"

   DOA JIKA KANAK-KANAK:
   اللَّهُمَّ اجْعَلْهُ فَرَطًا لِوَالِدَيْهِ وَذُخْرًا وَأَجْرًا وَشَفِيعًا مُجَابًا
   
   "Ya Allah, jadikanlah dia pendahulu bagi ibu bapanya, simpanan, pahala dan pemberi syafaat yang diterima"

7. TAKBIR KEEMPAT
   • Takbir (tanpa angkat tangan)
   • Berdoa lagi (sunat):
   
   اللَّهُمَّ لَا تَحْرِمْنَا أَجْرَهُ وَلَا تَفْتِنَّا بَعْدَهُ وَاغْفِرْ لَنَا وَلَهُ
   
   "Ya Allah, janganlah Engkau haramkan kami dari pahalanya, dan jangan Engkau fitnahkan kami selepasnya, dan ampunkanlah kami dan dia"

8. SALAM
   • Memberi salam ke kanan (wajib)
   • Assalamu'alaikum warahmatullah
   • Ke kiri (sunat)

SUSUNAN JENAZAH:
• Kepala jenazah di sebelah KANAN imam
• Kaki jenazah di sebelah KIRI imam
• Jika ramai jenazah, boleh susun sejajar
• Imam berdiri sejajar dengan tengah badan (dada)

JIKA ADA LELAKI DAN PEREMPUAN:
• Lelaki dekat dengan imam
• Perempuan di belakang lelaki
• Kanak-kanak di belakang perempuan

PERKARA SUNAT:
• Solat secara berjemaah
• Ramai lebih baik (3 saf atau lebih)
• Imam di tengah (bukan di kanan)
• Berdiri rapat & tertib
• Khusyuk & penuh hormat

PERKARA MAKRUH:
• Solat jenazah di dalam masjid (ikhtilaf)
• Duduk tanpa uzur
• Membaca dengan kuat
• Bercakap atau bergurau

BILA BOLEH QADHA SOLAT JENAZAH:
• Boleh solat jenazah di kubur sebelum 1 bulan (Syafie)
• Selepas 1 bulan, tidak lagi
• Atau sebelum tubuh reput

SOLAT GHAIB (SOLAT JENAZAH DARI JAUH):
• Harus jika ada keperluan
• Contoh: jenazah Muslim di negara lain
• Niat solat jenazah ghaib""",
            "arabic_text": "اللَّهُمَّ اغْفِرْ لِحَيِّنَا وَمَيِّتِنَا وَشَاهِدِنَا وَغَائِبِنَا وَصَغِيرِنَا وَكَبِيرِنَا وَذَكَرِنَا وَأُنْثَانَا",
            "translation": "Ya Allah, ampunilah orang yang hidup dan yang mati di kalangan kami, yang hadir dan yang tidak hadir, yang kecil dan yang besar, lelaki dan perempuan kami",
            "dalil": """DALIL SOLAT JENAZAH:

1. Hadis Nabi SAW:
"Solatkanlah jenazah yang ada di kalangan kamu" (HR. Bukhari & Muslim)

2. Hadis tentang pahala:
"Barangsiapa menyolatkan jenazah maka baginya satu qirat (pahala), dan barangsiapa mengikutinya hingga dikebumikan maka baginya dua qirat. Satu qirat sebesar gunung Uhud" (HR. Bukhari)

3. Hadis tentang 4 takbir:
"Rasulullah SAW solat jenazah dengan 4 takbir" (HR. Bukhari & Muslim)

4. Hadis tentang berdoa:
"Apabila kalian menyolatkan jenazah, maka ikhlaskanlah doa untuknya" (HR. Abu Daud & Ibn Majah)""",
            "mazhab_comparison": [
                {
                    "mazhab": "syafie",
                    "pendapat": "RUKUN 8 perkara (termasuk Al-Fatihah, selawat, doa, salam). Wajib baca Al-Fatihah. Sunat baca surah selepas Fatihah. Salam pertama (kanan) wajib, salam kedua (kiri) sunat. Angkat tangan pada takbir pertama sahaja."
                },
                {
                    "mazhab": "hanafi",
                    "pendapat": "RUKUN 3: Takbir 4x, berdiri, salam. Tidak wajib baca Fatihah atau selawat, tetapi sunat. Cukup diam selepas setiap takbir. Salam sekali ke kanan sudah cukup. Boleh angkat tangan pada setiap takbir (tidak makruh)."
                },
                {
                    "mazhab": "maliki",
                    "pendapat": "RUKUN: Takbir 4x, berdiri, niat, doa pada takbir terakhir (wajib), salam. Tidak wajib Fatihah atau selawat tetapi sunat muakkad. Doa pada takbir akhir adalah rukun. Salam ke kanan sahaja. Tidak angkat tangan kecuali takbir pertama."
                },
                {
                    "mazhab": "hanbali",
                    "pendapat": "RUKUN: Niat, berdiri, 4 takbir, Fatihah (wajib), selawat (wajib), doa untuk mayit (wajib), doa untuk muslimin (sunat), tertib, salam. Sama seperti Syafie tetapi tambah doa untuk muslimin. Angkat tangan setiap takbir (sunat muakkad)."
                }
            ],
            "notes": "PERBEZAAN UTAMA: Syafie & Hanbali wajibkan Fatihah & selawat. Hanafi & Maliki: tidak wajib, cukup takbir & salam. Hanafi & Hanbali: boleh angkat tangan setiap takbir. Malaysia ikut Syafie: Fatihah wajib, angkat tangan sekali sahaja.",
            "created_at": datetime.now(timezone.utc).isoformat()
        },

        # 6. PENGEBUMIAN
        {
            "id": str(uuid.uuid4()),
            "title": "Pengebumian Jenazah Mengikut Sunnah",
            "category": "pengebumian",
            "step_number": 6,
            "content": """PANDUAN LENGKAP PENGEBUMIAN:

PERSIAPAN KUBUR:

1. UKURAN KUBUR
   • Panjang: lebih tinggi dari jenazah (tambah 30cm)
   • Lebar: 1-1.5 meter (selesa untuk jenazah berbaring)
   • Dalam: 1.5-2 meter (sedalam dada orang tegak)
   • Arah: Utara-Selatan (jenazah mengiring menghadap kiblat)

2. JENIS KUBUR
   
   A) LAHAD (LEBIH AFDHAL) - Lubang tepi:
   • Gali lubang melintang di bahagian kanan kubur (arah kiblat)
   • Tinggi lubang: cukup untuk jenazah masuk
   • Lebar lubang: cukup untuk jenazah miring
   • Setelah jenazah diletakkan, ditutup dengan papan/batu bata
   
   B) SYAQ (ALTERNATIF) - Lubang tengah:
   • Gali lubang di tengah-tengah dasar kubur
   • Lebih dalam sedikit
   • Jenazah dikebumikan terlentang menghadap kiblat
   • Tutup dengan papan di atasnya

3. KAPAN PAKAI LAHAD/SYAQ?
   • Tanah keras & stabil: LAHAD (lebih afdhal)
   • Tanah lembut/mudah runtuh: SYAQ
   • Di Malaysia: lazimnya LAHAD

CARA PENGEBUMIAN:

1. MEMBAWA JENAZAH KE KUBUR
   • Angkat dengan hormat dan hati-hati
   • Sunat: kaki dahulu (masuk ke kawasan kubur)
   • Letakkan di tepi kubur dengan lembut

2. MENURUNKAN KE DALAM KUBUR
   • Sunat: turunkan dari arah kaki kubur
   • Diturunkan oleh lelaki (mahram untuk perempuan)
   • Bacakan: Bismillah wa 'ala millati Rasulillah
   • Turunkan dengan perlahan dan penuh hormat

3. MELETAKKAN JENAZAH (LAHAD)
   • Jenazah diletakkan MENGIRING KE KANAN
   • Menghadap KIBLAT
   • Kepala arah Utara, kaki arah Selatan (di Malaysia)
   • Muka menghadap Barat (kiblat)

4. MEMBUKA IKATAN KAFAN
   • Buka ikatan di kepala dan kaki
   • Buka selendang/pengikat muka (jika ada)
   • Kain kafan tetap ada, cuma ikatan dibuka
   • Tujuan: mudahkan proses pemulangan ke tanah

5. MENUTUP LAHAD
   • Tutup lahad dengan papan/batu bata
   • Susun rapat supaya tanah tidak masuk terus
   • Pastikan kukuh dan selamat

6. MENUTUP KUBUR DENGAN TANAH
   • Timbus dengan tanah
   • Bacakan: "Minhā khalaqnākum wa fīhā nu'īdukum"
      (Dari tanah kami ciptakan kamu, dan ke dalamnya kami kembalikan kamu)
   • Ratakan tanah
   • Tinggi tanah: sejengkal (15-20 cm) dari paras tanah
   • Bentuk: agak cembung (tidak rata betul)

7. PERCIKAN AIR
   • Sunat percik air di atas kubur selepas ditimbus
   • Supaya tanah tidak berselerak
   • Bermula dari arah kepala

8. TALQIN (MAZHAB SYAFIE)
   • Selepas selesai pengebumian
   • Orang yang bertanggungjawab membaca talqin
   • Duduk atau berdiri menghadap muka si mati
   • Bacakan talqin dengan suara sederhana

SUSUNAN JENAZAH JIKA RAMAI:
• Jika dalam kubur sama: Lelaki arah kiblat, perempuan belakang
• Kanak-kanak lebih belakang
• Jika kubur berasingan: Sama sahaja cara pengebumian

DOA KETIKA MASUKKAN KE KUBUR:
بِسْمِ اللَّهِ وَعَلَى مِلَّةِ رَسُولِ اللَّهِ

"Dengan nama Allah dan di atas agama Rasulullah"

DOA KETIKA TIMBUS TANAH:
مِنْهَا خَلَقْنَاكُمْ وَفِيهَا نُعِيدُكُمْ وَمِنْهَا نُخْرِجُكُمْ تَارَةً أُخْرَى

"Dari tanah kami ciptakan kamu, ke dalamnya kami kembalikan kamu, dan darinya kami keluarkan kamu sekali lagi"

TALQIN (Contoh ringkas):
يَا عَبْدَ اللَّهِ ابْنَ أَمَةِ اللَّهِ اذْكُرْ مَا خَرَجْتَ عَلَيْهِ مِنَ الدُّنْيَا
شَهَادَةَ أَنْ لَا إِلَهَ إِلَّا اللَّهُ وَأَنَّ مُحَمَّدًا رَسُولُ اللَّهِ

"Wahai hamba Allah anak hamba Allah, ingatlah apa yang kamu keluar (mati) dari dunia: Syahadat bahawa tiada tuhan melainkan Allah dan bahawasanya Muhammad itu pesuruh Allah..."

PERKARA SUNAT SELEPAS PENGEBUMIAN:
• Duduk sebentar di tepi kubur
• Bacakan Al-Quran (Yasin, Fatihah, dsb)
• Berdoa untuk si mati dan semua muslimin
• Berzikir dan istighfar

PERKARA MAKRUH/HARAM:
• Duduk atau pijak kubur
• Bina bangunan atau kubah mewah di atas kubur
• Letak gambar atau ukiran
• Bunga dan karangan (khilaf ulama - sebaiknya elakkan)
• Pekik atau ratap dengan kuat
• Berkumpul ramai tanpa tujuan yang baik

TANDA/NISAN KUBUR:
• Boleh letak tanda mudah (batu kecil)
• Tulis nama dan tarikh (mudah mengenal)
• Jangan besar, mewah atau hiasan berlebihan
• Tujuan: mudahkan ziarah ahli keluarga""",
            "arabic_text": "مِنْهَا خَلَقْنَاكُمْ وَفِيهَا نُعِيدُكُمْ وَمِنْهَا نُخْرِجُكُمْ تَارَةً أُخْرَى",
            "translation": "Dari tanah kami ciptakan kamu, ke dalamnya kami kembalikan kamu, dan darinya kami keluarkan kamu sekali lagi",
            "dalil": """DALIL PENGEBUMIAN:

1. Al-Quran Surah Taha ayat 55:
"Dari tanah (tanah) itu Kami jadikan kamu, dan ke dalamnya Kami kembalikan kamu, dan dari padanya Kami keluarkan kamu sekali lagi"

2. Hadis tentang Lahad:
"Lahad adalah untuk kami (lebih baik), dan syaq adalah untuk selain kami" (HR. At-Tirmizi & An-Nasa'i)

3. Hadis tentang meletakkan jenazah:
"Letakkan dia (jenazah) berbaring mengiring ke arah kiblat" (HR. Al-Hakim)

4. Hadis tentang talqin (khilaf):
Dalam hadis disebutkan Rasulullah SAW mengajar talqin selepas pengebumian (HR. Thabarani - dhaif menurut sebahagian ulama)

5. Rasulullah SAW turunkan jenazah dari arah kaki (HR. Ibn Majah)""",
            "mazhab_comparison": [
                {
                    "mazhab": "syafie",
                    "pendapat": "SUNAT talqin selepas pengebumian. Lahad lebih afdhal dari syaq. Jenazah diletakkan mengiring kanan menghadap kiblat. Buka ikatan kafan. Tutup lahad dengan papan. Sunat percik air. Boleh nisan ringkas. Angkat kubur sejengkal."
                },
                {
                    "mazhab": "hanafi",
                    "pendapat": "Tidak sunat talqin (ditolak oleh jumhur Hanafiah). Lahad dan syaq sama sahaja. Mengiring kanan menghadap kiblat. Ikatan dibuka. Makruh keras bina di atas kubur. Makruh letak bunga. Nisan dibenarkan untuk tanda."
                },
                {
                    "mazhab": "maliki",
                    "pendapat": "Talqin hanya ketika sakit, tidak selepas mati. Lahad lebih baik. Menghadap kiblat. Kubur tidak perlu tinggi, boleh rata dengan tanah. Makruh nisan yang besar. Makruh bina masjid atau tempat solat di kubur."
                },
                {
                    "mazhab": "hanbali",
                    "pendapat": "Tidak ada talqin selepas kubur dalam mazhab ini (ikut jumhur). Lahad lebih utama. Cara sama seperti Syafie. Haram bina kubah, bangunan atau hiasan mewah. Diharuskan nisan ringkas. Makruh letak bunga."
                }
            ],
            "notes": "PERBEZAAN UTAMA: Talqin selepas kubur (Syafie sunat, Hanafi/Maliki/Hanbali tidak). Nisan (Syafie & Hanafi boleh ringkas, Hanbali makruh berlebihan). Lahad vs Syaq (Syafie lebih afdhal lahad, Hanafi sama). Di Malaysia ikut Syafie: talqin dibaca.",
            "created_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    return guides


def get_comprehensive_prayers():
    """Return comprehensive prayers data"""
    
    prayers = [
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Ketika Orang Sakit",
            "arabic_text": "اللَّهُمَّ رَبَّ النَّاسِ، أَذْهِبِ الْبَأْسَ، اشْفِ أَنْتَ الشَّافِي، لَا شِفَاءَ إِلَّا شِفَاؤُكَ، شِفَاءً لَا يُغَادِرُ سَقَمًا",
            "transliteration": "Allahumma Rabban-nas, adz-hibil-ba's, isyfi antasy-syafi, la syifa'a illa syifa'uk, syifa'an la yughadiru saqama",
            "translation": "Ya Allah, Tuhan sekalian manusia, hilangkanlah penyakit, sembuhkanlah, Engkaulah Yang Maha Menyembuhkan, tidak ada kesembuhan melainkan kesembuhan dari-Mu, kesembuhan yang tidak meninggalkan penyakit.",
            "category": "sakit"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Apabila Orang Meninggal",
            "arabic_text": "إِنَّا لِلَّهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ، اللَّهُمَّ أْجُرْنِي فِي مُصِيبَتِي وَأَخْلِفْ لِي خَيْرًا مِنْهَا",
            "transliteration": "Inna lillahi wa inna ilaihi raji'un, Allahumma ujurni fi musibati wa akhlif li khairan minha",
            "translation": "Sesungguhnya kami adalah milik Allah dan kepada-Nya kami kembali. Ya Allah, berilah aku pahala dalam musibahku ini dan gantikanlah untukku yang lebih baik darinya.",
            "category": "kematian"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Untuk Si Mati (Lelaki)",
            "arabic_text": "اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ وَعَافِهِ وَاعْفُ عَنْهُ وَأَكْرِمْ نُزُلَهُ وَوَسِّعْ مُدْخَلَهُ وَاغْسِلْهُ بِالْمَاءِ وَالثَّلْجِ وَالْبَرَدِ وَنَقِّهِ مِنَ الْخَطَايَا كَمَا نَقَّيْتَ الثَّوْبَ الْأَبْيَضَ مِنَ الدَّنَسِ وَأَبْدِلْهُ دَارًا خَيْرًا مِنْ دَارِهِ وَأَهْلًا خَيْرًا مِنْ أَهْلِهِ وَزَوْجًا خَيْرًا مِنْ زَوْجِهِ وَأَدْخِلْهُ الْجَنَّةَ وَأَعِذْهُ مِنْ عَذَابِ الْقَبْرِ وَعَذَابِ النَّارِ",
            "transliteration": "Allahummaghfir lahu warhamhu wa 'afihi wa'fu 'anhu wa akrim nuzulahu wa wassi' mudkhalahu waghsilhu bil-ma'i wath-thalji wal-barad wa naqqihi minal-khataya kama naqqaitas-tsawbal-abyada minad-danas wa abdilhu daran khairan min darihi wa ahlan khairan min ahlihi wa zawjan khairan min zawjihi wa adkhilhul-jannata wa a'idh-hu min 'adzabil-qabri wa 'adzabin-nar",
            "translation": "Ya Allah, ampunilah dia, rahmatilah dia, sihatkanlah dia, maafkanlah dia, muliakanlah tempatnya, lapangkanlah kuburnya, mandikanlah dia dengan air, salji dan embun, bersihkanlah dia dari kesalahan sebagaimana Engkau bersihkan pakaian putih dari kotoran, gantikanlah untuknya rumah yang lebih baik dari rumahnya, keluarga yang lebih baik dari keluarganya, pasangan yang lebih baik dari pasangannya, masukkan dia ke dalam syurga dan lindungilah dia dari azab kubur dan azab neraka.",
            "category": "jenazah"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Untuk Si Mati (Perempuan)",
            "arabic_text": "اللَّهُمَّ اغْفِرْ لَهَا وَارْحَمْهَا وَعَافِهَا وَاعْفُ عَنْهَا وَأَكْرِمْ نُزُلَهَا وَوَسِّعْ مُدْخَلَهَا وَاغْسِلْهَا بِالْمَاءِ وَالثَّلْجِ وَالْبَرَدِ وَنَقِّهَا مِنَ الْخَطَايَا كَمَا نَقَّيْتَ الثَّوْبَ الْأَبْيَضَ مِنَ الدَّنَسِ",
            "transliteration": "Allahummaghfir laha warhamha wa 'afiha wa'fu 'anha wa akrim nuzulaha wa wassi' mudkhalaha waghsilha bil-ma'i wath-thalji wal-barad wa naqqiha minal-khataya kama naqqaitas-tsawbal-abyada minad-danas",
            "translation": "Ya Allah, ampunilah dia, rahmatilah dia, sihatkanlah dia, maafkanlah dia, muliakanlah tempatnya, lapangkanlah kuburnya, mandikanlah dia dengan air, salji dan embun, bersihkanlah dia dari kesalahan sebagaimana Engkau bersihkan pakaian putih dari kotoran.",
            "category": "jenazah"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Untuk Kanak-Kanak Yang Meninggal",
            "arabic_text": "اللَّهُمَّ اجْعَلْهُ فَرَطًا وَذُخْرًا لِوَالِدَيْهِ وَشَفِيعًا مُجَابًا، اللَّهُمَّ ثَقِّلْ بِهِ مَوَازِينَهُمَا وَأَعْظِمْ بِهِ أُجُورَهُمَا وَأَلْحِقْهُ بِصَالِحِ الْمُؤْمِنِينَ وَاجْعَلْهُ فِي كَفَالَةِ إِبْرَاهِيمَ وَقِهِ بِرَحْمَتِكَ عَذَابَ الْجَحِيمِ",
            "transliteration": "Allahummaj'alhu faratan wa dzukhran li walidayhi wa syafi'an mujaba, Allahumma tsaqqil bihi mawaziinahuma wa a'zhim bihi ujurahuma wa alhiqhu bi shalihil-mu'minin waj'alhu fi kafalati Ibrahima wa qihi birahmatika 'adzabal-jahim",
            "translation": "Ya Allah, jadikanlah dia pendahulu dan simpanan bagi kedua ibu bapanya, pemberi syafaat yang diterima. Ya Allah, beratkan dengan sebabnya timbangan kebaikan mereka, besarkan dengan sebabnya pahala mereka, pertemukan dia dengan orang-orang mukmin yang soleh, jadikan dia dalam jagaan Nabi Ibrahim, dan lindungilah dia dengan rahmat-Mu dari azab neraka.",
            "category": "jenazah"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Selepas Solat Jenazah",
            "arabic_text": "اللَّهُمَّ اغْفِرْ لِحَيِّنَا وَمَيِّتِنَا وَشَاهِدِنَا وَغَائِبِنَا وَصَغِيرِنَا وَكَبِيرِنَا وَذَكَرِنَا وَأُنْثَانَا، اللَّهُمَّ مَنْ أَحْيَيْتَهُ مِنَّا فَأَحْيِهِ عَلَى الْإِسْلَامِ وَمَنْ تَوَفَّيْتَهُ مِنَّا فَتَوَفَّهُ عَلَى الْإِيمَانِ، اللَّهُمَّ لَا تَحْرِمْنَا أَجْرَهُ وَلَا تَفْتِنَّا بَعْدَهُ",
            "transliteration": "Allahummaghfir lihayyin a wa mayyitina wa syahidina wa gha'ibina wa saghirina wa kabirina wa dzakarina wa untsana, Allahumma man ahyaitahu minna fa ahyihi 'alal-islam wa man tawaffaitahu minna fatawaffahu 'alal-iman, Allahumma la tahrimna ajrahu wa la taftinna ba'dahu",
            "translation": "Ya Allah, ampunilah orang yang hidup dan yang mati di kalangan kami, yang hadir dan yang tidak hadir, yang kecil dan yang besar, lelaki dan perempuan kami. Ya Allah, sesiapa yang Engkau hidupkan di kalangan kami maka hidupkanlah dia di atas Islam, dan sesiapa yang Engkau wafatkan di kalangan kami maka wafatkanlah dia di atas iman. Ya Allah, janganlah Engkau haramkan kami dari pahalanya dan jangan Engkau fitnah kami selepasnya.",
            "category": "jenazah"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Ziarah Kubur",
            "arabic_text": "السَّلَامُ عَلَيْكُمْ دَارَ قَوْمٍ مُؤْمِنِينَ، وَإِنَّا إِنْ شَاءَ اللَّهُ بِكُمْ لَاحِقُونَ، نَسْأَلُ اللَّهَ لَنَا وَلَكُمُ الْعَافِيَةَ، يَرْحَمُ اللَّهُ الْمُسْتَقْدِمِينَ مِنَّا وَالْمُسْتَأْخِرِينَ",
            "transliteration": "Assalamu 'alaikum dara qaumin mu'minin, wa inna in sya'Allahu bikum lahiqun, nas-alullaha lana wa lakumul 'afiyah, yarhamullahul-mustaqdimina minna wal-musta'khirin",
            "translation": "Salam sejahtera ke atas kamu penghuni kubur dari kalangan orang-orang mukmin. Sesungguhnya kami insya Allah akan menyusul kamu. Kami mohon kepada Allah keselamatan untuk kami dan untuk kamu. Semoga Allah merahmati orang-orang yang terdahulu dan yang terkemudian di kalangan kami.",
            "category": "ziarah"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Takziah Kepada Ahli Keluarga",
            "arabic_text": "إِنَّ لِلَّهِ مَا أَخَذَ وَلَهُ مَا أَعْطَى وَكُلُّ شَيْءٍ عِنْدَهُ بِأَجَلٍ مُسَمًّى فَلْتَصْبِرْ وَلْتَحْتَسِبْ",
            "transliteration": "Inna lillahi ma akhaza wa lahu ma a'ta, wa kullu syai'in 'indahu bi ajalin musamma, faltashbir waltahtasib",
            "translation": "Sesungguhnya milik Allah apa yang Dia ambil dan milik-Nya apa yang Dia beri, dan segala sesuatu di sisi-Nya ada waktu yang telah ditentukan. Maka bersabarlah dan mohonlah pahala (dari Allah).",
            "category": "takziah"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Bacaan Talqin Lengkap Ketika Pengebumian",
            "arabic_text": "يَا عَبْدَ اللهِ ابْنَ أَمَةِ اللهِ، يَا فُلَانُ ابْنَ فُلَانَةَ، اُذْكُرِ الْعَهْدَ الَّذِي خَرَجْتَ عَلَيْهِ مِنَ الدُّنْيَا: شَهَادَةَ أَنْ لَا إِلٰهَ إِلَّا اللهُ وَأَنَّ مُحَمَّدًا رَسُولُ اللهِ، وَأَنَّ الْجَنَّةَ حَقٌّ، وَأَنَّ النَّارَ حَقٌّ، وَأَنَّ الْبَعْثَ حَقٌّ، وَأَنَّ السَّاعَةَ آتِيَةٌ لَا رَيْبَ فِيهَا، وَأَنَّ اللهَ يَبْعَثُ مَنْ فِي الْقُبُورِ. وَأَنَّكَ رَضِيتَ بِاللهِ رَبًّا، وَبِالْإِسْلَامِ دِينًا، وَبِمُحَمَّدٍ صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ نَبِيًّا، وَبِالْقُرْآنِ إِمَامًا، وَبِالْكَعْبَةِ قِبْلَةً، وَبِالْمُؤْمِنِينَ إِخْوَانًا. اللَّهُمَّ ثَبِّتْهُ بِالْقَوْلِ الثَّابِتِ فِي الْحَيَاةِ الدُّنْيَا وَفِي الْآخِرَةِ",
            "transliteration": "Ya 'Abdallahi ibna amatillah, ya fulanu ibna fulanah, udzkuril-'ahda-lladzi kharajta 'alayhi minad-dunya: syahadatu an la ilaha illallahu wa anna Muhammadan Rasulullah, wa annal-jannata haqqun, wa annan-nara haqqun, wa annal-ba'tsa haqqun, wa annas-sa'ata atiyatun la rayba fiha, wa annallaha yab'atsu man fil-qubur. Wa annaka radhita billahi rabban, wa bil-Islami dinan, wa bi Muhammadin shallallahu 'alayhi wa sallama nabiyyan, wa bil-Qur'ani imaman, wa bil-Ka'bati qiblatan, wa bil-mu'minina ikhwanan. Allahumma tsabbithu bil-qawlits-tsabiti fil-hayatid-dunya wa fil-akhirah",
            "translation": "Wahai hamba Allah anak hamba Allah, wahai fulan anak si fulanah, ingatlah perjanjian yang kamu keluar (mati) dari dunia: Syahadat bahawa tiada tuhan melainkan Allah dan bahawasanya Muhammad itu Rasulullah, dan bahawa syurga itu benar, dan neraka itu benar, dan hari berbangkit itu benar, dan hari kiamat itu datang tidak ada keraguan padanya, dan sesungguhnya Allah membangkitkan orang-orang yang di dalam kubur. Dan sesungguhnya kamu redha dengan Allah sebagai Tuhan, dengan Islam sebagai agama, dengan Muhammad shallallahu 'alayhi wasallam sebagai Nabi, dengan Al-Quran sebagai imam, dengan Kaabah sebagai kiblat, dan dengan orang-orang mukmin sebagai saudara. Ya Allah, tetapkanlah dia dengan perkataan yang tetap di dunia dan di akhirat.",
            "category": "jenazah"
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Doa Ketika Menutup Kubur Dengan Tanah",
            "arabic_text": "بِسْمِ اللهِ وَعَلَى مِلَّةِ رَسُولِ اللهِ، مِنْهَا خَلَقْنَاكُمْ وَفِيهَا نُعِيدُكُمْ وَمِنْهَا نُخْرِجُكُمْ تَارَةً أُخْرَى",
            "transliteration": "Bismillahi wa 'ala millati Rasulillah, minha khalaqnakum wa fiha nu'idukum wa minha nukhrijukum taratan ukhra",
            "translation": "Dengan nama Allah dan di atas agama Rasulullah. Dari tanah kami ciptakan kamu, ke dalamnya kami kembalikan kamu, dan darinya kami keluarkan kamu sekali lagi.",
            "category": "jenazah"
        }
    ]
    
    return prayers


def get_malaysia_locations():
    """Return sample locations in Malaysia"""
    
    locations = [
        # Kuala Lumpur
        {
            "id": str(uuid.uuid4()),
            "name": "Masjid Negara",
            "type": "masjid",
            "address": "Jalan Perdana, 50480 Kuala Lumpur",
            "latitude": 3.1412,
            "longitude": 101.6917,
            "phone": "03-26937784",
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Masjid Wilayah Persekutuan",
            "type": "masjid",
            "address": "Jalan Duta, 50480 Kuala Lumpur",
            "latitude": 3.1728,
            "longitude": 101.6564,
            "phone": "03-62010600",
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Masjid Jamek Sultan Abdul Samad",
            "type": "masjid",
            "address": "Jalan Tun Perak, 50050 Kuala Lumpur",
            "latitude": 3.1477,
            "longitude": 101.6953,
            "phone": "03-26983757",
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Masjid Al-Syakirin KLCC",
            "type": "masjid",
            "address": "Asy-Syakirin Mosque, KLCC, Kuala Lumpur",
            "latitude": 3.1578,
            "longitude": 101.7117,
            "phone": "03-23823274",
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Tanah Perkuburan Islam Jalan Loke Yew",
            "type": "cemetery",
            "address": "Jalan Loke Yew, 55200 Kuala Lumpur",
            "latitude": 3.1340,
            "longitude": 101.7130,
            "phone": None,
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Tanah Perkuburan Islam Sungai Besi",
            "type": "cemetery",
            "address": "Sungai Besi, 57100 Kuala Lumpur",
            "latitude": 3.0738,
            "longitude": 101.7002,
            "phone": None,
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Tanah Perkuburan Islam Bukit Kiara",
            "type": "cemetery",
            "address": "Jalan Bukit Kiara, 60000 Kuala Lumpur",
            "latitude": 3.1693,
            "longitude": 101.6397,
            "phone": None,
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        # Selangor
        {
            "id": str(uuid.uuid4()),
            "name": "Masjid Sultan Salahuddin Abdul Aziz Shah",
            "type": "masjid",
            "address": "Persiaran Masjid, 40000 Shah Alam, Selangor",
            "latitude": 3.0733,
            "longitude": 101.5185,
            "phone": "03-55121951",
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Masjid Al-Hidayah, Petaling Jaya",
            "type": "masjid",
            "address": "Jalan 1/108C, Sungai Way, 47300 Petaling Jaya",
            "latitude": 3.0897,
            "longitude": 101.5852,
            "phone": None,
            "created_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "name": "Tanah Perkuburan Islam Shah Alam",
            "type": "cemetery",
            "address": "Seksyen 21, 40300 Shah Alam, Selangor",
            "latitude": 3.0434,
            "longitude": 101.5496,
            "phone": None,
            "created_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    return locations
