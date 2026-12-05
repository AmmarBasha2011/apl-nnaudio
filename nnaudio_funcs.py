"""مولّد تلقائياً — مكتبة nnaudio لـ APL.

مكتبة nnAudio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nnAudio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NNAUDIO_FUNCS = {
    "ن_اوديو_فيتوريس_جاماتون_جاماتونيجرام": "nnAudio.features.gammatone.Gammatonegram",
    "ن_اوديو_فيتوريس_جاماتون_جاماتونيجرام_فوروارد": "nnAudio.features.gammatone.Gammatonegram.forward",
    "ن_اوديو_فيتوريس_جاماتون_جاماتونيجرام_يكسترا_ريبر": "nnAudio.features.gammatone.Gammatonegram.extra_repr",
    "ن_اوديو_فيتوريس_جريفين_ليم_جريفين_ليم": "nnAudio.features.griffin_lim.Griffin_Lim",
    "ن_اوديو_فيتوريس_جريفين_ليم_جريفين_ليم_فوروارد": "nnAudio.features.griffin_lim.Griffin_Lim.forward",
    "ن_اوديو_فيتوريس_ستفت_STFT": "nnAudio.features.stft.STFT",
    "ن_اوديو_فيتوريس_ستفت_STFT_أساس": "nnAudio.features.stft.STFTBase",
    "ن_اوديو_فيتوريس_ستفت_STFT_أساس_ينفيرس_ستفت": "nnAudio.features.stft.STFTBase.inverse_stft",
    "ن_اوديو_فيتوريس_ستفت_STFT_فوروارد": "nnAudio.features.stft.STFT.forward",
    "ن_اوديو_فيتوريس_ستفت_STFT_يكسترا_ريبر": "nnAudio.features.stft.STFT.extra_repr",
    "ن_اوديو_فيتوريس_ستفت_STFT_ينفيرس": "nnAudio.features.stft.STFT.inverse",
    "ن_اوديو_فيتوريس_ستفت_ي_STFT": "nnAudio.features.stft.iSTFT",
    "ن_اوديو_فيتوريس_ستفت_ي_STFT_فوروارد": "nnAudio.features.stft.iSTFT.forward",
    "ن_اوديو_فيتوريس_فقت_VQT": "nnAudio.features.vqt.VQT",
    "ن_اوديو_فيتوريس_فقت_VQT_فوروارد": "nnAudio.features.vqt.VQT.forward",
    "ن_اوديو_فيتوريس_كفب_CFP": "nnAudio.features.cfp.CFP",
    "ن_اوديو_فيتوريس_كفب_CFP_إنشاء_لوجفريق_ماتريكس": "nnAudio.features.cfp.CFP.create_logfreq_matrix",
    "ن_اوديو_فيتوريس_كفب_CFP_فوروارد": "nnAudio.features.cfp.CFP.forward",
    "ن_اوديو_فيتوريس_كفب_CFP_نونلينير_فونك": "nnAudio.features.cfp.CFP.nonlinear_func",
    "ن_اوديو_فيتوريس_كفب_كومبينيد_فريكوينسي_بيريوديسيتي": "nnAudio.features.cfp.Combined_Frequency_Periodicity",
    "ن_اوديو_فيتوريس_كفب_كومبينيد_فريكوينسي_بيريوديسيتي_إنشاء_لوجفريق_ماتريكس": "nnAudio.features.cfp.Combined_Frequency_Periodicity.create_logfreq_matrix",
    "ن_اوديو_فيتوريس_كفب_كومبينيد_فريكوينسي_بيريوديسيتي_فوروارد": "nnAudio.features.cfp.Combined_Frequency_Periodicity.forward",
    "ن_اوديو_فيتوريس_كفب_كومبينيد_فريكوينسي_بيريوديسيتي_نونلينير_فونك": "nnAudio.features.cfp.Combined_Frequency_Periodicity.nonlinear_func",
    "ن_اوديو_فيتوريس_كقت_CQT": "nnAudio.features.cqt.CQT",
    "ن_اوديو_فيتوريس_كقت_CQT_1992_ف_2": "nnAudio.features.cqt.CQT1992v2",
    "ن_اوديو_فيتوريس_كقت_CQT_1992_ف_2_فوروارد": "nnAudio.features.cqt.CQT1992v2.forward",
    "ن_اوديو_فيتوريس_كقت_CQT_1992_ف_2_فوروارد_مانوال": "nnAudio.features.cqt.CQT1992v2.forward_manual",
    "ن_اوديو_فيتوريس_كقت_CQT_2010_ف_2": "nnAudio.features.cqt.CQT2010v2",
    "ن_اوديو_فيتوريس_كقت_CQT_2010_ف_2_فوروارد": "nnAudio.features.cqt.CQT2010v2.forward",
    "ن_اوديو_فيتوريس_كقت_كقت192": "nnAudio.features.cqt.CQT1992",
    "ن_اوديو_فيتوريس_كقت_كقت192_فوروارد": "nnAudio.features.cqt.CQT1992.forward",
    "ن_اوديو_فيتوريس_كقت_كقت192_يكسترا_ريبر": "nnAudio.features.cqt.CQT1992.extra_repr",
    "ن_اوديو_فيتوريس_كقت_كقت2010": "nnAudio.features.cqt.CQT2010",
    "ن_اوديو_فيتوريس_كقت_كقت2010_فوروارد": "nnAudio.features.cqt.CQT2010.forward",
    "ن_اوديو_فيتوريس_كقت_كقت2010_يكسترا_ريبر": "nnAudio.features.cqt.CQT2010.extra_repr",
    "ن_اوديو_فيتوريس_ميل_MFCC": "nnAudio.features.mel.MFCC",
    "ن_اوديو_فيتوريس_ميل_MFCC_فوروارد": "nnAudio.features.mel.MFCC.forward",
    "ن_اوديو_فيتوريس_ميل_MFCC_يكسترا_ريبر": "nnAudio.features.mel.MFCC.extra_repr",
    "ن_اوديو_فيتوريس_ميل_ميل_سبيكتروجرام": "nnAudio.features.mel.MelSpectrogram",
    "ن_اوديو_فيتوريس_ميل_ميل_سبيكتروجرام_فوروارد": "nnAudio.features.mel.MelSpectrogram.forward",
    "ن_اوديو_فيتوريس_ميل_ميل_سبيكتروجرام_يكسترا_ريبر": "nnAudio.features.mel.MelSpectrogram.extra_repr",
    "ن_اوديو_ليبروسا_فونكتيونس_تشروما": "nnAudio.librosa_functions.chroma",
    "ن_اوديو_ليبروسا_فونكتيونس_تيني": "nnAudio.librosa_functions.tiny",
    "ن_اوديو_ليبروسا_فونكتيونس_جلب_جاماتون": "nnAudio.librosa_functions.get_gammatone",
    "ن_اوديو_ليبروسا_فونكتيونس_جلب_ميل": "nnAudio.librosa_functions.get_mel",
    "ن_اوديو_ليبروسا_فونكتيونس_حشو_سينتير": "nnAudio.librosa_functions.pad_center",
    "ن_اوديو_ليبروسا_فونكتيونس_فت_2_جاماتونيمكس": "nnAudio.librosa_functions.fft2gammatonemx",
    "ن_اوديو_ليبروسا_فونكتيونس_فت_فريكوينسيس": "nnAudio.librosa_functions.fft_frequencies",
    "ن_اوديو_ليبروسا_فونكتيونس_ميل_إلى_هز": "nnAudio.librosa_functions.mel_to_hz",
    "ن_اوديو_ليبروسا_فونكتيونس_ميل_فريكوينسيس": "nnAudio.librosa_functions.mel_frequencies",
    "ن_اوديو_ليبروسا_فونكتيونس_نورماليز": "nnAudio.librosa_functions.normalize",
    "ن_اوديو_ليبروسا_فونكتيونس_هز_إلى_ميل": "nnAudio.librosa_functions.hz_to_mel",
    "ن_اوديو_ليبروسا_فونكتيونس_هز_إلى_وكتس": "nnAudio.librosa_functions.hz_to_octs",
    "ن_اوديو_وتيلس_إنشاء_فاورير_كيرنيلس": "nnAudio.utils.create_fourier_kernels",
    "ن_اوديو_وتيلس_إنشاء_كقت_كيرنيلس": "nnAudio.utils.create_cqt_kernels",
    "ن_اوديو_وتيلس_إنشاء_لوباس_صفّي": "nnAudio.utils.create_lowpass_filter",
    "ن_اوديو_وتيلس_برودكاست_ديم": "nnAudio.utils.broadcast_dim",
    "ن_اوديو_وتيلس_برودكاست_ديم_كونف_2_د": "nnAudio.utils.broadcast_dim_conv2d",
    "ن_اوديو_وتيلس_بريبو_2": "nnAudio.utils.prepow2",
    "ن_اوديو_وتيلس_تورتش_نافذة_سومسكوار": "nnAudio.utils.torch_window_sumsquare",
    "ن_اوديو_وتيلس_جلب_كقت_كومبليكس": "nnAudio.utils.get_cqt_complex",
    "ن_اوديو_وتيلس_جلب_كقت_كومبليكس_2": "nnAudio.utils.get_cqt_complex2",
    "ن_اوديو_وتيلس_جلب_نافذة_ديسباتش": "nnAudio.utils.get_window_dispatch",
    "ن_اوديو_وتيلس_جلب_يرلي_دونسامبل_بارامس": "nnAudio.utils.get_early_downsample_params",
    "ن_اوديو_وتيلس_دونسامبلينج_حسب_2": "nnAudio.utils.downsampling_by_2",
    "ن_اوديو_وتيلس_دونسامبلينج_حسب_ن": "nnAudio.utils.downsampling_by_n",
    "ن_اوديو_وتيلس_رفت_فن": "nnAudio.utils.rfft_fn",
    "ن_اوديو_وتيلس_كومبليكس_مول": "nnAudio.utils.complex_mul",
    "ن_اوديو_وتيلس_مدّد_فبينس": "nnAudio.utils.extend_fbins",
    "ن_اوديو_وتيلس_نيكستبو_2": "nnAudio.utils.nextpow2",
    "ن_اوديو_وتيلس_وفيرلاب_أضف": "nnAudio.utils.overlap_add",
    "ن_اوديو_وتيلس_ونيفورم_ديستريبوتيون": "nnAudio.utils.uniform_distribution",
    "ن_اوديو_وتيلس_يرلي_دونسامبل": "nnAudio.utils.early_downsample",
    "ن_اوديو_وتيلس_يرلي_دونسامبل_عدد": "nnAudio.utils.early_downsample_count",
}

NNAUDIO_CONSTS = {
}

IMPORT_MODULES = ['nnAudio', 'nnAudio.features.cfp', 'nnAudio.features.cqt', 'nnAudio.features.gammatone', 'nnAudio.features.griffin_lim', 'nnAudio.features.mel', 'nnAudio.features.stft', 'nnAudio.features.vqt', 'nnAudio.librosa_functions', 'nnAudio.utils']
IMPORT_CHECK = r"(?<![\w.])(?:nnAudio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NNAUDIO_HELP = [
    "# nnaudio - مكتبة nnAudio للغة APL",
]

_NNAUDIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nnaudio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NNAUDIO_CONSTS:
        return NNAUDIO_CONSTS[word]
    if word in NNAUDIO_FUNCS:
        return NNAUDIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NNAUDIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NNAUDIO_TOKEN.sub(_nnaudio_replace, text)
