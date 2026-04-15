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
            'summary'    : 'ÖZET',
            'experience' : 'İŞ DENEYİMİ',
            'projects'   : 'AR-GE PROJELERİ',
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
            'İngilizce — İleri',
            '(YDS: 80)',
        ],

        'summary': (
            'Elektrik-Elektronik Mühendisiyim; kariyerim boyunca endüstriyel bakım, havacılık '
            'güvenliği, Ar-Ge ve saha projeleri gibi farklı disiplinlerde çalıştım. '
            'Gömülü yazılım (STM32, ESP32), PCB tasarımı (KiCad) ve güç elektroniği '
            'benim için hem meslek hem tutku. TÜBİTAK destekli ADCS ve Reaksiyon Tekeri '
            'projelerinde aktif rol alırken freelance ve kişisel Ar-Ge projeleriyle de '
            'teknik sınırlarımı genişletmeye devam ediyorum.'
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
                'name': 'TÜBİTAK — Uzay Nitelikli Reaksiyon Tekeri (Ar-Ge)',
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
                'date': 'Freelance  |  SxS Teknoloji',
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
        'title_sidebar' : 'Customer Service<br/>Specialist',
        'name_main'     : 'John Doe',
        'title_main'    : 'Customer Experience &amp; Support Specialist',

        'labels': {
            'contact'    : 'CONTACT',
            'skills'     : 'SKILLS',
            'languages'  : 'LANGUAGES',
            'portfolio'  : 'PORTFOLIO',
            'summary'    : 'PROFESSIONAL SUMMARY',
            'experience' : 'WORK EXPERIENCE',
            'projects'   : 'ACHIEVEMENTS',
            'education'  : 'EDUCATION',
        },

        'contact': [
            'john.doe@example.com',
            '+1 555 000 0000',
            'Chicago, IL',
            'johndoe.dev',
            'linkedin.com/in/johndoe',
        ],

        'skills': [
            ('CRM Tools',    'Salesforce · Zendesk · HubSpot'),
            ('Communication','Active Listening · Conflict Resolution'),
            ('Support',      'Ticketing · SLA Management · Escalation'),
            ('Languages',    'English · Spanish'),
            ('Reporting',    'Excel · Google Sheets · Power BI'),
            ('Soft Skills',  'Empathy · Patience · Team Collaboration'),
        ],

        'lang_items': [
            'English — Native',
            'Spanish — Professional',
        ],

        'summary': (
            'Customer service professional with over six years of experience in B2B and B2C '
            'support environments. Known for turning difficult interactions into positive outcomes '
            'through clear communication and genuine empathy. Comfortable handling high-volume '
            'queues, training new team members, and collaborating with product teams to close '
            'the feedback loop between customers and the business.'
        ),

        'jobs': [
            {
                'role': 'Senior Customer Success Manager',
                'co'  : 'Brightwave SaaS  |  03/2024 – Present  |  Chicago, IL',
                'pts' : [
                    'Own post-sale relationships for 80+ enterprise accounts; maintain 97% retention rate.',
                    'Run quarterly business reviews and coordinate onboarding for new clients.',
                ],
            },
            {
                'role': 'Customer Support Team Lead',
                'co'  : 'Shopline Commerce  |  06/2021 – 03/2024  |  Remote',
                'pts' : [
                    'Led a team of 12 agents; reduced average handle time by 22% through process redesign.',
                    'Implemented Zendesk macros and tagging system that cut duplicate tickets by 35%.',
                ],
            },
            {
                'role': 'Customer Support Specialist',
                'co'  : 'Orion Telecom  |  09/2019 – 06/2021  |  Austin, TX',
                'pts' : [
                    'Handled 80+ inbound contacts daily via phone, chat, and email.',
                    'Consistently ranked in top 10% for CSAT scores across the department.',
                ],
            },
            {
                'role': 'Front Desk Associate',
                'co'  : 'Grand View Hotel  |  05/2017 – 09/2019  |  Chicago, IL',
                'pts' : [
                    'Managed check-in/check-out for 200-room property; resolved guest complaints on the spot.',
                ],
            },
        ],

        'projects': [
            {
                'name': 'Self-Service Knowledge Base Overhaul',
                'date': '2023  |  Shopline Commerce',
                'pts' : [
                    'Rewrote 120+ help articles; deflected 18% of inbound tickets within 90 days of launch.',
                ],
            },
            {
                'name': 'New Agent Onboarding Program',
                'date': '2022  |  Shopline Commerce',
                'pts' : [
                    'Built a 4-week structured onboarding curriculum; reduced ramp time from 8 to 5 weeks.',
                ],
            },
            {
                'name': 'Customer Feedback Loop Initiative',
                'date': '2024  |  Brightwave SaaS',
                'pts' : [
                    'Channelled recurring customer pain points to product team; 3 features shipped in 6 months.',
                ],
            },
            {
                'name': 'CSAT Recovery Playbook',
                'date': 'Side Project',
                'pts' : [
                    'Documented a repeatable process for recovering detractor accounts; adopted by two other teams.',
                ],
            },
        ],

        'education': {
            'degree'     : 'B.A. Business Administration — Marketing',
            'institution': 'Midwest State University  |  2013 – 2017',
        },
    },
}
