# مكتبة compel للغة APL

مكتبة compel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `compel`.

## التثبيت

```
عمار مكتبة تحميل compel
```

أو من داخل مشروعك:

```apl
استورد compel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `compel`، فلازم تكون متسطبة:

```
pip install compel
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 63، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كومبيل_برومبت_بارسير_أساس_فراجمينت` | `compel.prompt_parser.BaseFragment` | دالة |
| `كومبيل_برومبت_بارسير_اتينتيون` | `compel.prompt_parser.Attention` | دالة |
| `كومبيل_برومبت_بارسير_برومبت` | `compel.prompt_parser.Prompt` | دالة |
| `كومبيل_برومبت_بارسير_برومبت_بارسير` | `compel.prompt_parser.PromptParser` | دالة |
| `كومبيل_برومبت_بارسير_برومبت_بارسير_بارس_كونجونكتيون` | `compel.prompt_parser.PromptParser.parse_conjunction` | دالة |
| `كومبيل_برومبت_بارسير_برومبت_بارسير_سطّح` | `compel.prompt_parser.PromptParser.flatten` | دالة |
| `كومبيل_برومبت_بارسير_بليند` | `compel.prompt_parser.Blend` | دالة |
| `كومبيل_برومبت_بارسير_بويلد_بارسير_سينتاكس` | `compel.prompt_parser.build_parser_syntax` | دالة |
| `كومبيل_برومبت_بارسير_فراجمينت` | `compel.prompt_parser.Fragment` | دالة |
| `كومبيل_برومبت_بارسير_فلاتينيد_برومبت` | `compel.prompt_parser.FlattenedPrompt` | دالة |
| `كومبيل_برومبت_بارسير_فلاتينيد_برومبت_ألحق` | `compel.prompt_parser.FlattenedPrompt.append` | دالة |
| `كومبيل_برومبت_بارسير_كروس_اتينتيون_كونترول_ألحق` | `compel.prompt_parser.CrossAttentionControlAppend` | دالة |
| `كومبيل_برومبت_بارسير_كروس_اتينتيون_كونترول_سوبستيتوت` | `compel.prompt_parser.CrossAttentionControlSubstitute` | دالة |
| `كومبيل_برومبت_بارسير_كروس_اتينتيون_كونتروليد_فراجمينت` | `compel.prompt_parser.CrossAttentionControlledFragment` | دالة |
| `كومبيل_برومبت_بارسير_كونجونكتيون` | `compel.prompt_parser.Conjunction` | دالة |
| `كومبيل_برومبت_بارسير_لورا_ويغت` | `compel.prompt_parser.LoraWeight` | دالة |
| `كومبيل_ديفوسيرس_تيكستوال_ينفيرسيون_ماناجير_ديفوسيرس_تيكستوال_ينفيرسيون_ماناجير` | `compel.diffusers_textual_inversion_manager.DiffusersTextualInversionManager` | دالة |
| `كومبيل_ديفوسيرس_تيكستوال_ينفيرسيون_ماناجير_ديفوسيرس_تيكستوال_ينفيرسيون_ماناجير_يكسباند_تيكستوال_ينفيرسيون_توكين_يدس_يف_نيسيساري` | `compel.diffusers_textual_inversion_manager.DiffusersTextualInversionManager.expand_textual_inversion_token_ids_if_necessary` | دالة |
| `كومبيل_كروس_اتينتيون_كونترول_ارجومينتس` | `compel.cross_attention_control.Arguments` | دالة |
| `كومبيل_كومبيل_كومبيل` | `compel.compel.Compel` | دالة |
| `كومبيل_كومبيل_كومبيل_بارس_برومبت_نص` | `compel.compel.Compel.parse_prompt_string` | دالة |
| `كومبيل_كومبيل_كومبيل_بويلد_كونديتيونينج_تينسور` | `compel.compel.Compel.build_conditioning_tensor` | دالة |
| `كومبيل_كومبيل_كومبيل_بويلد_كونديتيونينج_تينسور_فور_برومبت_وبجيكت` | `compel.compel.Compel.build_conditioning_tensor_for_prompt_object` | دالة |
| `كومبيل_كومبيل_كومبيل_بويلد_كونديتيونينج_تينسور_فور_كونجونكتيون` | `compel.compel.Compel.build_conditioning_tensor_for_conjunction` | دالة |
| `كومبيل_كومبيل_كومبيل_جلب_توكينس` | `compel.compel.Compel.get_tokens` | دالة |
| `كومبيل_كومبيل_كومبيل_حشو_كونديتيونينج_تينسورس_إلى_سام_طول` | `compel.compel.Compel.pad_conditioning_tensors_to_same_length` | دالة |
| `كومبيل_كومبيل_كومبيل_ديسابل_نو_ويغتس_بيباس` | `compel.compel.Compel.disable_no_weights_bypass` | دالة |
| `كومبيل_كومبيل_كومبيل_ديسكريب_توكينيزاتيون` | `compel.compel.Compel.describe_tokenization` | دالة |
| `كومبيل_كومبيل_كومبيل_ماك_كونديتيونينج_ستشيدولير` | `compel.compel.Compel.make_conditioning_scheduler` | دالة |
| `كومبيل_كونديتيونينج_ستشيدولير_ستاتيك_كونديتيونينج_ستشيدولير` | `compel.conditioning_scheduler.StaticConditioningScheduler` | دالة |
| `كومبيل_كونديتيونينج_ستشيدولير_ستاتيك_كونديتيونينج_ستشيدولير_جلب_كونديتيونينج_فور_ستيب_بكت` | `compel.conditioning_scheduler.StaticConditioningScheduler.get_conditioning_for_step_pct` | دالة |
| `كومبيل_كونديتيونينج_ستشيدولير_كونديتيونينج` | `compel.conditioning_scheduler.Conditioning` | دالة |
| `كومبيل_كونديتيونينج_ستشيدولير_كونديتيونينج_ستشيدولير` | `compel.conditioning_scheduler.ConditioningScheduler` | دالة |
| `كومبيل_كونديتيونينج_ستشيدولير_كونديتيونينج_ستشيدولير_جلب_كونديتيونينج_فور_ستيب_بكت` | `compel.conditioning_scheduler.ConditioningScheduler.get_conditioning_for_step_pct` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_SD` | `compel.convenience_wrappers.CompelForSD` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_SDXL` | `compel.convenience_wrappers.CompelForSDXL` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_SDXL_ديسابل_نو_ويغتس_بيباس` | `compel.convenience_wrappers.CompelForSDXL.disable_no_weights_bypass` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_SD_ديسابل_نو_ويغتس_بيباس` | `compel.convenience_wrappers.CompelForSD.disable_no_weights_bypass` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_سانا` | `compel.convenience_wrappers.CompelForSana` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_سانا_ديسابل_نو_ويغتس_بيباس` | `compel.convenience_wrappers.CompelForSana.disable_no_weights_bypass` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_فلوكس` | `compel.convenience_wrappers.CompelForFlux` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_فلوكس_ديسابل_نو_ويغتس_بيباس` | `compel.convenience_wrappers.CompelForFlux.disable_no_weights_bypass` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_لومينا_2` | `compel.convenience_wrappers.CompelForLumina2` | دالة |
| `كومبيل_كونفينينك_ورابيرس_كومبيل_فور_لومينا_2_ديسابل_نو_ويغتس_بيباس` | `compel.convenience_wrappers.CompelForLumina2.disable_no_weights_bypass` | دالة |
| `كومبيل_كونفينينك_ورابيرس_لابيليد_كونديتيونينج` | `compel.convenience_wrappers.LabelledConditioning` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_أساس_تيكستوال_ينفيرسيون_ماناجير` | `compel.embeddings_provider.BaseTextualInversionManager` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_أساس_تيكستوال_ينفيرسيون_ماناجير_يكسباند_تيكستوال_ينفيرسيون_توكين_يدس_يف_نيسيساري` | `compel.embeddings_provider.BaseTextualInversionManager.expand_textual_inversion_token_ids_if_necessary` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_دونويغت_نمط` | `compel.embeddings_provider.DownweightMode` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_ريتورنيد_يمبيدينجس_نوع` | `compel.embeddings_provider.ReturnedEmbeddingsType` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_قسّم_لونج_نص_نمط` | `compel.embeddings_provider.SplitLongTextMode` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير` | `compel.embeddings_provider.EmbeddingsProvider` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_ابلي_يمبيدينج_ويغتس` | `compel.embeddings_provider.EmbeddingsProvider.apply_embedding_weights` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_بويلد_ويغتيد_يمبيدينج_تينسور` | `compel.embeddings_provider.EmbeddingsProvider.build_weighted_embedding_tensor` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_جلب_بوليد_يمبيدينجس` | `compel.embeddings_provider.EmbeddingsProvider.get_pooled_embeddings` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_جلب_توكين_يدس` | `compel.embeddings_provider.EmbeddingsProvider.get_token_ids` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_جلب_توكين_يدس_اند_يكسباند_ويغتس` | `compel.embeddings_provider.EmbeddingsProvider.get_token_ids_and_expand_weights` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_جلب_يمبيدينجس_فور_ويغتيد_برومبت_فراجمينتس` | `compel.embeddings_provider.EmbeddingsProvider.get_embeddings_for_weighted_prompt_fragments` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_ديسابل_نو_ويغتس_بيباس` | `compel.embeddings_provider.EmbeddingsProvider.disable_no_weights_bypass` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي` | `compel.embeddings_provider.EmbeddingsProviderMulti` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي_جلب_بوليد_يمبيدينجس` | `compel.embeddings_provider.EmbeddingsProviderMulti.get_pooled_embeddings` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي_جلب_توكين_يدس` | `compel.embeddings_provider.EmbeddingsProviderMulti.get_token_ids` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي_جلب_يمبيدينجس_فور_ويغتيد_برومبت_فراجمينتس` | `compel.embeddings_provider.EmbeddingsProviderMulti.get_embeddings_for_weighted_prompt_fragments` | دالة |
| `كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي_ديسابل_نو_ويغتس_بيباس` | `compel.embeddings_provider.EmbeddingsProviderMulti.disable_no_weights_bypass` | دالة |
| `كومبيل_افتراضي_لومينا2_سيستيم_برومبت` | `compel.DEFAULT_LUMINA2_SYSTEM_PROMPT` | ثابت |
| `كومبيل_كونفينينك_ورابيرس_افتراضي_لومينا2_سيستيم_برومبت` | `compel.convenience_wrappers.DEFAULT_LUMINA2_SYSTEM_PROMPT` | ثابت |
