# 🎯 Profesyonel CV Görsel Tasarım Promptu

> **Amaç:** Klinik/Saha Araştırma Koordinatörü pozisyonu için kurumsal, modern ve uluslararası standartlarda bir CV şablonu tasarlamak.

---

## 📐 1. Genel Düzen ve Grid (Izgara) Sistemi

### Sayfa Yapısı
- **Boyut:** A4 (210 × 297 mm)
- **Kenar Boşlukları:** Üst: 20 mm | Alt: 15 mm | Sol: 18 mm | Sağ: 18 mm
- **Felsefe:** Minimalist, "nefes alan" bir tasarım. İçerik yoğunluğu asla %65'i geçmemeli; kalan alan bilinçli whitespace olarak bırakılmalı. Sıkışık metin bloklarından kesinlikle kaçınılmalı.

### Kolon Yapısı — İki Seçenek

| Özellik | Seçenek A — Asimetrik Çift Kolon | Seçenek B — Tek Kolon, Üst Bant |
|---|---|---|
| **Sol Sidebar** | Genişlik: sayfa genişliğinin **%28–30**'u | Yok |
| **Sidebar Arka Plan** | Koyu lacivert gradient (`#0D2137` → `#1A3A5C`) | — |
| **Ana İçerik Alanı** | Sayfa genişliğinin **%70–72**'si, beyaz zemin | Tam genişlik, beyaz zemin |
| **Üst Bant** | Sidebar'ın üst kısmında isim ve iletişim | Sayfa üstünde **60–70 mm** yüksekliğinde renkli bant |
| **Kolon Ayırıcı** | 0.5 pt kalınlığında, `%15` opaklıkta dikey çizgi | Bant altında 2 pt kalınlığında vurgu rengi çizgi |

> **Tercih notu:** Sidebar versiyonu daha "cesur" ve modern bir izlenim yaratır; tek kolon versiyonu ATS (Applicant Tracking System) uyumluluğu açısından daha güvenlidir.

---

## 🔤 2. Tipografi ve Görsel Hiyerarşi

### Font Ailesi Seçimi
- **Birincil Font (Başlıklar):** `Montserrat` veya `Inter` — Geometrik, güçlü karakterli Sans-Serif
- **İkincil Font (Gövde):** `Source Sans Pro` veya `Nunito Sans` — Yüksek okunaklığa sahip, göz yormayan Sans-Serif
- **Yedek (Fallback):** `Helvetica Neue`, `Arial`

### Hiyerarşi Tablosu

| Element | Boyut | Ağırlık | Renk | Ek Stil |
|---|---|---|---|---|
| **Ad Soyad (H1)** | 28–32 pt | **ExtraBold (800)** | `#FFFFFF` (sidebar'da) veya `#1B2A4A` (beyaz zeminde) | Sayfanın en baskın öğesi; letter-spacing: **0.5 px** |
| **Unvan (H2)** | 12–14 pt | Regular (400) veya Medium (500) | Vurgu rengi `#4A90E2` | İsmin hemen altında, arada **4 mm** boşluk |
| **Bölüm Başlığı (H3)** | 11–12 pt | **Bold (700)** | `#1A5276` | `ALL CAPS` · letter-spacing: **2.5 px** · altında 0.75 pt vurgu renginde ayırıcı çizgi, çizginin genişliği başlığın **%40**'ı kadar |
| **İş Pozisyonu / Okul Adı** | 11 pt | **SemiBold (600)** | `#2C3E50` | — |
| **Kurum Adı** | 10.5 pt | Medium (500) · *italic* | `#5D6D7E` | Pozisyonun hemen altında |
| **Tarih & Konum** | 9.5–10 pt | Regular (400) | `#7F8C8D` | Sağa hizalı (right-aligned), pozisyon ile aynı satırda |
| **Gövde Metni (Body)** | 10–10.5 pt | Regular (400) | `#333333` | line-height: **1.55** · Asla tam siyah (`#000000`) kullanılmamalı |
| **Madde İşaretleri (Bullets)** | 10 pt | Regular (400) | `#444444` | Sol margin: **12 mm** girinti · İşaret: ince kısa tire `–` veya `▸` (küçük üçgen) |

> **Kritik kural:** Sayfada en fazla **iki font ailesi** kullanılmalı. Daha fazlası görsel kirliliğe yol açar.

---

## 🎨 3. Renk Paleti

### Ana Palet

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   ██████  Koyu Lacivert (Primary)        #1A5276           │
│   ██████  Çelik Mavisi (Accent)          #4A90E2           │
│   ██████  Kömür Grisi (Ana Metin)        #2C3E50           │
│   ██████  Orta Gri (İkincil Metin)       #5D6D7E           │
│   ██████  Açık Gri (Tarih/Konum)         #7F8C8D           │
│   ██████  Kırık Beyaz (Arka Plan)        #F8F9FA           │
│   ██████  Saf Beyaz (İçerik Alanı)       #FFFFFF           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Renk Kullanım Kuralları

| Renk | Nerede Kullanılır? | Nerede Kullanılmaz? |
|---|---|---|
| **Koyu Lacivert** `#1A5276` | Sidebar arka planı, bölüm başlıkları, ayırıcı çizgiler | Gövde metninde (çok ağır durur) |
| **Çelik Mavisi** `#4A90E2` | Unvan, ikonlar, link rengi, beceri çubukları dolgusu | Uzun metin bloklarında |
| **Kömür Grisi** `#2C3E50` | Ad soyad (beyaz zeminde), gövde metni | Arka plan olarak |
| **Kırık Beyaz** `#F8F9FA` | Ana içerik alanı arka planı, alternatif bölüm şeritleri | — |

> **Sektör notu:** Sağlık ve araştırma sektörü için lacivert-mavi tonlar *güven, yetkinlik ve profesyonellik* çağrışımı yapar. Kırmızı, turuncu gibi sıcak tonlardan kaçınılmalı.

---

## 🧩 4. Görsel Elementler ve Detaylar

### İletişim Bilgileri İkonları
- **Stil:** Monoline (tek çizgi), stroke-only, vektörel SVG ikonlar
- **Boyut:** 12 × 12 px (baskıda ~4 mm)
- **Renk:** Sidebar'da `#FFFFFF` (%80 opaklık) | Beyaz zeminde `#4A90E2`
- **İkon seti:** Lucide Icons veya Feather Icons tercih edilmeli
- **Kullanılacak ikonlar:**
  - 📞 `phone` — Telefon numarası
  - ✉️ `mail` — E-posta adresi
  - 🔗 `linkedin` — LinkedIn profil linki
  - 📍 `map-pin` — Konum / Şehir

### Tarih ve Konum Hizalaması
```
┌────────────────────────────────────────────────────────┐
│                                                        │
│  Klinik Araştırma Koordinatörü          Oca 2022 – Günümüz  │
│  XYZ İlaç A.Ş. · İstanbul                             │
│    – Faz III klinik çalışmalarda hasta takibi…         │
│    – Monitörizasyon ziyaretleri sırasında…             │
│                                                        │
└────────────────────────────────────────────────────────┘
       ◄── Sol hizalı ──►              ◄── Sağ hizalı ──►
```
- **Pozisyon:** Sol hizalı, SemiBold
- **Tarih aralığı:** Sağ hizalı, Regular, `#7F8C8D`
- **Kurum ve şehir:** Pozisyonun altında, italic, `#5D6D7E`
- Bu düzen göz taramasını (F-pattern reading) destekler.

### Madde İşaretleri (Bullet Points)
- Standart yuvarlak nokta (`•`) **kullanılmamalı**
- Tercih edilen stiller:
  - `–` İnce kısa tire (en dash) — en minimal seçenek
  - `▸` Küçük sağ üçgen — modern ve dinamik
  - `›` Tek chevron — zarif
- Madde metni, işaret simgesinden **6 px** boşluk ile başlamalı
- Her madde arasında **3–4 mm** dikey boşluk bırakılmalı

### Beceri Çubukları (Opsiyonel)
- Dil veya teknik beceriler için ince progress bar kullanılabilir
- **Çubuk yüksekliği:** 4 px, köşeler yuvarlatılmış (border-radius: 2 px)
- **Dolgu rengi:** `#4A90E2` | **Arka plan:** `#E8ECF1`
- Alternatif: Çubuk yerine **etiket (tag/badge)** sistemi — küçük yuvarlak köşeli kutucuklar içinde beceri isimleri

---

## 📏 5. Boşluk (Spacing) Sistemi

| Bağlam | Boşluk Değeri |
|---|---|
| Bölümler arası (Deneyim → Eğitim) | **16–20 mm** |
| Bölüm başlığı → ilk içerik | **6–8 mm** |
| İş deneyimi blokları arası | **10–12 mm** |
| Pozisyon başlığı → kurum adı | **2 mm** |
| Kurum adı → ilk madde işareti | **4 mm** |
| Madde işaretleri arası | **3–4 mm** |
| İletişim ikonları arası (yatay dizilimde) | **8–10 mm** |

> **Altın kural:** Boşluktan asla korkma. Boşluk = nefes = profesyonellik.

---

## 🖨️ 6. Baskı ve Dijital Uyumluluk

- **Çözünürlük:** Tüm görseller minimum 300 DPI
- **Renk modu:** CMYK (baskı için) ve RGB (dijital paylaşım için) iki versiyon
- **Dosya formatları:** PDF/A (arşiv), PDF (paylaşım), PNG (önizleme)
- **Font gömme (embedding):** Tüm fontlar PDF içine gömülmeli; alıcının bilgisayarında font yüklü olmasa bile tasarım bozulmamalı
- **Dosya boyutu:** Optimize edilmiş, tercihen **500 KB** altında

---

## ✅ 7. Son Kontrol Listesi

- [ ] İsim sayfanın en baskın ve ilk fark edilen öğesi mi?
- [ ] Göz, sayfayı F-pattern ile rahatça tarayabiliyor mu?
- [ ] Üçten fazla farklı font boyutu kullanılmadı mı?
- [ ] Renkler ikiden fazla ton içermiyor mu (nötr tonlar hariç)?
- [ ] Tüm hizalamalar tutarlı mı? (sol kenarlar, sağ tarihler)
- [ ] Yeterli whitespace var mı? Sayfa "sıkışık" hissettirmiyor mu?
- [ ] Tek sayfa sınırı aşılmadı mı? (Deneyimli adaylar için max 2 sayfa)
- [ ] Baskıda ve ekranda okunabilirlik test edildi mi?
- [ ] ATS yazılımları tarafından okunabilir yapıda mı?

---

*Bu prompt, bir tasarımcıya, yapay zekâ görsel oluşturma aracına (Midjourney, DALL·E, Figma AI vb.) veya bir UI/UX uzmanına doğrudan verilebilir. Ayrıca ReportLab, WeasyPrint veya LaTeX gibi araçlarla programatik CV oluşturma sürecinde referans doküman olarak kullanılabilir.*