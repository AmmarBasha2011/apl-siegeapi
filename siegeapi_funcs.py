"""مولّد تلقائياً — مكتبة siegeapi لـ APL.

مكتبة siegeapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية siegeapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIEGEAPI_FUNCS = {
    "سيجيبي_افتراضي_إحصاءات_افتراضي_إحصاءات": "siegeapi.default_stats.DefaultStats",
    "سيجيبي_اوث_اوث": "siegeapi.auth.Auth",
    "سيجيبي_اوث_اوث_أغلق": "siegeapi.auth.Auth.close",
    "سيجيبي_اوث_اوث_جلب": "siegeapi.auth.Auth.get",
    "سيجيبي_اوث_اوث_جلب_باسيك_توكين": "siegeapi.auth.Auth.get_basic_token",
    "سيجيبي_اوث_اوث_جلب_بلير": "siegeapi.auth.Auth.get_player",
    "سيجيبي_اوث_اوث_جلب_بلير_باتش": "siegeapi.auth.Auth.get_player_batch",
    "سيجيبي_اوث_اوث_جلب_سيسيون": "siegeapi.auth.Auth.get_session",
    "سيجيبي_اوث_اوث_حمّل_كريدس": "siegeapi.auth.Auth.load_creds",
    "سيجيبي_اوث_اوث_ريفريش_سيسيون": "siegeapi.auth.Auth.refresh_session",
    "سيجيبي_اوث_اوث_ساف_كريدس": "siegeapi.auth.Auth.save_creds",
    "سيجيبي_اوث_اوث_كونيكت": "siegeapi.auth.Auth.connect",
    "سيجيبي_بلير_بلير": "siegeapi.player.Player",
    "سيجيبي_بلير_بلير_حمّل_بروجريس": "siegeapi.player.Player.load_progress",
    "سيجيبي_بلير_بلير_حمّل_بليتيم": "siegeapi.player.Player.load_playtime",
    "سيجيبي_بلير_بلير_حمّل_بيرسونا": "siegeapi.player.Player.load_persona",
    "سيجيبي_بلير_بلير_حمّل_تريندس": "siegeapi.player.Player.load_trends",
    "سيجيبي_بلير_بلير_حمّل_رانكيد_ف_2": "siegeapi.player.Player.load_ranked_v2",
    "سيجيبي_بلير_بلير_حمّل_سكيل_ريكوردس": "siegeapi.player.Player.load_skill_records",
    "سيجيبي_بلير_بلير_حمّل_سوماريس": "siegeapi.player.Player.load_summaries",
    "سيجيبي_بلير_بلير_حمّل_لينكيد_اكاونتس": "siegeapi.player.Player.load_linked_accounts",
    "سيجيبي_بلير_بلير_حمّل_مابس": "siegeapi.player.Player.load_maps",
    "سيجيبي_بلير_بلير_حمّل_وبيراتورس": "siegeapi.player.Player.load_operators",
    "سيجيبي_بلير_بلير_حمّل_ويبونس": "siegeapi.player.Player.load_weapons",
    "سيجيبي_بلير_بلير_ضبط_تيميسبان_داتيس": "siegeapi.player.Player.set_timespan_dates",
    "سيجيبي_بيرسونا_بيرسونا": "siegeapi.persona.Persona",
    "سيجيبي_تريندس_تريند_بيانات": "siegeapi.trends.TrendData",
    "سيجيبي_تريندس_تريند_بيانات_بوينت": "siegeapi.trends.TrendDataPoint",
    "سيجيبي_تريندس_تريندس": "siegeapi.trends.Trends",
    "سيجيبي_تريندس_تريندس_جام_نمط": "siegeapi.trends.TrendsGameMode",
    "سيجيبي_تريندس_تريندس_جلب_تيميسبان_داتيس": "siegeapi.trends.Trends.get_timespan_dates",
    "سيجيبي_رانك_بروفيل_فول_بروفيل": "siegeapi.rank_profile.FullProfile",
    "سيجيبي_رانك_بروفيل_فول_بروفيل_جلب_قاموس": "siegeapi.rank_profile.FullProfile.get_dict",
    "سيجيبي_رانكس_رانك": "siegeapi.ranks.Rank",
    "سيجيبي_رانكس_رانك_جلب_قاموس": "siegeapi.ranks.Rank.get_dict",
    "سيجيبي_سوماريس_سوماري": "siegeapi.summaries.Summary",
    "سيجيبي_لينكيد_اكاونتس_لينكيد_اكاونت": "siegeapi.linked_accounts.LinkedAccount",
    "سيجيبي_مابس_طبّق": "siegeapi.maps.Map",
    "سيجيبي_مابس_طبّق_روليس": "siegeapi.maps.MapRoles",
    "سيجيبي_مابس_مابس": "siegeapi.maps.Maps",
    "سيجيبي_مابس_مابس_جلب_تيميسبان_داتيس": "siegeapi.maps.Maps.get_timespan_dates",
    "سيجيبي_وبيراتورس_وبيراتور": "siegeapi.operators.Operator",
    "سيجيبي_وبيراتورس_وبيراتورس": "siegeapi.operators.Operators",
    "سيجيبي_وبيراتورس_وبيراتورس_جام_نمط": "siegeapi.operators.OperatorsGameMode",
    "سيجيبي_وبيراتورس_وبيراتورس_جلب_تيميسبان_داتيس": "siegeapi.operators.Operators.get_timespan_dates",
    "سيجيبي_وتيلس_جلب_إجمالي_كسب": "siegeapi.utils.get_total_xp",
    "سيجيبي_وتيلس_جلب_رانك_فروم_مر": "siegeapi.utils.get_rank_from_mmr",
    "سيجيبي_وتيلس_جلب_رانك_كونستانتس": "siegeapi.utils.get_rank_constants",
    "سيجيبي_وتيلس_جلب_كسب_إلى_التالي_لفل": "siegeapi.utils.get_xp_to_next_lvl",
    "سيجيبي_وتيلس_سيسون_كود_إلى_يد": "siegeapi.utils.season_code_to_id",
    "سيجيبي_وتيلس_سيسون_يد_إلى_كود": "siegeapi.utils.season_id_to_code",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير": "siegeapi.url_builder.UrlBuilder",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_بليتيم": "siegeapi.url_builder.UrlBuilder.playtime",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_بيرسونا": "siegeapi.url_builder.UrlBuilder.persona",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_تريندس": "siegeapi.url_builder.UrlBuilder.trends",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_سكيل_ريكوردس": "siegeapi.url_builder.UrlBuilder.skill_records",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_سيسونال_سوماريس": "siegeapi.url_builder.UrlBuilder.seasonal_summaries",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_ضبط_تيميسبان_داتيس": "siegeapi.url_builder.UrlBuilder.set_timespan_dates",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_فول_بروفيليس": "siegeapi.url_builder.UrlBuilder.full_profiles",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_كسب_لفل": "siegeapi.url_builder.UrlBuilder.xp_lvl",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_لينكيد_اكاونتس": "siegeapi.url_builder.UrlBuilder.linked_accounts",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_مابس": "siegeapi.url_builder.UrlBuilder.maps",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_وبيراتورس": "siegeapi.url_builder.UrlBuilder.operators",
    "سيجيبي_ورل_بويلدير_ورل_بويلدير_ويبونس": "siegeapi.url_builder.UrlBuilder.weapons",
    "سيجيبي_ويبونس_ويبون": "siegeapi.weapons.Weapon",
    "سيجيبي_ويبونس_ويبونس": "siegeapi.weapons.Weapons",
    "سيجيبي_ويبونس_ويبونس_جام_نمط": "siegeapi.weapons.WeaponsGameMode",
    "سيجيبي_ويبونس_ويبونس_جلب_تيميسبان_داتيس": "siegeapi.weapons.Weapons.get_timespan_dates",
    "سيجيبي_ويبونس_ويبونس_رول": "siegeapi.weapons.WeaponsRole",
    "سيجيبي_يكسيبتيونس_فيليد_إلى_كونيكت": "siegeapi.exceptions.FailedToConnect",
    "سيجيبي_يكسيبتيونس_ينفاليد_اتريبوت_كومبيناتيون": "siegeapi.exceptions.InvalidAttributeCombination",
    "سيجيبي_يكسيبتيونس_ينفاليد_ريكويست": "siegeapi.exceptions.InvalidRequest",
}

SIEGEAPI_CONSTS = {
    "سيجيبي_بلير_TYPE_تشيكينج": "siegeapi.player.TYPE_CHECKING",
}

IMPORT_MODULES = ['siegeapi', 'siegeapi.auth', 'siegeapi.default_stats', 'siegeapi.exceptions', 'siegeapi.linked_accounts', 'siegeapi.maps', 'siegeapi.operators', 'siegeapi.persona', 'siegeapi.player', 'siegeapi.rank_profile', 'siegeapi.ranks', 'siegeapi.summaries', 'siegeapi.trends', 'siegeapi.url_builder', 'siegeapi.utils', 'siegeapi.weapons']
IMPORT_CHECK = r"(?<![\w.])(?:siegeapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIEGEAPI_HELP = [
    "# siegeapi - مكتبة siegeapi للغة APL",
]

_SIEGEAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _siegeapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIEGEAPI_CONSTS:
        return SIEGEAPI_CONSTS[word]
    if word in SIEGEAPI_FUNCS:
        return SIEGEAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIEGEAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIEGEAPI_TOKEN.sub(_siegeapi_replace, text)
