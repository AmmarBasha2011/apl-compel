"""مولّد تلقائياً — مكتبة compel لـ APL.

مكتبة compel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية compel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMPEL_FUNCS = {
    "كومبيل_برومبت_بارسير_أساس_فراجمينت": "compel.prompt_parser.BaseFragment",
    "كومبيل_برومبت_بارسير_اتينتيون": "compel.prompt_parser.Attention",
    "كومبيل_برومبت_بارسير_برومبت": "compel.prompt_parser.Prompt",
    "كومبيل_برومبت_بارسير_برومبت_بارسير": "compel.prompt_parser.PromptParser",
    "كومبيل_برومبت_بارسير_برومبت_بارسير_بارس_كونجونكتيون": "compel.prompt_parser.PromptParser.parse_conjunction",
    "كومبيل_برومبت_بارسير_برومبت_بارسير_سطّح": "compel.prompt_parser.PromptParser.flatten",
    "كومبيل_برومبت_بارسير_بليند": "compel.prompt_parser.Blend",
    "كومبيل_برومبت_بارسير_بويلد_بارسير_سينتاكس": "compel.prompt_parser.build_parser_syntax",
    "كومبيل_برومبت_بارسير_فراجمينت": "compel.prompt_parser.Fragment",
    "كومبيل_برومبت_بارسير_فلاتينيد_برومبت": "compel.prompt_parser.FlattenedPrompt",
    "كومبيل_برومبت_بارسير_فلاتينيد_برومبت_ألحق": "compel.prompt_parser.FlattenedPrompt.append",
    "كومبيل_برومبت_بارسير_كروس_اتينتيون_كونترول_ألحق": "compel.prompt_parser.CrossAttentionControlAppend",
    "كومبيل_برومبت_بارسير_كروس_اتينتيون_كونترول_سوبستيتوت": "compel.prompt_parser.CrossAttentionControlSubstitute",
    "كومبيل_برومبت_بارسير_كروس_اتينتيون_كونتروليد_فراجمينت": "compel.prompt_parser.CrossAttentionControlledFragment",
    "كومبيل_برومبت_بارسير_كونجونكتيون": "compel.prompt_parser.Conjunction",
    "كومبيل_برومبت_بارسير_لورا_ويغت": "compel.prompt_parser.LoraWeight",
    "كومبيل_ديفوسيرس_تيكستوال_ينفيرسيون_ماناجير_ديفوسيرس_تيكستوال_ينفيرسيون_ماناجير": "compel.diffusers_textual_inversion_manager.DiffusersTextualInversionManager",
    "كومبيل_ديفوسيرس_تيكستوال_ينفيرسيون_ماناجير_ديفوسيرس_تيكستوال_ينفيرسيون_ماناجير_يكسباند_تيكستوال_ينفيرسيون_توكين_يدس_يف_نيسيساري": "compel.diffusers_textual_inversion_manager.DiffusersTextualInversionManager.expand_textual_inversion_token_ids_if_necessary",
    "كومبيل_كروس_اتينتيون_كونترول_ارجومينتس": "compel.cross_attention_control.Arguments",
    "كومبيل_كومبيل_كومبيل": "compel.compel.Compel",
    "كومبيل_كومبيل_كومبيل_بارس_برومبت_نص": "compel.compel.Compel.parse_prompt_string",
    "كومبيل_كومبيل_كومبيل_بويلد_كونديتيونينج_تينسور": "compel.compel.Compel.build_conditioning_tensor",
    "كومبيل_كومبيل_كومبيل_بويلد_كونديتيونينج_تينسور_فور_برومبت_وبجيكت": "compel.compel.Compel.build_conditioning_tensor_for_prompt_object",
    "كومبيل_كومبيل_كومبيل_بويلد_كونديتيونينج_تينسور_فور_كونجونكتيون": "compel.compel.Compel.build_conditioning_tensor_for_conjunction",
    "كومبيل_كومبيل_كومبيل_جلب_توكينس": "compel.compel.Compel.get_tokens",
    "كومبيل_كومبيل_كومبيل_حشو_كونديتيونينج_تينسورس_إلى_سام_طول": "compel.compel.Compel.pad_conditioning_tensors_to_same_length",
    "كومبيل_كومبيل_كومبيل_ديسابل_نو_ويغتس_بيباس": "compel.compel.Compel.disable_no_weights_bypass",
    "كومبيل_كومبيل_كومبيل_ديسكريب_توكينيزاتيون": "compel.compel.Compel.describe_tokenization",
    "كومبيل_كومبيل_كومبيل_ماك_كونديتيونينج_ستشيدولير": "compel.compel.Compel.make_conditioning_scheduler",
    "كومبيل_كونديتيونينج_ستشيدولير_ستاتيك_كونديتيونينج_ستشيدولير": "compel.conditioning_scheduler.StaticConditioningScheduler",
    "كومبيل_كونديتيونينج_ستشيدولير_ستاتيك_كونديتيونينج_ستشيدولير_جلب_كونديتيونينج_فور_ستيب_بكت": "compel.conditioning_scheduler.StaticConditioningScheduler.get_conditioning_for_step_pct",
    "كومبيل_كونديتيونينج_ستشيدولير_كونديتيونينج": "compel.conditioning_scheduler.Conditioning",
    "كومبيل_كونديتيونينج_ستشيدولير_كونديتيونينج_ستشيدولير": "compel.conditioning_scheduler.ConditioningScheduler",
    "كومبيل_كونديتيونينج_ستشيدولير_كونديتيونينج_ستشيدولير_جلب_كونديتيونينج_فور_ستيب_بكت": "compel.conditioning_scheduler.ConditioningScheduler.get_conditioning_for_step_pct",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_SD": "compel.convenience_wrappers.CompelForSD",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_SDXL": "compel.convenience_wrappers.CompelForSDXL",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_SDXL_ديسابل_نو_ويغتس_بيباس": "compel.convenience_wrappers.CompelForSDXL.disable_no_weights_bypass",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_SD_ديسابل_نو_ويغتس_بيباس": "compel.convenience_wrappers.CompelForSD.disable_no_weights_bypass",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_سانا": "compel.convenience_wrappers.CompelForSana",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_سانا_ديسابل_نو_ويغتس_بيباس": "compel.convenience_wrappers.CompelForSana.disable_no_weights_bypass",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_فلوكس": "compel.convenience_wrappers.CompelForFlux",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_فلوكس_ديسابل_نو_ويغتس_بيباس": "compel.convenience_wrappers.CompelForFlux.disable_no_weights_bypass",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_لومينا_2": "compel.convenience_wrappers.CompelForLumina2",
    "كومبيل_كونفينينك_ورابيرس_كومبيل_فور_لومينا_2_ديسابل_نو_ويغتس_بيباس": "compel.convenience_wrappers.CompelForLumina2.disable_no_weights_bypass",
    "كومبيل_كونفينينك_ورابيرس_لابيليد_كونديتيونينج": "compel.convenience_wrappers.LabelledConditioning",
    "كومبيل_يمبيدينجس_بروفيدير_أساس_تيكستوال_ينفيرسيون_ماناجير": "compel.embeddings_provider.BaseTextualInversionManager",
    "كومبيل_يمبيدينجس_بروفيدير_أساس_تيكستوال_ينفيرسيون_ماناجير_يكسباند_تيكستوال_ينفيرسيون_توكين_يدس_يف_نيسيساري": "compel.embeddings_provider.BaseTextualInversionManager.expand_textual_inversion_token_ids_if_necessary",
    "كومبيل_يمبيدينجس_بروفيدير_دونويغت_نمط": "compel.embeddings_provider.DownweightMode",
    "كومبيل_يمبيدينجس_بروفيدير_ريتورنيد_يمبيدينجس_نوع": "compel.embeddings_provider.ReturnedEmbeddingsType",
    "كومبيل_يمبيدينجس_بروفيدير_قسّم_لونج_نص_نمط": "compel.embeddings_provider.SplitLongTextMode",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير": "compel.embeddings_provider.EmbeddingsProvider",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_ابلي_يمبيدينج_ويغتس": "compel.embeddings_provider.EmbeddingsProvider.apply_embedding_weights",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_بويلد_ويغتيد_يمبيدينج_تينسور": "compel.embeddings_provider.EmbeddingsProvider.build_weighted_embedding_tensor",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_جلب_بوليد_يمبيدينجس": "compel.embeddings_provider.EmbeddingsProvider.get_pooled_embeddings",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_جلب_توكين_يدس": "compel.embeddings_provider.EmbeddingsProvider.get_token_ids",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_جلب_توكين_يدس_اند_يكسباند_ويغتس": "compel.embeddings_provider.EmbeddingsProvider.get_token_ids_and_expand_weights",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_جلب_يمبيدينجس_فور_ويغتيد_برومبت_فراجمينتس": "compel.embeddings_provider.EmbeddingsProvider.get_embeddings_for_weighted_prompt_fragments",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_ديسابل_نو_ويغتس_بيباس": "compel.embeddings_provider.EmbeddingsProvider.disable_no_weights_bypass",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي": "compel.embeddings_provider.EmbeddingsProviderMulti",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي_جلب_بوليد_يمبيدينجس": "compel.embeddings_provider.EmbeddingsProviderMulti.get_pooled_embeddings",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي_جلب_توكين_يدس": "compel.embeddings_provider.EmbeddingsProviderMulti.get_token_ids",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي_جلب_يمبيدينجس_فور_ويغتيد_برومبت_فراجمينتس": "compel.embeddings_provider.EmbeddingsProviderMulti.get_embeddings_for_weighted_prompt_fragments",
    "كومبيل_يمبيدينجس_بروفيدير_يمبيدينجس_بروفيدير_مولتي_ديسابل_نو_ويغتس_بيباس": "compel.embeddings_provider.EmbeddingsProviderMulti.disable_no_weights_bypass",
}

COMPEL_CONSTS = {
    "كومبيل_افتراضي_لومينا2_سيستيم_برومبت": "compel.DEFAULT_LUMINA2_SYSTEM_PROMPT",
    "كومبيل_كونفينينك_ورابيرس_افتراضي_لومينا2_سيستيم_برومبت": "compel.convenience_wrappers.DEFAULT_LUMINA2_SYSTEM_PROMPT",
}

IMPORT_MODULES = ['compel', 'compel.compel', 'compel.conditioning_scheduler', 'compel.convenience_wrappers', 'compel.cross_attention_control', 'compel.diffusers_textual_inversion_manager', 'compel.embeddings_provider', 'compel.prompt_parser']
IMPORT_CHECK = r"(?<![\w.])(?:compel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMPEL_HELP = [
    "# compel - مكتبة compel للغة APL",
]

_COMPEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _compel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMPEL_CONSTS:
        return COMPEL_CONSTS[word]
    if word in COMPEL_FUNCS:
        return COMPEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMPEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMPEL_TOKEN.sub(_compel_replace, text)
