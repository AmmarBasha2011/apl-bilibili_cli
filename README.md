# مكتبة bilibili_cli للغة APL

مكتبة bili_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bili_cli`.

## التثبيت

```
عمار مكتبة تحميل bilibili_cli
```

أو من داخل مشروعك:

```apl
استورد bili_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bili_cli`، فلازم تكون متسطبة:

```
pip install bilibili-cli
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 77، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلي_كلي_اوث_امسح_كريدينتيال` | `bili_cli.auth.clear_credential` | دالة |
| `بيلي_كلي_اوث_جلب_كريدينتيال` | `bili_cli.auth.get_credential` | دالة |
| `بيلي_كلي_اوث_ساف_كريدينتيال` | `bili_cli.auth.save_credential` | دالة |
| `بيلي_كلي_اوث_قر_لوجين` | `bili_cli.auth.qr_login` | دالة |
| `بيلي_كلي_بيلودس_اكتيون_نتيجة` | `bili_cli.payloads.action_result` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_ديناميك_عنصر` | `bili_cli.payloads.normalize_dynamic_item` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_ريلاتيد_فيديو` | `bili_cli.payloads.normalize_related_video` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_ريلاتيون` | `bili_cli.payloads.normalize_relation` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_سوبتيتل_عناصر` | `bili_cli.payloads.normalize_subtitle_items` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_سيرتش_فيديو` | `bili_cli.payloads.normalize_search_video` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_سيرتش_وسير` | `bili_cli.payloads.normalize_search_user` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_فافوريت_فولدير` | `bili_cli.payloads.normalize_favorite_folder` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_فافوريت_ميديا` | `bili_cli.payloads.normalize_favorite_media` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_فولوينج_وسير` | `bili_cli.payloads.normalize_following_user` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_فيديو_سوماري` | `bili_cli.payloads.normalize_video_summary` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_فيديو_كوماند_بيلود` | `bili_cli.payloads.normalize_video_command_payload` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_كومينت` | `bili_cli.payloads.normalize_comment` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_هيستوري_عنصر` | `bili_cli.payloads.normalize_history_item` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_واتش_لاتير_عنصر` | `bili_cli.payloads.normalize_watch_later_item` | دالة |
| `بيلي_كلي_بيلودس_نورماليز_وسير` | `bili_cli.payloads.normalize_user` | دالة |
| `بيلي_كلي_فورماتير_خطأ_بيلود` | `bili_cli.formatter.error_payload` | دالة |
| `بيلي_كلي_فورماتير_ريسولف_اوتبوت_فورمات` | `bili_cli.formatter.resolve_output_format` | دالة |
| `بيلي_كلي_فورماتير_ستروكتوريد_اوتبوت_خيارات` | `bili_cli.formatter.structured_output_options` | دالة |
| `بيلي_كلي_فورماتير_سوكسيس_بيلود` | `bili_cli.formatter.success_payload` | دالة |
| `بيلي_كلي_فورماتير_فورمات_دوراتيون` | `bili_cli.formatter.format_duration` | دالة |
| `بيلي_كلي_فورماتير_فورمات_عدد` | `bili_cli.formatter.format_count` | دالة |
| `بيلي_كلي_فورماتير_يكسيت_خطأ` | `bili_cli.formatter.exit_error` | دالة |
| `بيلي_كلي_فورماتير_يميت_ستروكتوريد` | `bili_cli.formatter.emit_structured` | دالة |
| `بيلي_كلي_فورماتير_يميت_ور_برينت` | `bili_cli.formatter.emit_or_print` | دالة |
| `بيلي_كلي_كلينت_احذف_ديناميك` | `bili_cli.client.delete_dynamic` | دالة |
| `بيلي_كلي_كلينت_بوست_نص_ديناميك` | `bili_cli.client.post_text_dynamic` | دالة |
| `بيلي_كلي_كلينت_تريبل_فيديو` | `bili_cli.client.triple_video` | دالة |
| `بيلي_كلي_كلينت_جلب_اوديو_ورل` | `bili_cli.client.get_audio_url` | دالة |
| `بيلي_كلي_كلينت_جلب_توفيو` | `bili_cli.client.get_toview` | دالة |
| `بيلي_كلي_كلينت_جلب_ديناميك_فيد` | `bili_cli.client.get_dynamic_feed` | دالة |
| `بيلي_كلي_كلينت_جلب_رانك_فيديوس` | `bili_cli.client.get_rank_videos` | دالة |
| `بيلي_كلي_كلينت_جلب_ريلاتيد_فيديوس` | `bili_cli.client.get_related_videos` | دالة |
| `بيلي_كلي_كلينت_جلب_سيلف_معلومات` | `bili_cli.client.get_self_info` | دالة |
| `بيلي_كلي_كلينت_جلب_فافوريت_فيديوس` | `bili_cli.client.get_favorite_videos` | دالة |
| `بيلي_كلي_كلينت_جلب_فافوريت_قائمة` | `bili_cli.client.get_favorite_list` | دالة |
| `بيلي_كلي_كلينت_جلب_فولوينجس` | `bili_cli.client.get_followings` | دالة |
| `بيلي_كلي_كلينت_جلب_فيديو_سوبتيتل` | `bili_cli.client.get_video_subtitle` | دالة |
| `بيلي_كلي_كلينت_جلب_فيديو_كومينتس` | `bili_cli.client.get_video_comments` | دالة |
| `بيلي_كلي_كلينت_جلب_فيديو_معلومات` | `bili_cli.client.get_video_info` | دالة |
| `بيلي_كلي_كلينت_جلب_فيديو_ي_كونكلوسيون` | `bili_cli.client.get_video_ai_conclusion` | دالة |
| `بيلي_كلي_كلينت_جلب_هوت_فيديوس` | `bili_cli.client.get_hot_videos` | دالة |
| `بيلي_كلي_كلينت_جلب_واتش_هيستوري` | `bili_cli.client.get_watch_history` | دالة |
| `بيلي_كلي_كلينت_جلب_وسير_ديناميكس` | `bili_cli.client.get_user_dynamics` | دالة |
| `بيلي_كلي_كلينت_جلب_وسير_ريلاتيون_معلومات` | `bili_cli.client.get_user_relation_info` | دالة |
| `بيلي_كلي_كلينت_جلب_وسير_فيديوس` | `bili_cli.client.get_user_videos` | دالة |
| `بيلي_كلي_كلينت_جلب_وسير_معلومات` | `bili_cli.client.get_user_info` | دالة |
| `بيلي_كلي_كلينت_دونلود_اوديو` | `bili_cli.client.download_audio` | دالة |
| `بيلي_كلي_كلينت_سيرتش_فيديو` | `bili_cli.client.search_video` | دالة |
| `بيلي_كلي_كلينت_سيرتش_وسير` | `bili_cli.client.search_user` | دالة |
| `بيلي_كلي_كلينت_فورمات_سوبتيتل_تيميلين` | `bili_cli.client.format_subtitle_timeline` | دالة |
| `بيلي_كلي_كلينت_قسّم_اوديو` | `bili_cli.client.split_audio` | دالة |
| `بيلي_كلي_كلينت_كوين_فيديو` | `bili_cli.client.coin_video` | دالة |
| `بيلي_كلي_كلينت_ليك_فيديو` | `bili_cli.client.like_video` | دالة |
| `بيلي_كلي_كلينت_موديفي_وسير_ريلاتيون` | `bili_cli.client.modify_user_relation` | دالة |
| `بيلي_كلي_كلينت_ونفولو_وسير` | `bili_cli.client.unfollow_user` | دالة |
| `بيلي_كلي_كلينت_يكستراكت_بفيد` | `bili_cli.client.extract_bvid` | دالة |
| `بيلي_كلي_كوماندس_كومون_امسح_كريدينتيال` | `bili_cli.commands.common.clear_credential` | دالة |
| `بيلي_كلي_كوماندس_كومون_برينت_لوجين_ريكويريد` | `bili_cli.commands.common.print_login_required` | دالة |
| `بيلي_كلي_كوماندس_كومون_جلب_كريدينتيال` | `bili_cli.commands.common.get_credential` | دالة |
| `بيلي_كلي_كوماندس_كومون_ريكوير_لوجين` | `bili_cli.commands.common.require_login` | دالة |
| `بيلي_كلي_كوماندس_كومون_سيتوب_تسجيل` | `bili_cli.commands.common.setup_logging` | دالة |
| `بيلي_كلي_كوماندس_كومون_شغّل` | `bili_cli.commands.common.run` | دالة |
| `بيلي_كلي_كوماندس_كومون_شغّل_وبتيونال` | `bili_cli.commands.common.run_optional` | دالة |
| `بيلي_كلي_كوماندس_كومون_شغّل_ور_يكسيت` | `bili_cli.commands.common.run_or_exit` | دالة |
| `بيلي_كلي_كوماندس_كومون_قر_لوجين` | `bili_cli.commands.common.qr_login` | دالة |
| `بيلي_كلي_كوماندس_كومون_يكستراكت_بفيد_ور_يكسيت` | `bili_cli.commands.common.extract_bvid_or_exit` | دالة |
| `بيلي_كلي_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `bili_cli.exceptions.AuthenticationError` | دالة |
| `بيلي_كلي_يكسيبتيونس_بيلي_خطأ` | `bili_cli.exceptions.BiliError` | دالة |
| `بيلي_كلي_يكسيبتيونس_معدل_حد_خطأ` | `bili_cli.exceptions.RateLimitError` | دالة |
| `بيلي_كلي_يكسيبتيونس_نوت_فاوند_خطأ` | `bili_cli.exceptions.NotFoundError` | دالة |
| `بيلي_كلي_يكسيبتيونس_نيتورك_خطأ` | `bili_cli.exceptions.NetworkError` | دالة |
| `بيلي_كلي_يكسيبتيونس_ينفاليد_بفيد_خطأ` | `bili_cli.exceptions.InvalidBvidError` | دالة |
| `بيلي_كلي_اوث_كريدينتيال_TTL_DAYS` | `bili_cli.auth.CREDENTIAL_TTL_DAYS` | ثابت |
| `بيلي_كلي_كوماندس_اوديو_افتراضي_TMP_DIR` | `bili_cli.commands.audio.DEFAULT_TMP_DIR` | ثابت |
