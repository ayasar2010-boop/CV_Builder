# ═══════════════════════════════════════════════════════════════════
#  CONTENT — EN / TR / DEMO
#  cv.py bu dosyadan CONFIG['language'] anahtarıyla içerik çeker.
#  Paragraph XML kuralı: & → &amp;  |  < → &lt;
# ═══════════════════════════════════════════════════════════════════

CONTENT = {

    # ──────────────────────────────────────────────────────────────
    'en': {
        'photo_path' : 'Ben_Foto.jpg',
        'initials'   : 'AYE',
        'qr_path'    : 'qrcode_aliyasarerdogan.com.png',
        'qr_label'   : 'aliyasarerdogan.com',

        'name_sidebar'  : 'Ali Yaşar<br/>Erdoğan',
        'title_sidebar' : 'Electrical &amp; Electronics<br/>Engineer',
        'name_main'     : 'Ali Yaşar Erdoğan',
        'title_main'    : 'Embedded Systems &amp; R&amp;D Engineer',

        'labels': {
            'contact'    : 'CONTACT',
            'skills'     : 'TECHNICAL SKILLS',
            'languages'  : 'LANGUAGES',
            'portfolio'  : 'PORTFOLIO',
            'summary'    : 'PROFESSIONAL SUMMARY',
            'experience' : 'WORK EXPERIENCE',
            'projects'   : 'KEY R&amp;D PROJECTS',
            'education'  : 'EDUCATION',
        },

        'contact': [
            'Ankara, Turkiye',
            'aliyasarerdogan.com',
            'linkedin.com/in/ali-yasar-erdogan',
        ],

        'skills': [
            ('Embedded',   'STM32 · ESP32 · PIC · ATmega'),
            ('Languages',  'C · C++ · Python · MATLAB · Asm'),
            ('Hardware',   'KiCad · LTspice · PCB Layout'),
            ('Protocols',  'UART · SPI · I2C · CAN-Bus'),
            ('Industrial', 'CNC · UPS · Siemens 840D'),
            ('Control',    'PID · FOC · BLDC · EMC/EMI'),
        ],

        'lang_items': [
            'Turkish — Native',
            'English — Full Professional',
            '(YDS: 80)',
        ],

        'summary': (
            'Electrical &amp; Electronics Engineer with hands-on experience in industrial '
            'maintenance, aviation security systems, R&amp;D, and site engineering. '
            'Specializes in embedded firmware (STM32, ESP32), PCB design (KiCad), power '
            'electronics, and control theory. Actively contributing to TÜBİTAK-funded '
            'space-technology projects (ADCS, Reaction Wheel). Proven ability to deliver '
            'technical solutions for X-ray inspection systems, medical laser devices, and '
            'satellite attitude-control hardware.'
        ),

        'jobs': [
            {
                'role': 'Unit Manager — Facility &amp; Maintenance',
                'co'  : 'Pi Makina  |  03/2024 – Present  |  Ankara',
                'pts' : [
                    'Manage maintenance team for UPS, transformers, compressors, and CNC machines.',
                    'Root-cause analysis and fault correction on Siemens 840D / Simodrive 611 servo systems.',
                ],
            },
            {
                'role': 'Aviation Security Coordinator',
                'co'  : 'DHL Express  |  12/2021 – 03/2024  |  İstanbul',
                'pts' : [
                    'Managed RA3 and local security protocols; supervised X-ray operator performance.',
                    'Maintenance schedules and calibration of X-ray security devices.',
                ],
            },
            {
                'role': 'R&amp;D Engineer',
                'co'  : 'Omesis Medikal Sistemleri  |  06/2021 – 12/2021  |  Ankara',
                'pts' : [
                    'Development and prototyping of medical YAG laser devices; international technical support.',
                ],
            },
            {
                'role': 'Site Engineer',
                'co'  : 'AREMPA Uluslararası  |  05/2018 – 06/2021  |  Ankara',
                'pts' : [
                    'Installation and board-level troubleshooting for Rapiscan WTMD and X-ray systems.',
                    'Delivered cargo X-ray inspection projects at five border gate locations.',
                ],
            },
        ],

        'projects': [
            {
                'name': 'TÜBİTAK — Attitude Determination &amp; Control System (ADCS)',
                'date': '10/2024 – 02/2026  |  Spacrol',
                'pts' : [
                    'End-to-end PCB design (schematic &amp; layout) and embedded firmware on STM32.',
                    'Web UI for real-time monitoring &amp; control; power and battery-charging system design.',
                ],
            },
            {
                'name': 'TÜBİTAK — Space-Qualified Reaction Wheel (R&amp;D)',
                'date': '02/2026 – Present  |  Spacrol',
                'pts' : [
                    'Radiation- &amp; thermal-tolerant 3-phase BLDC motor driver; FOC firmware development.',
                    'EMI/EMC strategy, thermal derating, and PCB harness compliance.',
                ],
            },
            {
                'name': 'High-Sensitivity VLF Metal Detector',
                'date': '06/2025 – Present  |  Personal R&amp;D',
                'pts' : [
                    'Custom VLF detector: H-Bridge TX coil driver + Sallen-Key active filter signal chain.',
                ],
            },
            {
                'name': 'Multi-Band RF Transceiver — "Pentrix"',
                'date': 'Freelance  |  SxS Teknoloji',
                'pts' : [
                    'ESP32-S3 + CC1101 handheld device; custom multi-layer PCB with GPS &amp; power management.',
                ],
            },
        ],

        'education': {
            'degree'     : 'B.Sc. Electrical &amp; Electronics Engineering',
            'institution': 'Atılım University  |  2012 – 2020  |  Full Scholarship',
        },
    },

    # ──────────────────────────────────────────────────────────────
    'tr': {
        'photo_path' : 'Ben_Foto.jpg',
        'initials'   : 'AYE',
        'qr_path'    : 'qrcode_aliyasarerdogan.com.png',
        'qr_label'   : 'aliyasarerdogan.com',

        'name_sidebar'  : 'Ali Yaşar<br/>Erdoğan',
        'title_sidebar' : 'Elektrik-Elektronik<br/>Mühendisi',
        'name_main'     : 'Ali Yaşar Erdoğan',
        'title_main'    : 'Gömülü Sistemler &amp; Ar-Ge Mühendisi',

        'labels': {
            'contact'    : 'İLETİŞİM',
            'skills'     : 'TEKNİK BECERİLER',
            'languages'  : 'DİLLER',
            'portfolio'  : 'PORTFOLYO',
            'summary'    : 'PROFESYONEL ÖZET',
            'experience' : 'İŞ DENEYİMİ',
            'projects'   : 'TEMEL AR-GE PROJELERİ',
            'education'  : 'EĞİTİM',
        },

        'contact': [
            'Ankara, Türkiye',
            'aliyasarerdogan.com',
            'linkedin.com/in/ali-yasar-erdogan',
        ],

        'skills': [
            ('Gömülü',      'STM32 · ESP32 · PIC · ATmega'),
            ('Diller',      'C · C++ · Python · MATLAB · Asm'),
            ('Donanım',     'KiCad · LTspice · PCB Tasarımı'),
            ('Protokoller', 'UART · SPI · I2C · CAN-Bus'),
            ('Endüstriyel', 'CNC · UPS · Siemens 840D'),
            ('Kontrol',     'PID · FOC · BLDC · EMC/EMI'),
        ],

        'lang_items': [
            'Türkçe — Anadil',
            'İngilizce — İş Düzeyi',
            '(YDS: 80)',
        ],

        'summary': (
            'Endüstriyel bakım, havacılık güvenlik sistemleri, Ar-Ge ve saha mühendisliği '
            'alanlarında deneyimli Elektrik-Elektronik Mühendisi. Gömülü yazılım (STM32, ESP32), '
            'PCB tasarımı (KiCad), güç elektroniği ve kontrol teorisi konularında uzmanlaşmıştır. '
            'TÜBİTAK destekli uzay teknolojisi projelerine (ADCS, Reaksiyon Çarkı) aktif katkı '
            'sağlamaktadır. X-ışını muayene sistemleri, medikal lazer cihazları ve uydu yönelim '
            'kontrol donanımı alanlarında kanıtlanmış teknik çözüm üretme yetkinliğine sahiptir.'
        ),

        'jobs': [
            {
                'role': 'Birim Müdürü — Tesis &amp; Bakım',
                'co'  : 'Pi Makina  |  03/2024 – Günümüz  |  Ankara',
                'pts' : [
                    'UPS, trafo, kompresör ve CNC tezgahları için bakım ekibinin yönetimi.',
                    'Siemens 840D / Simodrive 611 servo sistemlerinde kök neden analizi ve arıza giderme.',
                ],
            },
            {
                'role': 'Havacılık Güvenlik Koordinatörü',
                'co'  : 'DHL Express  |  12/2021 – 03/2024  |  İstanbul',
                'pts' : [
                    'RA3 ve yerel güvenlik protokollerinin yönetimi; X-ışını operatörü denetimi.',
                    'X-ışını güvenlik cihazlarının bakım takvimleri ve kalibrasyon süreçleri.',
                ],
            },
            {
                'role': 'Ar-Ge Mühendisi',
                'co'  : 'Omesis Medikal Sistemleri  |  06/2021 – 12/2021  |  Ankara',
                'pts' : [
                    'Medikal YAG lazer cihazlarının geliştirilmesi ve prototiplenmesi; uluslararası teknik destek.',
                ],
            },
            {
                'role': 'Saha Mühendisi',
                'co'  : 'AREMPA Uluslararası  |  05/2018 – 06/2021  |  Ankara',
                'pts' : [
                    'Rapiscan WTMD ve X-ışını sistemlerinin kurulumu ve kart seviyesinde arıza giderme.',
                    'Beş sınır kapısında kargo X-ışını muayene projelerinin teslimi.',
                ],
            },
        ],

        'projects': [
            {
                'name': 'TÜBİTAK — Yönelim Belirleme &amp; Kontrol Sistemi (ADCS)',
                'date': '10/2024 – 02/2026  |  Spacrol',
                'pts' : [
                    'Uçtan uca PCB tasarımı (şematik &amp; yerleşim) ve STM32 üzerinde gömülü yazılım.',
                    'Gerçek zamanlı izleme &amp; kontrol Web Arayüzü; güç ve pil şarj sistemi tasarımı.',
                ],
            },
            {
                'name': 'TÜBİTAK — Uzay Nitelikli Reaksiyon Çarkı (Ar-Ge)',
                'date': '02/2026 – Günümüz  |  Spacrol',
                'pts' : [
                    'Radyasyon &amp; ısıya dayanıklı 3 fazlı BLDC motor sürücüsü; FOC yazılım geliştirme.',
                    'EMI/EMC stratejisi, termal derating ve PCB kablo demeti uyumu.',
                ],
            },
            {
                'name': 'Yüksek Hassasiyetli VLF Metal Dedektörü',
                'date': '06/2025 – Günümüz  |  Kişisel Ar-Ge',
                'pts' : [
                    'Özel VLF dedektörü: H-Köprüsü TX bobin sürücüsü + Sallen-Key aktif filtre sinyal zinciri.',
                ],
            },
            {
                'name': 'Çok Bantlı RF Alıcı-Verici — "Pentrix"',
                'date': 'Serbest Çalışma  |  SxS Teknoloji',
                'pts' : [
                    'ESP32-S3 + CC1101 el cihazı; GPS &amp; güç yönetimi entegreli özel çok katmanlı PCB.',
                ],
            },
        ],

        'education': {
            'degree'     : 'Lisans — Elektrik-Elektronik Mühendisliği',
            'institution': 'Atılım Üniversitesi  |  2012 – 2020  |  Tam Burslu',
        },
    },

    # ──────────────────────────────────────────────────────────────
    'demo': {
        'photo_path' : '',          # boş → placeholder çizilir
        'initials'   : 'JD',
        'qr_path'    : '',
        'qr_label'   : 'johndoe.dev',

        'name_sidebar'  : 'John<br/>Doe',
        'title_sidebar' : 'Electrical &amp; Electronics<br/>Engineer',
        'name_main'     : 'John Doe',
        'title_main'    : 'Embedded Systems &amp; R&amp;D Engineer',

        'labels': {
            'contact'    : 'CONTACT',
            'skills'     : 'TECHNICAL SKILLS',
            'languages'  : 'LANGUAGES',
            'portfolio'  : 'PORTFOLIO',
            'summary'    : 'PROFESSIONAL SUMMARY',
            'experience' : 'WORK EXPERIENCE',
            'projects'   : 'KEY R&amp;D PROJECTS',
            'education'  : 'EDUCATION',
        },

        'contact': [
            'john.doe@example.com',
            '+1 555 000 0000',
            'San Francisco, CA',
            'johndoe.dev',
            'linkedin.com/in/johndoe',
        ],

        'skills': [
            ('Embedded',   'STM32 · ESP32 · PIC · ATmega'),
            ('Languages',  'C · C++ · Python · MATLAB · Asm'),
            ('Hardware',   'KiCad · LTspice · PCB Layout'),
            ('Protocols',  'UART · SPI · I2C · CAN-Bus'),
            ('Industrial', 'CNC · UPS · PLCs'),
            ('Control',    'PID · FOC · BLDC · EMC/EMI'),
        ],

        'lang_items': [
            'English — Native',
            'Spanish — Intermediate',
        ],

        'summary': (
            'Electrical &amp; Electronics Engineer with extensive experience in embedded systems, '
            'hardware design, and R&amp;D. Specializes in firmware development (STM32, ESP32), '
            'PCB design (KiCad), power electronics, and control theory. Proven track record of '
            'delivering reliable technical solutions across industrial automation, medical devices, '
            'and security systems.'
        ),

        'jobs': [
            {
                'role': 'Senior Hardware Engineer',
                'co'  : 'Acme Electronics  |  03/2024 – Present  |  San Francisco, CA',
                'pts' : [
                    'Lead hardware design and validation for next-generation IoT sensor platforms.',
                    'Root-cause analysis and fault isolation on embedded control systems.',
                ],
            },
            {
                'role': 'Embedded Systems Engineer',
                'co'  : 'TechCore Systems  |  12/2021 – 03/2024  |  Austin, TX',
                'pts' : [
                    'Developed real-time firmware for industrial motor controllers (STM32, FOC).',
                    'Maintained EMC/EMI compliance across product lines.',
                ],
            },
            {
                'role': 'R&amp;D Engineer',
                'co'  : 'Nexus Robotics  |  06/2021 – 12/2021  |  Boston, MA',
                'pts' : [
                    'Prototyped and tested actuator driver boards for collaborative robot arms.',
                ],
            },
            {
                'role': 'Field Engineer',
                'co'  : 'Vertex Engineering  |  05/2018 – 06/2021  |  Chicago, IL',
                'pts' : [
                    'Installation and board-level troubleshooting for industrial X-ray inspection systems.',
                    'Delivered turnkey projects at five client sites across the Midwest.',
                ],
            },
        ],

        'projects': [
            {
                'name': 'Satellite Attitude Control System (ADCS)',
                'date': '10/2024 – 02/2026  |  Research Lab',
                'pts' : [
                    'End-to-end PCB design and embedded firmware development on STM32.',
                    'Web UI for real-time telemetry; power and battery-charging system design.',
                ],
            },
            {
                'name': 'Space-Qualified BLDC Motor Controller',
                'date': '02/2026 – Present  |  Research Lab',
                'pts' : [
                    'Radiation-tolerant 3-phase BLDC driver with Field-Oriented Control firmware.',
                    'EMI/EMC management and thermal derating for space environment.',
                ],
            },
            {
                'name': 'VLF Metal Detector (Personal R&amp;D)',
                'date': '06/2025 – Present',
                'pts' : [
                    'Custom VLF detector: H-Bridge TX coil driver + Sallen-Key active filter chain.',
                ],
            },
            {
                'name': 'Multi-Band RF Transceiver',
                'date': 'Freelance Project',
                'pts' : [
                    'ESP32-S3 + CC1101 handheld device; custom multi-layer PCB with GPS &amp; power management.',
                ],
            },
        ],

        'education': {
            'degree'     : 'B.Sc. Electrical &amp; Electronics Engineering',
            'institution': 'State Technical University  |  2012 – 2020  |  Full Scholarship',
        },
    },
}
