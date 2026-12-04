"""مولّد تلقائياً — مكتبة versioningit لـ APL.

مكتبة versioningit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية versioningit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VERSIONINGIT_FUNCS = {
    "فيرسيونينجيت_إعداد_إعداد": "versioningit.config.Config",
    "فيرسيونينجيت_إعداد_إعداد_بارس_تومل_ملف": "versioningit.config.Config.parse_toml_file",
    "فيرسيونينجيت_إعداد_إعداد_بارس_سيكتيون": "versioningit.config.Config.parse_section",
    "فيرسيونينجيت_إعداد_إعداد_بارس_ميثود_سبيك": "versioningit.config.Config.parse_method_spec",
    "فيرسيونينجيت_إعداد_إعداد_بارس_وبج": "versioningit.config.Config.parse_obj",
    "فيرسيونينجيت_إعداد_إعداد_سيكتيون": "versioningit.config.ConfigSection",
    "فيرسيونينجيت_إعداد_إعداد_سيكتيون_حمّل": "versioningit.config.ConfigSection.load",
    "فيرسيونينجيت_إعداد_اتر_2_مفتاح": "versioningit.config.attr2key",
    "فيرسيونينجيت_التالي_فيرسيون_التالي_سماليست_ريليس_فيرسيون": "versioningit.next_version.next_smallest_release_version",
    "فيرسيونينجيت_التالي_فيرسيون_التالي_سماليست_فيرسيون": "versioningit.next_version.next_smallest_version",
    "فيرسيونينجيت_التالي_فيرسيون_التالي_مينور_ريليس_فيرسيون": "versioningit.next_version.next_minor_release_version",
    "فيرسيونينجيت_التالي_فيرسيون_التالي_مينور_فيرسيون": "versioningit.next_version.next_minor_version",
    "فيرسيونينجيت_التالي_فيرسيون_باسيك_فيرسيون": "versioningit.next_version.BasicVersion",
    "فيرسيونينجيت_التالي_فيرسيون_باسيك_فيرسيون_بارس": "versioningit.next_version.BasicVersion.parse",
    "فيرسيونينجيت_التالي_فيرسيون_نول_التالي_فيرسيون": "versioningit.next_version.null_next_version",
    "فيرسيونينجيت_باسيكس_باسيك_اكتب": "versioningit.basics.basic_write",
    "فيرسيونينجيت_باسيكس_باسيك_تاج_2_فيرسيون": "versioningit.basics.basic_tag2version",
    "فيرسيونينجيت_باسيكس_باسيك_تيمبلات_فيلدس": "versioningit.basics.basic_template_fields",
    "فيرسيونينجيت_باسيكس_باسيك_فورمات": "versioningit.basics.basic_format",
    "فيرسيونينجيت_تسجيل_بارس_سجل_ليفيل": "versioningit.logging.parse_log_level",
    "فيرسيونينجيت_تسجيل_جلب_ينف_لوجليفيل": "versioningit.logging.get_env_loglevel",
    "فيرسيونينجيت_تسجيل_ديدياومين": "versioningit.logging.didyoumean",
    "فيرسيونينجيت_تسجيل_وارن_باد_فيرسيون": "versioningit.logging.warn_bad_version",
    "فيرسيونينجيت_تسجيل_وارن_يكسترا_فيلدس": "versioningit.logging.warn_extra_fields",
    "فيرسيونينجيت_تسجيل_ينيت_تسجيل": "versioningit.logging.init_logging",
    "فيرسيونينجيت_جيت_جيت_ريبو": "versioningit.git.GitRepo",
    "فيرسيونينجيت_جيت_جيت_ريبو_اقرأ": "versioningit.git.GitRepo.read",
    "فيرسيونينجيت_جيت_جيت_ريبو_جلب_برانتش": "versioningit.git.GitRepo.get_branch",
    "فيرسيونينجيت_جيت_جيت_ريبو_ديسكريب": "versioningit.git.GitRepo.describe",
    "فيرسيونينجيت_جيت_جيت_ريبو_ينسور_هل_ريبو": "versioningit.git.GitRepo.ensure_is_repo",
    "فيرسيونينجيت_جيت_ديسكريب": "versioningit.git.Describe",
    "فيرسيونينجيت_جيت_ديسكريب_بارس": "versioningit.git.Describe.parse",
    "فيرسيونينجيت_جيت_ديسكريب_جيت": "versioningit.git.describe_git",
    "فيرسيونينجيت_جيت_ديسكريب_جيت_ارتشيف": "versioningit.git.describe_git_archive",
    "فيرسيونينجيت_جيت_ديسكريب_جيت_كور": "versioningit.git.describe_git_core",
    "فيرسيونينجيت_جيت_ديسكريب_وبتس": "versioningit.git.DescribeOpts",
    "فيرسيونينجيت_جيت_ديسكريب_وبتس_اس_ارجس": "versioningit.git.DescribeOpts.as_args",
    "فيرسيونينجيت_جيت_ديسكريب_وبتس_اس_كمدلين_نص": "versioningit.git.DescribeOpts.as_cmdline_str",
    "فيرسيونينجيت_جيت_ديسكريب_وبتس_بارس_ديسكريب_سوبست": "versioningit.git.DescribeOpts.parse_describe_subst",
    "فيرسيونينجيت_كور_VCS_ديسكريبتيون": "versioningit.core.VCSDescription",
    "فيرسيونينجيت_كور_جلب_التالي_فيرسيون": "versioningit.core.get_next_version",
    "فيرسيونينجيت_كور_جلب_تيمبلات_فيلدس_فروم_ديستريبوتيون": "versioningit.core.get_template_fields_from_distribution",
    "فيرسيونينجيت_كور_جلب_فيرسيون": "versioningit.core.get_version",
    "فيرسيونينجيت_كور_جلب_فيرسيون_فروم_بكج_معلومات": "versioningit.core.get_version_from_pkg_info",
    "فيرسيونينجيت_كور_ريبورت": "versioningit.core.Report",
    "فيرسيونينجيت_كور_شغّل_ونبويلد": "versioningit.core.run_onbuild",
    "فيرسيونينجيت_كور_فالباك_ريبورت": "versioningit.core.FallbackReport",
    "فيرسيونينجيت_كور_فيرسيونينجيت": "versioningit.core.Versioningit",
    "فيرسيونينجيت_كور_فيرسيونينجيت_جلب_فيرسيون": "versioningit.core.Versioningit.get_version",
    "فيرسيونينجيت_كور_فيرسيونينجيت_دو_اكتب": "versioningit.core.Versioningit.do_write",
    "فيرسيونينجيت_كور_فيرسيونينجيت_دو_التالي_فيرسيون": "versioningit.core.Versioningit.do_next_version",
    "فيرسيونينجيت_كور_فيرسيونينجيت_دو_تاج_2_فيرسيون": "versioningit.core.Versioningit.do_tag2version",
    "فيرسيونينجيت_كور_فيرسيونينجيت_دو_تيمبلات_فيلدس": "versioningit.core.Versioningit.do_template_fields",
    "فيرسيونينجيت_كور_فيرسيونينجيت_دو_فكس": "versioningit.core.Versioningit.do_vcs",
    "فيرسيونينجيت_كور_فيرسيونينجيت_دو_فورمات": "versioningit.core.Versioningit.do_format",
    "فيرسيونينجيت_كور_فيرسيونينجيت_دو_ونبويلد": "versioningit.core.Versioningit.do_onbuild",
    "فيرسيونينجيت_كور_فيرسيونينجيت_شغّل": "versioningit.core.Versioningit.run",
    "فيرسيونينجيت_كور_فيرسيونينجيت_فروم_إعداد": "versioningit.core.Versioningit.from_config",
    "فيرسيونينجيت_كور_فيرسيونينجيت_فروم_بروجيكت_دير": "versioningit.core.Versioningit.from_project_dir",
    "فيرسيونينجيت_ميثودس_فيرسيونينجيت_ميثود": "versioningit.methods.VersioningitMethod",
    "فيرسيونينجيت_ميثودس_كالابل_سبيك": "versioningit.methods.CallableSpec",
    "فيرسيونينجيت_ميثودس_كالابل_سبيك_حمّل": "versioningit.methods.CallableSpec.load",
    "فيرسيونينجيت_ميثودس_كوستوم_ميثود_سبيك": "versioningit.methods.CustomMethodSpec",
    "فيرسيونينجيت_ميثودس_كوستوم_ميثود_سبيك_حمّل": "versioningit.methods.CustomMethodSpec.load",
    "فيرسيونينجيت_ميثودس_ميثود_سبيك": "versioningit.methods.MethodSpec",
    "فيرسيونينجيت_ميثودس_ميثود_سبيك_حمّل": "versioningit.methods.MethodSpec.load",
    "فيرسيونينجيت_ميثودس_ينتري_بوينت_سبيك": "versioningit.methods.EntryPointSpec",
    "فيرسيونينجيت_ميثودس_ينتري_بوينت_سبيك_حمّل": "versioningit.methods.EntryPointSpec.load",
    "فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك": "versioningit.hatch.VersioningitSource",
    "فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك_جلب_تيمبلات_فيلدس": "versioningit.hatch.VersioningitSource.get_template_fields",
    "فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك_جلب_فيرسيون_بيانات": "versioningit.hatch.VersioningitSource.get_version_data",
    "فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك_ضبط_فيرسيون": "versioningit.hatch.VersioningitSource.set_version",
    "فيرسيونينجيت_هاتش_هاتش_ريجيستير_بويلد_هوك": "versioningit.hatch.hatch_register_build_hook",
    "فيرسيونينجيت_هاتش_هاتش_ريجيستير_فيرسيون_ساورك": "versioningit.hatch.hatch_register_version_source",
    "فيرسيونينجيت_هاتش_ونبويلد_هوك": "versioningit.hatch.OnbuildHook",
    "فيرسيونينجيت_هاتش_ونبويلد_هوك_فيناليز": "versioningit.hatch.OnbuildHook.finalize",
    "فيرسيونينجيت_هاتش_ونبويلد_هوك_ينيتياليز": "versioningit.hatch.OnbuildHook.initialize",
    "فيرسيونينجيت_هج_HG_ريبو": "versioningit.hg.HGRepo",
    "فيرسيونينجيت_هج_HG_ريبو_اقرأ": "versioningit.hg.HGRepo.read",
    "فيرسيونينجيت_هج_HG_ريبو_ينسور_هل_ريبو": "versioningit.hg.HGRepo.ensure_is_repo",
    "فيرسيونينجيت_هج_بارس_هج_ارتشيفال": "versioningit.hg.parse_hg_archival",
    "فيرسيونينجيت_هج_ديسكريب_هج": "versioningit.hg.describe_hg",
    "فيرسيونينجيت_هوك_سيتوبتولس_فيناليزير": "versioningit.hook.setuptools_finalizer",
    "فيرسيونينجيت_وتيل_بارس_فيرسيون_فروم_ميتاداتا": "versioningit.util.parse_version_from_metadata",
    "فيرسيونينجيت_وتيل_جلب_بويلد_تاريخ": "versioningit.util.get_build_date",
    "فيرسيونينجيت_وتيل_رونكمد": "versioningit.util.runcmd",
    "فيرسيونينجيت_وتيل_ريبر_صف": "versioningit.util.repr_tuple",
    "فيرسيونينجيت_وتيل_ريدكمد": "versioningit.util.readcmd",
    "فيرسيونينجيت_وتيل_ستريب_بريفيكس": "versioningit.util.strip_prefix",
    "فيرسيونينجيت_وتيل_ستريب_سوفيكس": "versioningit.util.strip_suffix",
    "فيرسيونينجيت_وتيل_شوكمد": "versioningit.util.showcmd",
    "فيرسيونينجيت_وتيل_فرومتيميستامب": "versioningit.util.fromtimestamp",
    "فيرسيونينجيت_وتيل_قائمة_نص_جوارد": "versioningit.util.list_str_guard",
    "فيرسيونينجيت_وتيل_قريبر": "versioningit.util.qqrepr",
    "فيرسيونينجيت_وتيل_قسّم_بيب_440_فيرسيون": "versioningit.util.split_pep440_version",
    "فيرسيونينجيت_وتيل_قسّم_فيرسيون": "versioningit.util.split_version",
    "فيرسيونينجيت_وتيل_منطقي_جوارد": "versioningit.util.bool_guard",
    "فيرسيونينجيت_وتيل_نص_جوارد": "versioningit.util.str_guard",
    "فيرسيونينجيت_وتيل_هل_سديست": "versioningit.util.is_sdist",
    "فيرسيونينجيت_وتيل_وبتيونال_نص_جوارد": "versioningit.util.optional_str_guard",
    "فيرسيونينجيت_وتيل_ينسور_تيرميناتيد": "versioningit.util.ensure_terminated",
    "فيرسيونينجيت_ونبويلد_ريبلاك_فيرسيون_ونبويلد": "versioningit.onbuild.replace_version_onbuild",
    "فيرسيونينجيت_ونبويلد_سيتوبتولس_ملف_بروفيدير": "versioningit.onbuild.SetuptoolsFileProvider",
    "فيرسيونينجيت_ونبويلد_سيتوبتولس_ملف_بروفيدير_جلب_ملف": "versioningit.onbuild.SetuptoolsFileProvider.get_file",
    "فيرسيونينجيت_ونبويلد_سيتوبتولس_ونبويلد_ملف": "versioningit.onbuild.SetuptoolsOnbuildFile",
    "فيرسيونينجيت_ونبويلد_سيتوبتولس_ونبويلد_ملف_افتح": "versioningit.onbuild.SetuptoolsOnbuildFile.open",
    "فيرسيونينجيت_ونبويلد_هاتش_ملف_بروفيدير": "versioningit.onbuild.HatchFileProvider",
    "فيرسيونينجيت_ونبويلد_هاتش_ملف_بروفيدير_جلب_فورك_تضمين": "versioningit.onbuild.HatchFileProvider.get_force_include",
    "فيرسيونينجيت_ونبويلد_هاتش_ملف_بروفيدير_جلب_ملف": "versioningit.onbuild.HatchFileProvider.get_file",
    "فيرسيونينجيت_ونبويلد_هاتش_ونبويلد_ملف": "versioningit.onbuild.HatchOnbuildFile",
    "فيرسيونينجيت_ونبويلد_هاتش_ونبويلد_ملف_افتح": "versioningit.onbuild.HatchOnbuildFile.open",
    "فيرسيونينجيت_ونبويلد_ونبويلد_ملف": "versioningit.onbuild.OnbuildFile",
    "فيرسيونينجيت_ونبويلد_ونبويلد_ملف_افتح": "versioningit.onbuild.OnbuildFile.open",
    "فيرسيونينجيت_ونبويلد_ونبويلد_ملف_بروفيدير": "versioningit.onbuild.OnbuildFileProvider",
    "فيرسيونينجيت_ونبويلد_ونبويلد_ملف_بروفيدير_جلب_ملف": "versioningit.onbuild.OnbuildFileProvider.get_file",
    "فيرسيونينجيت_يرورس_إعداد_خطأ": "versioningit.errors.ConfigError",
    "فيرسيونينجيت_يرورس_خطأ": "versioningit.errors.Error",
    "فيرسيونينجيت_يرورس_ميثود_خطأ": "versioningit.errors.MethodError",
    "فيرسيونينجيت_يرورس_نو_إعداد_سيكتيون_خطأ": "versioningit.errors.NoConfigSectionError",
    "فيرسيونينجيت_يرورس_نو_إعداد_ملف_خطأ": "versioningit.errors.NoConfigFileError",
    "فيرسيونينجيت_يرورس_نو_تاج_خطأ": "versioningit.errors.NoTagError",
    "فيرسيونينجيت_يرورس_نوت_VCS_خطأ": "versioningit.errors.NotVCSError",
    "فيرسيونينجيت_يرورس_نوت_سديست_خطأ": "versioningit.errors.NotSdistError",
    "فيرسيونينجيت_يرورس_نوت_فيرسيونينجيت_خطأ": "versioningit.errors.NotVersioningitError",
    "فيرسيونينجيت_يرورس_ينفاليد_تاج_خطأ": "versioningit.errors.InvalidTagError",
    "فيرسيونينجيت_يرورس_ينفاليد_فيرسيون_خطأ": "versioningit.errors.InvalidVersionError",
}

VERSIONINGIT_CONSTS = {
    "فيرسيونينجيت_كور_TYPE_تشيكينج": "versioningit.core.TYPE_CHECKING",
    "فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك_بلوجين_NAME": "versioningit.hatch.VersioningitSource.PLUGIN_NAME",
    "فيرسيونينجيت_هاتش_ونبويلد_هوك_بلوجين_NAME": "versioningit.hatch.OnbuildHook.PLUGIN_NAME",
    "فيرسيونينجيت_هوك_TYPE_تشيكينج": "versioningit.hook.TYPE_CHECKING",
    "فيرسيونينجيت_ونبويلد_TYPE_تشيكينج": "versioningit.onbuild.TYPE_CHECKING",
}

IMPORT_MODULES = ['versioningit', 'versioningit.basics', 'versioningit.config', 'versioningit.core', 'versioningit.errors', 'versioningit.get_cmdclasses', 'versioningit.git', 'versioningit.hatch', 'versioningit.hg', 'versioningit.hook', 'versioningit.logging', 'versioningit.methods', 'versioningit.next_version', 'versioningit.onbuild', 'versioningit.util']
IMPORT_CHECK = r"(?<![\w.])(?:versioningit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VERSIONINGIT_HELP = [
    "# versioningit - مكتبة versioningit للغة APL",
]

_VERSIONINGIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _versioningit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VERSIONINGIT_CONSTS:
        return VERSIONINGIT_CONSTS[word]
    if word in VERSIONINGIT_FUNCS:
        return VERSIONINGIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VERSIONINGIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VERSIONINGIT_TOKEN.sub(_versioningit_replace, text)
