# Meta Reklam Sistemi

Medya ajansları için Claude Code üzerinde çalışan bir reklam düzeni: sayfa bazlı rakip analizi, hedef kitle analizi, reklam analizi, kampanya taslağı ve müşteri raporu.

Kampanyayı hazırlar ve **duraklatılmış** olarak kurar. Yayına alma ve bütçe değişikliği insanda kalır.

## Mantık

```mermaid
flowchart LR
  K[Müşteri kartı] --> R[Rakip taraması]
  K --> H[Kitle analizi]
  K --> A[Reklam analizi]
  R --> P[Kampanya taslağı]
  H --> P
  A --> P
  P --> D{Plan denetimi}
  D -- KALDI --> P
  D -- GEÇTİ --> O[Senin onayın]
  O --> M[Meta'da duraklatılmış kampanya]
  M --> Y[Yayına sen alırsın]
  Y --> A
  A --> Z[Müşteri raporu]
```

Bir akışın çıktısı sonrakinin girdisidir. Sistem üç parçadan oluşur:

| Parça | Görevi |
|---|---|
| **Skill** (`skills/reklam`) | Claude'a her akışta neyi, hangi sırayla yapacağını söyler |
| **`reklam` komutu** (`bin/reklam`) | Hesap ve denetimi yapar. Ağa çıkmaz, ek paket istemez |
| **Yayın kilidi** (`kancalar/`) | Claude'un reklamı yayına almasını, bütçe değiştirmesini ve silmesini engeller |

Meta verisi, Meta'nın kendi bağlantısından gelir (`https://mcp.facebook.com/ads`). Tarayıcıda giriş yapılır; anahtar ya da token gerekmez.

## Kurulum

Gerekenler: Claude Code, Python 3, macOS ya da Linux.

```bash
./kurulum.sh --kanca --mcp
```

Önce ne yapacağını görmek için `--kuru` ekle. Kurulum repoya sembolik bağ kurar, bu yüzden klasörü sonra taşıma. Ardından Claude Code'da `/mcp` ile `meta-ads` girişini yap.

## Kullanım

Claude'a normal cümleyle yaz:

- "Yeni reklam müşterisi aç: …"
- "Rakiplerini tara, geçen haftaya göre ne değişmiş?"
- "Bu müşterinin hedef kitlesini çıkar"
- "Son 30 günün reklamlarını analiz et"
- "Bu bilgilerle kampanya hazırla"
- "Aylık raporu yaz"

Aynı işin elle yapılan kısımları:

| Komut | Ne yapar |
|---|---|
| `reklam yeni "Ad"` | Müşteri klasörü açar |
| `reklam durum [müşteri]` | Neyin hazır, neyin eksik olduğunu gösterir |
| `reklam fark <müşteri>` | Son iki rakip taramasını karşılaştırır: yeni, süren, kaybolan |
| `reklam metrik veri.csv --hedef-maliyet 120` | Tıklama oranı, maliyet, sıklık ve harcama payını hesaplar |
| `reklam plan-kontrol <müşteri> plan.json` | Planı denetler: bütçe, hedef, üç ayrı açı, test ölçütü |

Kurmadan, kurgusal örnek müşteriyle dene:

```bash
REKLAM_VERI=ornek bin/reklam fark kahve-ornegi
```

## Müşteri verisi

Veri bu repoda durmaz. Varsayılan yer `~/Documents/reklam-musterileri`; `REKLAM_VERI` ile değiştirilir. Komut, repo içine müşteri açmayı reddeder.

```text
<müşteri>/
  musteri.json      hedef, bütçe, bölge, rakipler
  kitle.md          hedef kitle
  rakip/            tarihli taramalar
  analiz/           reklam analizleri
  kampanya/         planlar
  rapor/            müşteri raporları
```

## Yayın kilidi

| İşlem | Sonuç |
|---|---|
| Okuma, rakip arama, rapor | Serbest |
| Duraklatılmış kampanya oluşturma | Kilit karışmaz. Plan onayını skill ister |
| Yayına alma, öne çıkarma, bütçe değişikliği, silme | Engellenir |
| Tanınmayan yazma aracı | Kullanıcıya sorulur |

Kilit yalnız Meta reklam araçlarına (`ads_…`) bakar. Tarayıcıdan ya da başka bir bağlantıdan yapılan işlemi görmez.

## Sınırlar

- **Canlı Meta hesabıyla henüz denenmedi.** Yerel komutlar, kilit ve kurulum testli; Meta araçlarının adları ve davranışı belgelerden ve üçüncü taraf notlarından alındı.
- Meta bağlantısı açık beta. Bazı özellikler her hesapta açık olmayabilir; Türkiye kapsamı doğrulanmadı.
- Rakibin harcaması, sonucu ve hedef kitlesi görünmez. Sistem bunları tahmin etmez.
- Reklam Kütüphanesi betikle kazınmaz. Bağlantı yoksa veri elle girilir.

## Geliştirme

Her commit'ten önce:

```bash
./dogrula.sh
```

Yararlanılan açık kaynaklar: [THIRD_PARTY.md](THIRD_PARTY.md). Bu repo için henüz lisans seçilmedi; seçilene kadar tüm hakları saklıdır.
