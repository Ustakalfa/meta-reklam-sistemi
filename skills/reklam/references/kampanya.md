# Kampanya taslağı

**Çıktı:** `kampanya/<ad>.json` + okunur özet. Girdi: kart, son rakip taraması, `kitle.md`, varsa son analiz. Eksik varsa söyle, yerine varsayım koyduysan işaretle.

## 1. Karar

- **Tek hedef**, tek ölçüm olayı. Piksel yoksa satış hedefi seçme; mesaj, form ya da trafik düşün.
- **Sade yapı:** 1 kampanya, 1–2 reklam seti, 3 reklam. Küçük bütçeyi bölmek öğrenmeyi yavaşlatır.
- **Bütçe:** günlük tutar × gün, karttaki aylık bütçeyi aşmaz. Bu bütçeyle beklenen sonuç sayısını yaz; test için azsa söyle.

## 2. Üç kreatif, üç ayrı açı

Aynı açının üç rengi test değildir. Her biri için: açı, söz kancası (en çok 10 kelime), **kare 0'da olan olay**, ana metin, başlık, eylem düğmesi, iddianın kanıtı.

Görüntü kuralları: ilk 2 saniyede logo, siyah ya da giriş kartı yok; ilk 1,5 saniyede görsel değişim; sessiz izleyen de vaadi anlar; dikey 9:16.

## 3. Test

Tek değişken, ne kadar süreceği, hangi sayıya bakılacağı, **durdurma ve devam ölçütü** baştan yazılır.

## 4. Denetle

```
reklam plan-kontrol <müşteri> <plan.json>
```

KALDI varsa düzelt. GEÇTİ olmadan Meta'da hiçbir şey oluşturma.

## 5. Onay ve kurulum

Kullanıcıya özet göster: hedef, kitle, bütçe, tarih, üç kreatif. **Bu plana** açık onay gelince `araclar.md` sırasıyla duraklatılmış kur. Sonunda her reklamın önizleme bağlantısını ver. Yayına alma kullanıcıdadır; kilit bu aracı zaten engeller.
