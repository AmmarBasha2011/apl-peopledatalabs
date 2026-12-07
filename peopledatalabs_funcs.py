"""مولّد تلقائياً — مكتبة peopledatalabs لـ APL.

مكتبة peopledatalabs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية peopledatalabs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEOPLEDATALABS_FUNCS = {
    "بيوبليداتالابس_ريكويستس_ريكويست": "peopledatalabs.requests.Request",
    "بيوبليداتالابس_ريكويستس_ريكويست_بوست": "peopledatalabs.requests.Request.post",
    "بيوبليداتالابس_ريكويستس_ريكويست_جلب": "peopledatalabs.requests.Request.get",
    "بيوبليداتالابس_سيتينجس_سيتينجس": "peopledatalabs.settings.Settings",
    "بيوبليداتالابس_لوجير_جلب_لوجير": "peopledatalabs.logger.get_logger",
    "بيوبليداتالابس_موديلس_IP_موديل": "peopledatalabs.models.IPModel",
    "بيوبليداتالابس_موديلس_أساس_ريكويست_موديل": "peopledatalabs.models.BaseRequestModel",
    "بيوبليداتالابس_موديلس_أساس_سيرتش_موديل": "peopledatalabs.models.BaseSearchModel",
    "بيوبليداتالابس_موديلس_أساس_سيرتش_موديل_كويري_ور_سقل": "peopledatalabs.models.BaseSearchModel.query_or_sql",
    "بيوبليداتالابس_موديلس_اديتيونال_باراميتيرس_موديل": "peopledatalabs.models.AdditionalParametersModel",
    "بيوبليداتالابس_موديلس_اوتوكومبليت_موديل": "peopledatalabs.models.AutocompleteModel",
    "بيوبليداتالابس_موديلس_بيرسون_بولك_موديل": "peopledatalabs.models.person.BulkModel",
    "بيوبليداتالابس_موديلس_بيرسون_بولك_موديل_موست_يحتوي_بارامس": "peopledatalabs.models.person.BulkModel.must_contain_params",
    "بيوبليداتالابس_موديلس_بيرسون_بيرسون_أساس_موديل": "peopledatalabs.models.person.PersonBaseModel",
    "بيوبليداتالابس_موديلس_بيرسون_بيرسون_أساس_موديل_عند_ليست_واحد": "peopledatalabs.models.person.PersonBaseModel.at_least_one",
    "بيوبليداتالابس_موديلس_بيرسون_بيرسون_بولك_بارامس_موديل": "peopledatalabs.models.person.PersonBulkParamsModel",
    "بيوبليداتالابس_موديلس_بيرسون_تشانجيلوج_موديل": "peopledatalabs.models.person.ChangelogModel",
    "بيوبليداتالابس_موديلس_بيرسون_تشانجيلوج_موديل_تشيك_ريكويريد_فيلدس": "peopledatalabs.models.person.ChangelogModel.check_required_fields",
    "بيوبليداتالابس_موديلس_بيرسون_داتاسيت_ينوم": "peopledatalabs.models.person.DatasetEnum",
    "بيوبليداتالابس_موديلس_بيرسون_سيرتش_موديل": "peopledatalabs.models.person.SearchModel",
    "بيوبليداتالابس_موديلس_بيرسون_سيرتش_موديل_فاليدات_داتاسيتس": "peopledatalabs.models.person.SearchModel.validate_datasets",
    "بيوبليداتالابس_موديلس_بيرسون_يدينتيفي_موديل": "peopledatalabs.models.person.IdentifyModel",
    "بيوبليداتالابس_موديلس_بيرسون_يدينتيفي_موديل_نو_ليستس": "peopledatalabs.models.person.IdentifyModel.no_lists",
    "بيوبليداتالابس_موديلس_بيرسون_ينريتشمينت_موديل": "peopledatalabs.models.person.EnrichmentModel",
    "بيوبليداتالابس_موديلس_جوب_تيتل_موديل": "peopledatalabs.models.JobTitleModel",
    "بيوبليداتالابس_موديلس_ستشول_كلينير_موديل": "peopledatalabs.models.school.CleanerModel",
    "بيوبليداتالابس_موديلس_ستشول_كلينير_موديل_عند_ليست_واحد": "peopledatalabs.models.school.CleanerModel.at_least_one",
    "بيوبليداتالابس_موديلس_فيلد_ينوم": "peopledatalabs.models.FieldEnum",
    "بيوبليداتالابس_موديلس_كومباني_سيرتش_موديل": "peopledatalabs.models.company.SearchModel",
    "بيوبليداتالابس_موديلس_كومباني_كلينير_موديل": "peopledatalabs.models.company.CleanerModel",
    "بيوبليداتالابس_موديلس_كومباني_كلينير_موديل_عند_ليست_واحد": "peopledatalabs.models.company.CleanerModel.at_least_one",
    "بيوبليداتالابس_موديلس_كومباني_كومباني_أساس_موديل": "peopledatalabs.models.company.CompanyBaseModel",
    "بيوبليداتالابس_موديلس_كومباني_كومباني_أساس_موديل_نون_امبيجواوس": "peopledatalabs.models.company.CompanyBaseModel.non_ambiguous",
    "بيوبليداتالابس_موديلس_كومباني_كومباني_بولك_بارامس_موديل": "peopledatalabs.models.company.CompanyBulkParamsModel",
    "بيوبليداتالابس_موديلس_كومباني_كومباني_بولك_موديل": "peopledatalabs.models.company.CompanyBulkModel",
    "بيوبليداتالابس_موديلس_كومباني_كومباني_بولك_موديل_موست_يحتوي_بارامس": "peopledatalabs.models.company.CompanyBulkModel.must_contain_params",
    "بيوبليداتالابس_موديلس_كومباني_ينريتشمينت_موديل": "peopledatalabs.models.company.EnrichmentModel",
    "بيوبليداتالابس_موديلس_لوكاتيون_كلينير_موديل": "peopledatalabs.models.location.CleanerModel",
    "بيوبليداتالابس_مين_PDLPY": "peopledatalabs.main.PDLPY",
    "بيوبليداتالابس_مين_PDLPY_ابي_مفتاح_نوت_لاشيء": "peopledatalabs.main.PDLPY.api_key_not_none",
    "بيوبليداتالابس_مين_PDLPY_اوتوكومبليت": "peopledatalabs.main.PDLPY.autocomplete",
    "بيوبليداتالابس_مين_PDLPY_جوب_تيتل": "peopledatalabs.main.PDLPY.job_title",
    "بيوبليداتالابس_مين_PDLPY_يب": "peopledatalabs.main.PDLPY.ip",
    "بيوبليداتالابس_وتيلس_تشيك_يمبتي_باراميتيرس": "peopledatalabs.utils.check_empty_parameters",
    "بيوبليداتالابس_يرورس_يمبتي_باراميتيرس_استثناء": "peopledatalabs.errors.EmptyParametersException",
    "بيوبليداتالابس_يرورس_ينفاليد_يندبوينت_خطأ": "peopledatalabs.errors.InvalidEndpointError",
    "بيوبليداتالابس_يندبوينتس_بيرسون_بيرسون": "peopledatalabs.endpoints.person.Person",
    "بيوبليداتالابس_يندبوينتس_بيرسون_بيرسون_بولك": "peopledatalabs.endpoints.person.Person.bulk",
    "بيوبليداتالابس_يندبوينتس_بيرسون_بيرسون_تشانجيلوج": "peopledatalabs.endpoints.person.Person.changelog",
    "بيوبليداتالابس_يندبوينتس_بيرسون_بيرسون_ريتريف": "peopledatalabs.endpoints.person.Person.retrieve",
    "بيوبليداتالابس_يندبوينتس_بيرسون_بيرسون_سيرتش": "peopledatalabs.endpoints.person.Person.search",
    "بيوبليداتالابس_يندبوينتس_بيرسون_بيرسون_يدينتيفي": "peopledatalabs.endpoints.person.Person.identify",
    "بيوبليداتالابس_يندبوينتس_بيرسون_بيرسون_ينريتشمينت": "peopledatalabs.endpoints.person.Person.enrichment",
    "بيوبليداتالابس_يندبوينتس_ستشول_ستشول": "peopledatalabs.endpoints.school.School",
    "بيوبليداتالابس_يندبوينتس_ستشول_ستشول_كلينير": "peopledatalabs.endpoints.school.School.cleaner",
    "بيوبليداتالابس_يندبوينتس_كومباني_كومباني": "peopledatalabs.endpoints.company.Company",
    "بيوبليداتالابس_يندبوينتس_كومباني_كومباني_بولك": "peopledatalabs.endpoints.company.Company.bulk",
    "بيوبليداتالابس_يندبوينتس_كومباني_كومباني_سيرتش": "peopledatalabs.endpoints.company.Company.search",
    "بيوبليداتالابس_يندبوينتس_كومباني_كومباني_كلينير": "peopledatalabs.endpoints.company.Company.cleaner",
    "بيوبليداتالابس_يندبوينتس_كومباني_كومباني_ينريتشمينت": "peopledatalabs.endpoints.company.Company.enrichment",
    "بيوبليداتالابس_يندبوينتس_لوكاتيون_لوكاتيون": "peopledatalabs.endpoints.location.Location",
    "بيوبليداتالابس_يندبوينتس_لوكاتيون_لوكاتيون_كلينير": "peopledatalabs.endpoints.location.Location.cleaner",
    "بيوبليداتالابس_يندبوينتس_يندبوينت": "peopledatalabs.endpoints.Endpoint",
    "بيوبليداتالابس_يندبوينتس_يندبوينت_جلب_ورل": "peopledatalabs.endpoints.Endpoint.get_url",
}

PEOPLEDATALABS_CONSTS = {
}

IMPORT_MODULES = ['peopledatalabs', 'peopledatalabs.endpoints', 'peopledatalabs.endpoints.company', 'peopledatalabs.endpoints.location', 'peopledatalabs.endpoints.person', 'peopledatalabs.endpoints.school', 'peopledatalabs.errors', 'peopledatalabs.logger', 'peopledatalabs.main', 'peopledatalabs.models', 'peopledatalabs.models.company', 'peopledatalabs.models.location', 'peopledatalabs.models.person', 'peopledatalabs.models.school', 'peopledatalabs.requests', 'peopledatalabs.settings', 'peopledatalabs.utils']
IMPORT_CHECK = r"(?<![\w.])(?:peopledatalabs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEOPLEDATALABS_HELP = [
    "# peopledatalabs - مكتبة peopledatalabs للغة APL",
]

_PEOPLEDATALABS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _peopledatalabs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEOPLEDATALABS_CONSTS:
        return PEOPLEDATALABS_CONSTS[word]
    if word in PEOPLEDATALABS_FUNCS:
        return PEOPLEDATALABS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEOPLEDATALABS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEOPLEDATALABS_TOKEN.sub(_peopledatalabs_replace, text)
