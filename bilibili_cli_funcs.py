"""مولّد تلقائياً — مكتبة bilibili_cli لـ APL.

مكتبة bili_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bili_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BILIBILI_CLI_FUNCS = {
    "بيلي_كلي_اوث_امسح_كريدينتيال": "bili_cli.auth.clear_credential",
    "بيلي_كلي_اوث_جلب_كريدينتيال": "bili_cli.auth.get_credential",
    "بيلي_كلي_اوث_ساف_كريدينتيال": "bili_cli.auth.save_credential",
    "بيلي_كلي_اوث_قر_لوجين": "bili_cli.auth.qr_login",
    "بيلي_كلي_بيلودس_اكتيون_نتيجة": "bili_cli.payloads.action_result",
    "بيلي_كلي_بيلودس_نورماليز_ديناميك_عنصر": "bili_cli.payloads.normalize_dynamic_item",
    "بيلي_كلي_بيلودس_نورماليز_ريلاتيد_فيديو": "bili_cli.payloads.normalize_related_video",
    "بيلي_كلي_بيلودس_نورماليز_ريلاتيون": "bili_cli.payloads.normalize_relation",
    "بيلي_كلي_بيلودس_نورماليز_سوبتيتل_عناصر": "bili_cli.payloads.normalize_subtitle_items",
    "بيلي_كلي_بيلودس_نورماليز_سيرتش_فيديو": "bili_cli.payloads.normalize_search_video",
    "بيلي_كلي_بيلودس_نورماليز_سيرتش_وسير": "bili_cli.payloads.normalize_search_user",
    "بيلي_كلي_بيلودس_نورماليز_فافوريت_فولدير": "bili_cli.payloads.normalize_favorite_folder",
    "بيلي_كلي_بيلودس_نورماليز_فافوريت_ميديا": "bili_cli.payloads.normalize_favorite_media",
    "بيلي_كلي_بيلودس_نورماليز_فولوينج_وسير": "bili_cli.payloads.normalize_following_user",
    "بيلي_كلي_بيلودس_نورماليز_فيديو_سوماري": "bili_cli.payloads.normalize_video_summary",
    "بيلي_كلي_بيلودس_نورماليز_فيديو_كوماند_بيلود": "bili_cli.payloads.normalize_video_command_payload",
    "بيلي_كلي_بيلودس_نورماليز_كومينت": "bili_cli.payloads.normalize_comment",
    "بيلي_كلي_بيلودس_نورماليز_هيستوري_عنصر": "bili_cli.payloads.normalize_history_item",
    "بيلي_كلي_بيلودس_نورماليز_واتش_لاتير_عنصر": "bili_cli.payloads.normalize_watch_later_item",
    "بيلي_كلي_بيلودس_نورماليز_وسير": "bili_cli.payloads.normalize_user",
    "بيلي_كلي_فورماتير_خطأ_بيلود": "bili_cli.formatter.error_payload",
    "بيلي_كلي_فورماتير_ريسولف_اوتبوت_فورمات": "bili_cli.formatter.resolve_output_format",
    "بيلي_كلي_فورماتير_ستروكتوريد_اوتبوت_خيارات": "bili_cli.formatter.structured_output_options",
    "بيلي_كلي_فورماتير_سوكسيس_بيلود": "bili_cli.formatter.success_payload",
    "بيلي_كلي_فورماتير_فورمات_دوراتيون": "bili_cli.formatter.format_duration",
    "بيلي_كلي_فورماتير_فورمات_عدد": "bili_cli.formatter.format_count",
    "بيلي_كلي_فورماتير_يكسيت_خطأ": "bili_cli.formatter.exit_error",
    "بيلي_كلي_فورماتير_يميت_ستروكتوريد": "bili_cli.formatter.emit_structured",
    "بيلي_كلي_فورماتير_يميت_ور_برينت": "bili_cli.formatter.emit_or_print",
    "بيلي_كلي_كلينت_احذف_ديناميك": "bili_cli.client.delete_dynamic",
    "بيلي_كلي_كلينت_بوست_نص_ديناميك": "bili_cli.client.post_text_dynamic",
    "بيلي_كلي_كلينت_تريبل_فيديو": "bili_cli.client.triple_video",
    "بيلي_كلي_كلينت_جلب_اوديو_ورل": "bili_cli.client.get_audio_url",
    "بيلي_كلي_كلينت_جلب_توفيو": "bili_cli.client.get_toview",
    "بيلي_كلي_كلينت_جلب_ديناميك_فيد": "bili_cli.client.get_dynamic_feed",
    "بيلي_كلي_كلينت_جلب_رانك_فيديوس": "bili_cli.client.get_rank_videos",
    "بيلي_كلي_كلينت_جلب_ريلاتيد_فيديوس": "bili_cli.client.get_related_videos",
    "بيلي_كلي_كلينت_جلب_سيلف_معلومات": "bili_cli.client.get_self_info",
    "بيلي_كلي_كلينت_جلب_فافوريت_فيديوس": "bili_cli.client.get_favorite_videos",
    "بيلي_كلي_كلينت_جلب_فافوريت_قائمة": "bili_cli.client.get_favorite_list",
    "بيلي_كلي_كلينت_جلب_فولوينجس": "bili_cli.client.get_followings",
    "بيلي_كلي_كلينت_جلب_فيديو_سوبتيتل": "bili_cli.client.get_video_subtitle",
    "بيلي_كلي_كلينت_جلب_فيديو_كومينتس": "bili_cli.client.get_video_comments",
    "بيلي_كلي_كلينت_جلب_فيديو_معلومات": "bili_cli.client.get_video_info",
    "بيلي_كلي_كلينت_جلب_فيديو_ي_كونكلوسيون": "bili_cli.client.get_video_ai_conclusion",
    "بيلي_كلي_كلينت_جلب_هوت_فيديوس": "bili_cli.client.get_hot_videos",
    "بيلي_كلي_كلينت_جلب_واتش_هيستوري": "bili_cli.client.get_watch_history",
    "بيلي_كلي_كلينت_جلب_وسير_ديناميكس": "bili_cli.client.get_user_dynamics",
    "بيلي_كلي_كلينت_جلب_وسير_ريلاتيون_معلومات": "bili_cli.client.get_user_relation_info",
    "بيلي_كلي_كلينت_جلب_وسير_فيديوس": "bili_cli.client.get_user_videos",
    "بيلي_كلي_كلينت_جلب_وسير_معلومات": "bili_cli.client.get_user_info",
    "بيلي_كلي_كلينت_دونلود_اوديو": "bili_cli.client.download_audio",
    "بيلي_كلي_كلينت_سيرتش_فيديو": "bili_cli.client.search_video",
    "بيلي_كلي_كلينت_سيرتش_وسير": "bili_cli.client.search_user",
    "بيلي_كلي_كلينت_فورمات_سوبتيتل_تيميلين": "bili_cli.client.format_subtitle_timeline",
    "بيلي_كلي_كلينت_قسّم_اوديو": "bili_cli.client.split_audio",
    "بيلي_كلي_كلينت_كوين_فيديو": "bili_cli.client.coin_video",
    "بيلي_كلي_كلينت_ليك_فيديو": "bili_cli.client.like_video",
    "بيلي_كلي_كلينت_موديفي_وسير_ريلاتيون": "bili_cli.client.modify_user_relation",
    "بيلي_كلي_كلينت_ونفولو_وسير": "bili_cli.client.unfollow_user",
    "بيلي_كلي_كلينت_يكستراكت_بفيد": "bili_cli.client.extract_bvid",
    "بيلي_كلي_كوماندس_كومون_امسح_كريدينتيال": "bili_cli.commands.common.clear_credential",
    "بيلي_كلي_كوماندس_كومون_برينت_لوجين_ريكويريد": "bili_cli.commands.common.print_login_required",
    "بيلي_كلي_كوماندس_كومون_جلب_كريدينتيال": "bili_cli.commands.common.get_credential",
    "بيلي_كلي_كوماندس_كومون_ريكوير_لوجين": "bili_cli.commands.common.require_login",
    "بيلي_كلي_كوماندس_كومون_سيتوب_تسجيل": "bili_cli.commands.common.setup_logging",
    "بيلي_كلي_كوماندس_كومون_شغّل": "bili_cli.commands.common.run",
    "بيلي_كلي_كوماندس_كومون_شغّل_وبتيونال": "bili_cli.commands.common.run_optional",
    "بيلي_كلي_كوماندس_كومون_شغّل_ور_يكسيت": "bili_cli.commands.common.run_or_exit",
    "بيلي_كلي_كوماندس_كومون_قر_لوجين": "bili_cli.commands.common.qr_login",
    "بيلي_كلي_كوماندس_كومون_يكستراكت_بفيد_ور_يكسيت": "bili_cli.commands.common.extract_bvid_or_exit",
    "بيلي_كلي_يكسيبتيونس_اوثينتيكاتيون_خطأ": "bili_cli.exceptions.AuthenticationError",
    "بيلي_كلي_يكسيبتيونس_بيلي_خطأ": "bili_cli.exceptions.BiliError",
    "بيلي_كلي_يكسيبتيونس_معدل_حد_خطأ": "bili_cli.exceptions.RateLimitError",
    "بيلي_كلي_يكسيبتيونس_نوت_فاوند_خطأ": "bili_cli.exceptions.NotFoundError",
    "بيلي_كلي_يكسيبتيونس_نيتورك_خطأ": "bili_cli.exceptions.NetworkError",
    "بيلي_كلي_يكسيبتيونس_ينفاليد_بفيد_خطأ": "bili_cli.exceptions.InvalidBvidError",
}

BILIBILI_CLI_CONSTS = {
    "بيلي_كلي_اوث_كريدينتيال_TTL_DAYS": "bili_cli.auth.CREDENTIAL_TTL_DAYS",
    "بيلي_كلي_كوماندس_اوديو_افتراضي_TMP_DIR": "bili_cli.commands.audio.DEFAULT_TMP_DIR",
}

IMPORT_MODULES = ['bili_cli', 'bili_cli.auth', 'bili_cli.client', 'bili_cli.commands.audio', 'bili_cli.commands.common', 'bili_cli.exceptions', 'bili_cli.formatter', 'bili_cli.payloads']
IMPORT_CHECK = r"(?<![\w.])(?:bili_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BILIBILI_CLI_HELP = [
    "# bilibili_cli - مكتبة bili_cli للغة APL",
]

_BILIBILI_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bilibili_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BILIBILI_CLI_CONSTS:
        return BILIBILI_CLI_CONSTS[word]
    if word in BILIBILI_CLI_FUNCS:
        return BILIBILI_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BILIBILI_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BILIBILI_CLI_TOKEN.sub(_bilibili_cli_replace, text)
