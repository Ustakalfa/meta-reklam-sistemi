# Hedef kitle analizi

**Çıktı:** `kitle.md` — en fazla 3 kitle.

Meta hazır bir "kitle raporu" vermiyor. Dört kaynak birleştirilir, her bulgunun yanına kaynağı yazılır:

| Kaynak | Ne söyler | Nasıl |
|---|---|---|
| Kendi reklam sonuçları | Kim sonuç getirdi | `ads_get_ad_entities`, çağrı başına tek `breakdowns`: yaş, cinsiyet, platform, yerleşim |
| Mevcut kitleler | Elde ne var | `ads_get_ad_account_custom_audiences` |
| Müşterinin yorum ve mesajları | Hangi sözle anlatıyorlar | Kullanıcının verdiği dışa aktarım; isim, telefon çıkarılır |
| Rakip mesajları | Pazar kime konuşuyor | Son rakip taraması; hedefleme tahmindir |

## Her kitle için

- **Kim, hangi anda:** yaş aralığı değil durum. "Cuma akşamı yer arayan dört kişilik arkadaş grubu" gibi.
- **Acı** · **istek** · **itiraz** — müşterinin kendi kelimeleriyle, birer tane
- **Vaat:** kanıtlanabilir tek cümle
- **Meta'da karşılığı:** bölge, yaş, özel/benzer kitle, hariç tutulacaklar
- **Güven:** veri / kısmen veri / varsayım

## Dikkat

- Kırılımda pahalı görünen dilimi otomatik kapatma; nedeni `analiz.md` içinde.
- Dar ilgi alanı yığmak yerine geniş kitle + net mesajla başla. Ayrımı kreatif yapar. İlgi alanı kimliği uydurma.
- Varsayılan Advantage+ kitlede yaş sınırı öneridir; kesin sınır gerekiyorsa `araclar.md`.
- Sağlık, din, etnik köken, siyasi görüş, cinsel yönelim, maddi sıkıntı üzerinden kişiye seslenme ("Diyabet hastası mısın?"). Meta reddeder.
- Konut, iş, kredi ilanlarında özel reklam kategorisi kısıtları vardır; hedeflemeden önce sor.
- Müşteri listesi yüklemek kişisel veri işidir: izin/KVKK dayanağı ve kullanıcı onayı olmadan yapılmaz.
