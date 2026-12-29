Last updated: 2026-12-08

# مكتبة siegeapi للغة APL

مكتبة siegeapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `siegeapi`.

## التثبيت

```
عمار مكتبة تحميل siegeapi
```

أو من داخل مشروعك:

```apl
استورد siegeapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `siegeapi`، فلازم تكون متسطبة:

```
pip install siegeapi
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 72، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيجيبي_افتراضي_إحصاءات_افتراضي_إحصاءات` | `siegeapi.default_stats.DefaultStats` | دالة |
| `سيجيبي_اوث_اوث` | `siegeapi.auth.Auth` | دالة |
| `سيجيبي_اوث_اوث_أغلق` | `siegeapi.auth.Auth.close` | دالة |
| `سيجيبي_اوث_اوث_جلب` | `siegeapi.auth.Auth.get` | دالة |
| `سيجيبي_اوث_اوث_جلب_باسيك_توكين` | `siegeapi.auth.Auth.get_basic_token` | دالة |
| `سيجيبي_اوث_اوث_جلب_بلير` | `siegeapi.auth.Auth.get_player` | دالة |
| `سيجيبي_اوث_اوث_جلب_بلير_باتش` | `siegeapi.auth.Auth.get_player_batch` | دالة |
| `سيجيبي_اوث_اوث_جلب_سيسيون` | `siegeapi.auth.Auth.get_session` | دالة |
| `سيجيبي_اوث_اوث_حمّل_كريدس` | `siegeapi.auth.Auth.load_creds` | دالة |
| `سيجيبي_اوث_اوث_ريفريش_سيسيون` | `siegeapi.auth.Auth.refresh_session` | دالة |
| `سيجيبي_اوث_اوث_ساف_كريدس` | `siegeapi.auth.Auth.save_creds` | دالة |
| `سيجيبي_اوث_اوث_كونيكت` | `siegeapi.auth.Auth.connect` | دالة |
| `سيجيبي_بلير_بلير` | `siegeapi.player.Player` | دالة |
| `سيجيبي_بلير_بلير_حمّل_بروجريس` | `siegeapi.player.Player.load_progress` | دالة |
| `سيجيبي_بلير_بلير_حمّل_بليتيم` | `siegeapi.player.Player.load_playtime` | دالة |
| `سيجيبي_بلير_بلير_حمّل_بيرسونا` | `siegeapi.player.Player.load_persona` | دالة |
| `سيجيبي_بلير_بلير_حمّل_تريندس` | `siegeapi.player.Player.load_trends` | دالة |
| `سيجيبي_بلير_بلير_حمّل_رانكيد_ف_2` | `siegeapi.player.Player.load_ranked_v2` | دالة |
| `سيجيبي_بلير_بلير_حمّل_سكيل_ريكوردس` | `siegeapi.player.Player.load_skill_records` | دالة |
| `سيجيبي_بلير_بلير_حمّل_سوماريس` | `siegeapi.player.Player.load_summaries` | دالة |
| `سيجيبي_بلير_بلير_حمّل_لينكيد_اكاونتس` | `siegeapi.player.Player.load_linked_accounts` | دالة |
| `سيجيبي_بلير_بلير_حمّل_مابس` | `siegeapi.player.Player.load_maps` | دالة |
| `سيجيبي_بلير_بلير_حمّل_وبيراتورس` | `siegeapi.player.Player.load_operators` | دالة |
| `سيجيبي_بلير_بلير_حمّل_ويبونس` | `siegeapi.player.Player.load_weapons` | دالة |
| `سيجيبي_بلير_بلير_ضبط_تيميسبان_داتيس` | `siegeapi.player.Player.set_timespan_dates` | دالة |
| `سيجيبي_بيرسونا_بيرسونا` | `siegeapi.persona.Persona` | دالة |
| `سيجيبي_تريندس_تريند_بيانات` | `siegeapi.trends.TrendData` | دالة |
| `سيجيبي_تريندس_تريند_بيانات_بوينت` | `siegeapi.trends.TrendDataPoint` | دالة |
| `سيجيبي_تريندس_تريندس` | `siegeapi.trends.Trends` | دالة |
| `سيجيبي_تريندس_تريندس_جام_نمط` | `siegeapi.trends.TrendsGameMode` | دالة |
| `سيجيبي_تريندس_تريندس_جلب_تيميسبان_داتيس` | `siegeapi.trends.Trends.get_timespan_dates` | دالة |
| `سيجيبي_رانك_بروفيل_فول_بروفيل` | `siegeapi.rank_profile.FullProfile` | دالة |
| `سيجيبي_رانك_بروفيل_فول_بروفيل_جلب_قاموس` | `siegeapi.rank_profile.FullProfile.get_dict` | دالة |
| `سيجيبي_رانكس_رانك` | `siegeapi.ranks.Rank` | دالة |
| `سيجيبي_رانكس_رانك_جلب_قاموس` | `siegeapi.ranks.Rank.get_dict` | دالة |
| `سيجيبي_سوماريس_سوماري` | `siegeapi.summaries.Summary` | دالة |
| `سيجيبي_لينكيد_اكاونتس_لينكيد_اكاونت` | `siegeapi.linked_accounts.LinkedAccount` | دالة |
| `سيجيبي_مابس_طبّق` | `siegeapi.maps.Map` | دالة |
| `سيجيبي_مابس_طبّق_روليس` | `siegeapi.maps.MapRoles` | دالة |
| `سيجيبي_مابس_مابس` | `siegeapi.maps.Maps` | دالة |
| `سيجيبي_مابس_مابس_جلب_تيميسبان_داتيس` | `siegeapi.maps.Maps.get_timespan_dates` | دالة |
| `سيجيبي_وبيراتورس_وبيراتور` | `siegeapi.operators.Operator` | دالة |
| `سيجيبي_وبيراتورس_وبيراتورس` | `siegeapi.operators.Operators` | دالة |
| `سيجيبي_وبيراتورس_وبيراتورس_جام_نمط` | `siegeapi.operators.OperatorsGameMode` | دالة |
| `سيجيبي_وبيراتورس_وبيراتورس_جلب_تيميسبان_داتيس` | `siegeapi.operators.Operators.get_timespan_dates` | دالة |
| `سيجيبي_وتيلس_جلب_إجمالي_كسب` | `siegeapi.utils.get_total_xp` | دالة |
| `سيجيبي_وتيلس_جلب_رانك_فروم_مر` | `siegeapi.utils.get_rank_from_mmr` | دالة |
| `سيجيبي_وتيلس_جلب_رانك_كونستانتس` | `siegeapi.utils.get_rank_constants` | دالة |
| `سيجيبي_وتيلس_جلب_كسب_إلى_التالي_لفل` | `siegeapi.utils.get_xp_to_next_lvl` | دالة |
| `سيجيبي_وتيلس_سيسون_كود_إلى_يد` | `siegeapi.utils.season_code_to_id` | دالة |
| `سيجيبي_وتيلس_سيسون_يد_إلى_كود` | `siegeapi.utils.season_id_to_code` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير` | `siegeapi.url_builder.UrlBuilder` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_بليتيم` | `siegeapi.url_builder.UrlBuilder.playtime` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_بيرسونا` | `siegeapi.url_builder.UrlBuilder.persona` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_تريندس` | `siegeapi.url_builder.UrlBuilder.trends` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_سكيل_ريكوردس` | `siegeapi.url_builder.UrlBuilder.skill_records` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_سيسونال_سوماريس` | `siegeapi.url_builder.UrlBuilder.seasonal_summaries` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_ضبط_تيميسبان_داتيس` | `siegeapi.url_builder.UrlBuilder.set_timespan_dates` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_فول_بروفيليس` | `siegeapi.url_builder.UrlBuilder.full_profiles` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_كسب_لفل` | `siegeapi.url_builder.UrlBuilder.xp_lvl` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_لينكيد_اكاونتس` | `siegeapi.url_builder.UrlBuilder.linked_accounts` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_مابس` | `siegeapi.url_builder.UrlBuilder.maps` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_وبيراتورس` | `siegeapi.url_builder.UrlBuilder.operators` | دالة |
| `سيجيبي_ورل_بويلدير_ورل_بويلدير_ويبونس` | `siegeapi.url_builder.UrlBuilder.weapons` | دالة |
| `سيجيبي_ويبونس_ويبون` | `siegeapi.weapons.Weapon` | دالة |
| `سيجيبي_ويبونس_ويبونس` | `siegeapi.weapons.Weapons` | دالة |
| `سيجيبي_ويبونس_ويبونس_جام_نمط` | `siegeapi.weapons.WeaponsGameMode` | دالة |
| `سيجيبي_ويبونس_ويبونس_جلب_تيميسبان_داتيس` | `siegeapi.weapons.Weapons.get_timespan_dates` | دالة |
| `سيجيبي_ويبونس_ويبونس_رول` | `siegeapi.weapons.WeaponsRole` | دالة |
| `سيجيبي_يكسيبتيونس_فيليد_إلى_كونيكت` | `siegeapi.exceptions.FailedToConnect` | دالة |
| `سيجيبي_يكسيبتيونس_ينفاليد_اتريبوت_كومبيناتيون` | `siegeapi.exceptions.InvalidAttributeCombination` | دالة |
| `سيجيبي_يكسيبتيونس_ينفاليد_ريكويست` | `siegeapi.exceptions.InvalidRequest` | دالة |
| `سيجيبي_بلير_TYPE_تشيكينج` | `siegeapi.player.TYPE_CHECKING` | ثابت |
