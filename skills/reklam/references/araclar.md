# Resmî Meta araçları

Bağlantı: `https://mcp.facebook.com/ads`. Bu sayfa `sepivip/meta-ads-skill` notlarından (Temmuz 2026) ve Meta belgelerinden derlendi; **bu repoda canlı doğrulanmadı**. Aracın kendi şeması ve hata iletisi bu sayfadan üstündür.

## Kurulum sırası

| Adım | Araç | Tuzak |
|---|---|---|
| 1 | `ads_get_ad_accounts` | `is_ads_mcp_enabled`, `is_queryable`, `has_payment_method`, `currency` kontrol et. **Hesap adını kullanıcıya doğrulat**, yanlış müşteride kampanya açma |
| 2 | `ads_get_ad_account_pages` | Facebook Sayfası zorunlu |
| 3 | `ads_creative_upload_image` | Yalnız herkese açık adres kabul eder, yerel dosya yüklenmez. Dosyayı dışarı koymak onay ister; gerekirse kullanıcı Reklam Yöneticisi'ne yükler |
| 4 | `ads_create_campaign` | `buying_type: AUCTION` zorunlu. Bütçe **kuruş** cinsinden (250 TL = 25000). Toplam bütçede `campaign_stop_time` gerekir |
| 5 | `ads_create_ad_set` | `targeting` bir **JSON metnidir**. Bütçe kampanyadaysa burada bütçe alanı verilmez |
| 6 | `ads_create_creative` | Düz alanlar: `page_id`, `image_hash`/`video_id`, `link_url`, `message`, `headline`, `call_to_action_type`. `object_story_spec` kurma |
| 7 | `ads_create_ad` | Ad alanı `ad_name`; `creative` JSON metni: `"{\"creative_id\":\"...\"}"` |
| 8 | `ads_get_ad_preview` | `preview_url` kullanıcıya verilir |

Yayına alma (`ads_activate_entity`) kullanılmaz; kullanıcı Reklam Yöneticisi'nden yapar.

## Hedefleme

Bir noktanın çevresi:

```json
{"geo_locations":{"custom_locations":[{"latitude":39.92,"longitude":32.85,"radius":10,"distance_unit":"kilometer"}]},"age_min":25,"age_max":55}
```

Yaş sınırı kesin olsun istenirse `"targeting_automation":{"advantage_audience":0}` eklenir. Hariç tutma: `excluded_custom_audiences`.

## Ölçüm

- `ads_get_ad_entities`: `date_preset` **ya da** `time_range` gerekir. Düzey `campaign`, `adset`, `ad`.
- Alan adları: `name`, `amount_spent`, `actions:link_click`, `cost_per_link_click`, `results`, `cost_per_result`, `frequency`.
- Çağrı başına tek `breakdowns`.

## Rakip arama

`ads_library_search`: `search_terms`, `page_ids` ya da `countries` (iki harf, liste). Bir seferde en çok 50 kayıt. Kaynak üçüncü taraf, şemadan doğrula.

## Hata olursa

- "socket connection was closed": bir kez yeniden dene.
- Oluştururken INTERNAL: **önce listele**, oluşmuş olabilir; körlemesine tekrar etme.
- "gradually rolled out": özellik bu hesapta kapalı. Onsuz devam et, kullanıcıya söyle.

## Sonradan düzenleme

- Bütçeyi bir seferde %20'den çok oynatmak öğrenmeyi sıfırlayabilir.
- Aynı saatte 4'ten çok bütçe değişikliği seti kilitleyebilir.
- Çalışan sete yeni kreatif eklemek yerine seti kopyalayıp orada dene.
- Kopyalanan kampanyada atıf penceresini kontrol et, sessizce değişebilir.
