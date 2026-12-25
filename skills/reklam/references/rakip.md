# Rakip taraması

**Çıktı:** `rakip/YYYY-AA-GG.json` + `rakip/YYYY-AA-GG.md`. Haftada bir, aynı ülke ve aynı süzgeçle.

## 1. Topla

`ads_library_search` ile her sayfayı `page_ids` üzerinden ayrı ayrı ara. Dönüş kısa olabilir (başlık, başlangıç tarihi, önizleme bağlantısı); metin ve video için önizlemeye bakmak gerekir.

**Sonuç boşsa "reklam vermiyor" yazma.** Önce reklam verdiği bilinen bir sayfayla dene. O da boşsa ülke kapsamı sorunu vardır: kullanıcıya söyle, tarayıcıda Reklam Kütüphanesi sayfasını açıp birlikte bakın ve `kaynak` alanına `elle` yaz.

Sayfadaki etkin reklamların hepsi alındıysa `tam_liste: true`, sınırda kaldıysa `false`. Fark hesabı buna dayanır.

## 2. Her reklamı etiketle

- **bicim:** video / görsel / karusel
- **kanca:** ilk cümle ya da ilk karede olan şey (kısa tarif, tam metin değil)
- **aci:** fiyat, kanıt, korku, kolaylık, statü, aciliyet, merak…
- **teklif**, **cta**, **acilis** (gittiği sayfa)

Göremediğin alanı boş bırak.

Dosya biçimi:

```json
{"tarih": "2026-12-25", "ulke": "TR", "kaynak": "ads_library_search",
 "sayfalar": [{"page_id": "123", "ad": "Sayfa", "tam_liste": true,
   "reklamlar": [{"id": "1", "baslangic": "2026-12-01", "bicim": "video", "aci": "kanıt",
                  "kanca": "", "teklif": "", "cta": "", "acilis": "", "baglanti": ""}]}]}
```

## 3. Karşılaştır

```
reklam fark <müşteri>
```

Son iki taramayı karşılaştırır: yeni, süren, kaybolan, kaç gündür yayında.

## 4. Oku

1. **Kalabalık:** herkesin söylediği şey. Burada fark yaratmak zor.
2. **Boşluk:** müşterinin haklı olarak söyleyebildiği, kimsenin söylemediği şey.
3. **Uzun yaşayan:** 30 günü geçen reklamlar. "İşe yarıyor olabilir" işaretidir, kanıt değil.
4. **Yeni deneme:** bu hafta çıkan açı ve teklifler.

Rapor en fazla bir sayfa: tablo, üç bulgu, **denenecek üç fikir**. Her fikir hangi gözleme dayandığını yazar.
