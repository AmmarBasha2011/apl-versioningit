Last updated: 2026-12-04

# مكتبة versioningit للغة APL

مكتبة versioningit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `versioningit`.

## التثبيت

```
عمار مكتبة تحميل versioningit
```

أو من داخل مشروعك:

```apl
استورد versioningit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `versioningit`، فلازم تكون متسطبة:

```
pip install versioningit
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 126، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيرسيونينجيت_إعداد_إعداد` | `versioningit.config.Config` | دالة |
| `فيرسيونينجيت_إعداد_إعداد_بارس_تومل_ملف` | `versioningit.config.Config.parse_toml_file` | دالة |
| `فيرسيونينجيت_إعداد_إعداد_بارس_سيكتيون` | `versioningit.config.Config.parse_section` | دالة |
| `فيرسيونينجيت_إعداد_إعداد_بارس_ميثود_سبيك` | `versioningit.config.Config.parse_method_spec` | دالة |
| `فيرسيونينجيت_إعداد_إعداد_بارس_وبج` | `versioningit.config.Config.parse_obj` | دالة |
| `فيرسيونينجيت_إعداد_إعداد_سيكتيون` | `versioningit.config.ConfigSection` | دالة |
| `فيرسيونينجيت_إعداد_إعداد_سيكتيون_حمّل` | `versioningit.config.ConfigSection.load` | دالة |
| `فيرسيونينجيت_إعداد_اتر_2_مفتاح` | `versioningit.config.attr2key` | دالة |
| `فيرسيونينجيت_التالي_فيرسيون_التالي_سماليست_ريليس_فيرسيون` | `versioningit.next_version.next_smallest_release_version` | دالة |
| `فيرسيونينجيت_التالي_فيرسيون_التالي_سماليست_فيرسيون` | `versioningit.next_version.next_smallest_version` | دالة |
| `فيرسيونينجيت_التالي_فيرسيون_التالي_مينور_ريليس_فيرسيون` | `versioningit.next_version.next_minor_release_version` | دالة |
| `فيرسيونينجيت_التالي_فيرسيون_التالي_مينور_فيرسيون` | `versioningit.next_version.next_minor_version` | دالة |
| `فيرسيونينجيت_التالي_فيرسيون_باسيك_فيرسيون` | `versioningit.next_version.BasicVersion` | دالة |
| `فيرسيونينجيت_التالي_فيرسيون_باسيك_فيرسيون_بارس` | `versioningit.next_version.BasicVersion.parse` | دالة |
| `فيرسيونينجيت_التالي_فيرسيون_نول_التالي_فيرسيون` | `versioningit.next_version.null_next_version` | دالة |
| `فيرسيونينجيت_باسيكس_باسيك_اكتب` | `versioningit.basics.basic_write` | دالة |
| `فيرسيونينجيت_باسيكس_باسيك_تاج_2_فيرسيون` | `versioningit.basics.basic_tag2version` | دالة |
| `فيرسيونينجيت_باسيكس_باسيك_تيمبلات_فيلدس` | `versioningit.basics.basic_template_fields` | دالة |
| `فيرسيونينجيت_باسيكس_باسيك_فورمات` | `versioningit.basics.basic_format` | دالة |
| `فيرسيونينجيت_تسجيل_بارس_سجل_ليفيل` | `versioningit.logging.parse_log_level` | دالة |
| `فيرسيونينجيت_تسجيل_جلب_ينف_لوجليفيل` | `versioningit.logging.get_env_loglevel` | دالة |
| `فيرسيونينجيت_تسجيل_ديدياومين` | `versioningit.logging.didyoumean` | دالة |
| `فيرسيونينجيت_تسجيل_وارن_باد_فيرسيون` | `versioningit.logging.warn_bad_version` | دالة |
| `فيرسيونينجيت_تسجيل_وارن_يكسترا_فيلدس` | `versioningit.logging.warn_extra_fields` | دالة |
| `فيرسيونينجيت_تسجيل_ينيت_تسجيل` | `versioningit.logging.init_logging` | دالة |
| `فيرسيونينجيت_جيت_جيت_ريبو` | `versioningit.git.GitRepo` | دالة |
| `فيرسيونينجيت_جيت_جيت_ريبو_اقرأ` | `versioningit.git.GitRepo.read` | دالة |
| `فيرسيونينجيت_جيت_جيت_ريبو_جلب_برانتش` | `versioningit.git.GitRepo.get_branch` | دالة |
| `فيرسيونينجيت_جيت_جيت_ريبو_ديسكريب` | `versioningit.git.GitRepo.describe` | دالة |
| `فيرسيونينجيت_جيت_جيت_ريبو_ينسور_هل_ريبو` | `versioningit.git.GitRepo.ensure_is_repo` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب` | `versioningit.git.Describe` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب_بارس` | `versioningit.git.Describe.parse` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب_جيت` | `versioningit.git.describe_git` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب_جيت_ارتشيف` | `versioningit.git.describe_git_archive` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب_جيت_كور` | `versioningit.git.describe_git_core` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب_وبتس` | `versioningit.git.DescribeOpts` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب_وبتس_اس_ارجس` | `versioningit.git.DescribeOpts.as_args` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب_وبتس_اس_كمدلين_نص` | `versioningit.git.DescribeOpts.as_cmdline_str` | دالة |
| `فيرسيونينجيت_جيت_ديسكريب_وبتس_بارس_ديسكريب_سوبست` | `versioningit.git.DescribeOpts.parse_describe_subst` | دالة |
| `فيرسيونينجيت_كور_VCS_ديسكريبتيون` | `versioningit.core.VCSDescription` | دالة |
| `فيرسيونينجيت_كور_جلب_التالي_فيرسيون` | `versioningit.core.get_next_version` | دالة |
| `فيرسيونينجيت_كور_جلب_تيمبلات_فيلدس_فروم_ديستريبوتيون` | `versioningit.core.get_template_fields_from_distribution` | دالة |
| `فيرسيونينجيت_كور_جلب_فيرسيون` | `versioningit.core.get_version` | دالة |
| `فيرسيونينجيت_كور_جلب_فيرسيون_فروم_بكج_معلومات` | `versioningit.core.get_version_from_pkg_info` | دالة |
| `فيرسيونينجيت_كور_ريبورت` | `versioningit.core.Report` | دالة |
| `فيرسيونينجيت_كور_شغّل_ونبويلد` | `versioningit.core.run_onbuild` | دالة |
| `فيرسيونينجيت_كور_فالباك_ريبورت` | `versioningit.core.FallbackReport` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت` | `versioningit.core.Versioningit` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_جلب_فيرسيون` | `versioningit.core.Versioningit.get_version` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_دو_اكتب` | `versioningit.core.Versioningit.do_write` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_دو_التالي_فيرسيون` | `versioningit.core.Versioningit.do_next_version` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_دو_تاج_2_فيرسيون` | `versioningit.core.Versioningit.do_tag2version` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_دو_تيمبلات_فيلدس` | `versioningit.core.Versioningit.do_template_fields` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_دو_فكس` | `versioningit.core.Versioningit.do_vcs` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_دو_فورمات` | `versioningit.core.Versioningit.do_format` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_دو_ونبويلد` | `versioningit.core.Versioningit.do_onbuild` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_شغّل` | `versioningit.core.Versioningit.run` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_فروم_إعداد` | `versioningit.core.Versioningit.from_config` | دالة |
| `فيرسيونينجيت_كور_فيرسيونينجيت_فروم_بروجيكت_دير` | `versioningit.core.Versioningit.from_project_dir` | دالة |
| `فيرسيونينجيت_ميثودس_فيرسيونينجيت_ميثود` | `versioningit.methods.VersioningitMethod` | دالة |
| `فيرسيونينجيت_ميثودس_كالابل_سبيك` | `versioningit.methods.CallableSpec` | دالة |
| `فيرسيونينجيت_ميثودس_كالابل_سبيك_حمّل` | `versioningit.methods.CallableSpec.load` | دالة |
| `فيرسيونينجيت_ميثودس_كوستوم_ميثود_سبيك` | `versioningit.methods.CustomMethodSpec` | دالة |
| `فيرسيونينجيت_ميثودس_كوستوم_ميثود_سبيك_حمّل` | `versioningit.methods.CustomMethodSpec.load` | دالة |
| `فيرسيونينجيت_ميثودس_ميثود_سبيك` | `versioningit.methods.MethodSpec` | دالة |
| `فيرسيونينجيت_ميثودس_ميثود_سبيك_حمّل` | `versioningit.methods.MethodSpec.load` | دالة |
| `فيرسيونينجيت_ميثودس_ينتري_بوينت_سبيك` | `versioningit.methods.EntryPointSpec` | دالة |
| `فيرسيونينجيت_ميثودس_ينتري_بوينت_سبيك_حمّل` | `versioningit.methods.EntryPointSpec.load` | دالة |
| `فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك` | `versioningit.hatch.VersioningitSource` | دالة |
| `فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك_جلب_تيمبلات_فيلدس` | `versioningit.hatch.VersioningitSource.get_template_fields` | دالة |
| `فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك_جلب_فيرسيون_بيانات` | `versioningit.hatch.VersioningitSource.get_version_data` | دالة |
| `فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك_ضبط_فيرسيون` | `versioningit.hatch.VersioningitSource.set_version` | دالة |
| `فيرسيونينجيت_هاتش_هاتش_ريجيستير_بويلد_هوك` | `versioningit.hatch.hatch_register_build_hook` | دالة |
| `فيرسيونينجيت_هاتش_هاتش_ريجيستير_فيرسيون_ساورك` | `versioningit.hatch.hatch_register_version_source` | دالة |
| `فيرسيونينجيت_هاتش_ونبويلد_هوك` | `versioningit.hatch.OnbuildHook` | دالة |
| `فيرسيونينجيت_هاتش_ونبويلد_هوك_فيناليز` | `versioningit.hatch.OnbuildHook.finalize` | دالة |
| `فيرسيونينجيت_هاتش_ونبويلد_هوك_ينيتياليز` | `versioningit.hatch.OnbuildHook.initialize` | دالة |
| `فيرسيونينجيت_هج_HG_ريبو` | `versioningit.hg.HGRepo` | دالة |
| `فيرسيونينجيت_هج_HG_ريبو_اقرأ` | `versioningit.hg.HGRepo.read` | دالة |
| `فيرسيونينجيت_هج_HG_ريبو_ينسور_هل_ريبو` | `versioningit.hg.HGRepo.ensure_is_repo` | دالة |
| `فيرسيونينجيت_هج_بارس_هج_ارتشيفال` | `versioningit.hg.parse_hg_archival` | دالة |
| `فيرسيونينجيت_هج_ديسكريب_هج` | `versioningit.hg.describe_hg` | دالة |
| `فيرسيونينجيت_هوك_سيتوبتولس_فيناليزير` | `versioningit.hook.setuptools_finalizer` | دالة |
| `فيرسيونينجيت_وتيل_بارس_فيرسيون_فروم_ميتاداتا` | `versioningit.util.parse_version_from_metadata` | دالة |
| `فيرسيونينجيت_وتيل_جلب_بويلد_تاريخ` | `versioningit.util.get_build_date` | دالة |
| `فيرسيونينجيت_وتيل_رونكمد` | `versioningit.util.runcmd` | دالة |
| `فيرسيونينجيت_وتيل_ريبر_صف` | `versioningit.util.repr_tuple` | دالة |
| `فيرسيونينجيت_وتيل_ريدكمد` | `versioningit.util.readcmd` | دالة |
| `فيرسيونينجيت_وتيل_ستريب_بريفيكس` | `versioningit.util.strip_prefix` | دالة |
| `فيرسيونينجيت_وتيل_ستريب_سوفيكس` | `versioningit.util.strip_suffix` | دالة |
| `فيرسيونينجيت_وتيل_شوكمد` | `versioningit.util.showcmd` | دالة |
| `فيرسيونينجيت_وتيل_فرومتيميستامب` | `versioningit.util.fromtimestamp` | دالة |
| `فيرسيونينجيت_وتيل_قائمة_نص_جوارد` | `versioningit.util.list_str_guard` | دالة |
| `فيرسيونينجيت_وتيل_قريبر` | `versioningit.util.qqrepr` | دالة |
| `فيرسيونينجيت_وتيل_قسّم_بيب_440_فيرسيون` | `versioningit.util.split_pep440_version` | دالة |
| `فيرسيونينجيت_وتيل_قسّم_فيرسيون` | `versioningit.util.split_version` | دالة |
| `فيرسيونينجيت_وتيل_منطقي_جوارد` | `versioningit.util.bool_guard` | دالة |
| `فيرسيونينجيت_وتيل_نص_جوارد` | `versioningit.util.str_guard` | دالة |
| `فيرسيونينجيت_وتيل_هل_سديست` | `versioningit.util.is_sdist` | دالة |
| `فيرسيونينجيت_وتيل_وبتيونال_نص_جوارد` | `versioningit.util.optional_str_guard` | دالة |
| `فيرسيونينجيت_وتيل_ينسور_تيرميناتيد` | `versioningit.util.ensure_terminated` | دالة |
| `فيرسيونينجيت_ونبويلد_ريبلاك_فيرسيون_ونبويلد` | `versioningit.onbuild.replace_version_onbuild` | دالة |
| `فيرسيونينجيت_ونبويلد_سيتوبتولس_ملف_بروفيدير` | `versioningit.onbuild.SetuptoolsFileProvider` | دالة |
| `فيرسيونينجيت_ونبويلد_سيتوبتولس_ملف_بروفيدير_جلب_ملف` | `versioningit.onbuild.SetuptoolsFileProvider.get_file` | دالة |
| `فيرسيونينجيت_ونبويلد_سيتوبتولس_ونبويلد_ملف` | `versioningit.onbuild.SetuptoolsOnbuildFile` | دالة |
| `فيرسيونينجيت_ونبويلد_سيتوبتولس_ونبويلد_ملف_افتح` | `versioningit.onbuild.SetuptoolsOnbuildFile.open` | دالة |
| `فيرسيونينجيت_ونبويلد_هاتش_ملف_بروفيدير` | `versioningit.onbuild.HatchFileProvider` | دالة |
| `فيرسيونينجيت_ونبويلد_هاتش_ملف_بروفيدير_جلب_فورك_تضمين` | `versioningit.onbuild.HatchFileProvider.get_force_include` | دالة |
| `فيرسيونينجيت_ونبويلد_هاتش_ملف_بروفيدير_جلب_ملف` | `versioningit.onbuild.HatchFileProvider.get_file` | دالة |
| `فيرسيونينجيت_ونبويلد_هاتش_ونبويلد_ملف` | `versioningit.onbuild.HatchOnbuildFile` | دالة |
| `فيرسيونينجيت_ونبويلد_هاتش_ونبويلد_ملف_افتح` | `versioningit.onbuild.HatchOnbuildFile.open` | دالة |
| `فيرسيونينجيت_ونبويلد_ونبويلد_ملف` | `versioningit.onbuild.OnbuildFile` | دالة |
| `فيرسيونينجيت_ونبويلد_ونبويلد_ملف_افتح` | `versioningit.onbuild.OnbuildFile.open` | دالة |
| `فيرسيونينجيت_ونبويلد_ونبويلد_ملف_بروفيدير` | `versioningit.onbuild.OnbuildFileProvider` | دالة |
| `فيرسيونينجيت_ونبويلد_ونبويلد_ملف_بروفيدير_جلب_ملف` | `versioningit.onbuild.OnbuildFileProvider.get_file` | دالة |
| `فيرسيونينجيت_يرورس_إعداد_خطأ` | `versioningit.errors.ConfigError` | دالة |
| `فيرسيونينجيت_يرورس_خطأ` | `versioningit.errors.Error` | دالة |
| `فيرسيونينجيت_يرورس_ميثود_خطأ` | `versioningit.errors.MethodError` | دالة |
| `فيرسيونينجيت_يرورس_نو_إعداد_سيكتيون_خطأ` | `versioningit.errors.NoConfigSectionError` | دالة |
| `فيرسيونينجيت_يرورس_نو_إعداد_ملف_خطأ` | `versioningit.errors.NoConfigFileError` | دالة |
| `فيرسيونينجيت_يرورس_نو_تاج_خطأ` | `versioningit.errors.NoTagError` | دالة |
| `فيرسيونينجيت_يرورس_نوت_VCS_خطأ` | `versioningit.errors.NotVCSError` | دالة |
| `فيرسيونينجيت_يرورس_نوت_سديست_خطأ` | `versioningit.errors.NotSdistError` | دالة |
| `فيرسيونينجيت_يرورس_نوت_فيرسيونينجيت_خطأ` | `versioningit.errors.NotVersioningitError` | دالة |
| `فيرسيونينجيت_يرورس_ينفاليد_تاج_خطأ` | `versioningit.errors.InvalidTagError` | دالة |
| `فيرسيونينجيت_يرورس_ينفاليد_فيرسيون_خطأ` | `versioningit.errors.InvalidVersionError` | دالة |
| `فيرسيونينجيت_كور_TYPE_تشيكينج` | `versioningit.core.TYPE_CHECKING` | ثابت |
| `فيرسيونينجيت_هاتش_فيرسيونينجيت_ساورك_بلوجين_NAME` | `versioningit.hatch.VersioningitSource.PLUGIN_NAME` | ثابت |
| `فيرسيونينجيت_هاتش_ونبويلد_هوك_بلوجين_NAME` | `versioningit.hatch.OnbuildHook.PLUGIN_NAME` | ثابت |
| `فيرسيونينجيت_هوك_TYPE_تشيكينج` | `versioningit.hook.TYPE_CHECKING` | ثابت |
| `فيرسيونينجيت_ونبويلد_TYPE_تشيكينج` | `versioningit.onbuild.TYPE_CHECKING` | ثابت |
