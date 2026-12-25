# Reklam analizi

**Çıktı:** `analiz/YYYY-AA-GG.md`. Veri `ads_get_ad_entities` ile ya da Reklam Yöneticisi dışa aktarımıyla (CSV) gelir.

```
reklam metrik veri.csv --hedef-maliyet 120
```

Komut CTR, CPC, CPM, sonuç başı maliyet, sıklık ve harcama payını hesaplar, veri azsa söyler.

## Sıra

1. **Ölçüm doğru mu?** Piksel/dönüşüm bozuksa gerisi yanıltır (`ads_get_dataset_quality`, `ads_get_errors`). Burada takılırsan dur, bunu raporla.
2. **Hangi düzeyde bakılır?** Kampanya bütçesi (CBO) varsa kampanya; yoksa reklam seti. Tek reklam ya da tek yerleşim üzerinden hüküm verme.
3. **Öğrenme bitti mi?** Son önemli düzenlemeden sonraki 7 günde yaklaşık 50 sonuç yoksa bulgu "ön bulgu"dur.
4. **Eğilim:** son 7 gün ile önceki 7 gün. Günlük %20–30 oynama olağandır.
5. **Teşhis:**

| Belirti | Önce şuna bak |
|---|---|
| Gösterim var, tıklama az | Kanca, ilk kare, teklif |
| Tıklama var, sonuç az | Açılış sayfası, teklif uyumu, ölçüm |
| Sıklık yükseliyor, CTR düşüyor | Kreatif yorgunluğu |
| Bütçe harcanmıyor | Kitle darlığı, çakışan setler, teklif tavanı |
| CPM arttı, CTR aynı | Açık artırma, dönem |

6. **Tek sıradaki hamle.** Aynı anda birçok şeyi değiştirme; neyin işe yaradığı anlaşılmaz.

## Kırılım tuzağı

Sistem *ortalama* değil *sıradaki sonucun* maliyetini düşürmeye çalışır. Ortalaması pahalı görünen dilim, ucuz dilim tükendiği için bütçe alıyor olabilir. Yalnız kırılım tablosuna bakıp dilim kapatmayı önerme; denenecek varsayım olarak yaz.

## Yazım

Her bulgu: **gözlem → kanıt (sayı, dönem) → yorum → güven**. "Tıklama" derken bağlantı tıklaması mı toplam tıklama mı belirt. Sabit "iyi CTR" sayısı kullanma; hesabın kendi ortancasıyla kıyasla. Meta'nın fırsat puanı bir satıcı önerisidir, hesap sağlığı değildir.
