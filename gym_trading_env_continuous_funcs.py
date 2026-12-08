"""مولّد تلقائياً — مكتبة gym_trading_env_continuous لـ APL.

مكتبة gym_trading_env للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gym_trading_env، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GYM_TRADING_ENV_CONTINUOUS_FUNCS = {
    "جيم_ترادينج_ينف_دونلودير_دونلود": "gym_trading_env.downloader.download",
    "جيم_ترادينج_ينف_دونلودير_مين": "gym_trading_env.downloader.main",
    "جيم_ترادينج_ينف_رينديرير_رينديرير": "gym_trading_env.renderer.Renderer",
    "جيم_ترادينج_ينف_رينديرير_رينديرير_أضف_سطر": "gym_trading_env.renderer.Renderer.add_line",
    "جيم_ترادينج_ينف_رينديرير_رينديرير_أضف_متري": "gym_trading_env.renderer.Renderer.add_metric",
    "جيم_ترادينج_ينف_رينديرير_رينديرير_شغّل": "gym_trading_env.renderer.Renderer.run",
    "جيم_ترادينج_ينف_رينديرير_رينديرير_كومبوت_ميتريكس": "gym_trading_env.renderer.Renderer.compute_metrics",
    "جيم_ترادينج_ينف_غلاف_ديسكريت_اكتيونس_غلاف": "gym_trading_env.wrapper.DiscreteActionsWrapper",
    "جيم_ترادينج_ينف_غلاف_ديسكريت_اكتيونس_غلاف_ستيب": "gym_trading_env.wrapper.DiscreteActionsWrapper.step",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو": "gym_trading_env.utils.portfolio.Portfolio",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_بوسيتيون": "gym_trading_env.utils.portfolio.Portfolio.position",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_تراد_إلى_بوسيتيون": "gym_trading_env.utils.portfolio.Portfolio.trade_to_position",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_جلب_بورتفوليو_ديستريبوتيون": "gym_trading_env.utils.portfolio.Portfolio.get_portfolio_distribution",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_حدّث_ينتيريست": "gym_trading_env.utils.portfolio.Portfolio.update_interest",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_ديسكريب": "gym_trading_env.utils.portfolio.Portfolio.describe",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_ريل_بوسيتيون": "gym_trading_env.utils.portfolio.Portfolio.real_position",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_فالوريساتيون": "gym_trading_env.utils.portfolio.Portfolio.valorisation",
    "جيم_ترادينج_ينف_وتيلس_بورتفوليو_تارجيت_بورتفوليو": "gym_trading_env.utils.portfolio.TargetPortfolio",
    "جيم_ترادينج_ينف_وتيلس_تشارتس_تشارتس": "gym_trading_env.utils.charts.charts",
    "جيم_ترادينج_ينف_وتيلس_هيستوري_هيستوري": "gym_trading_env.utils.history.History",
    "جيم_ترادينج_ينف_وتيلس_هيستوري_هيستوري_أضف": "gym_trading_env.utils.history.History.add",
    "جيم_ترادينج_ينف_وتيلس_هيستوري_هيستوري_ضبط": "gym_trading_env.utils.history.History.set",
    "جيم_ترادينج_ينف_ينفيرونمينتس_باسيك_ريوارد_فونكتيون": "gym_trading_env.environments.basic_reward_function",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف": "gym_trading_env.environments.TradingEnv",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_أضف_حد_وردير": "gym_trading_env.environments.TradingEnv.add_limit_order",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_أضف_متري": "gym_trading_env.environments.TradingEnv.add_metric",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_جلب_ميتريكس": "gym_trading_env.environments.TradingEnv.get_metrics",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_ريسيت": "gym_trading_env.environments.TradingEnv.reset",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_ريندير": "gym_trading_env.environments.TradingEnv.render",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_ساف_فور_ريندير": "gym_trading_env.environments.TradingEnv.save_for_render",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_ستيب": "gym_trading_env.environments.TradingEnv.step",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_سجل": "gym_trading_env.environments.TradingEnv.log",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_كالكولات_ميتريكس": "gym_trading_env.environments.TradingEnv.calculate_metrics",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ديناميك_فيتور_آخر_بوسيتيون_تاكين": "gym_trading_env.environments.dynamic_feature_last_position_taken",
    "جيم_ترادينج_ينف_ينفيرونمينتس_ديناميك_فيتور_ريل_بوسيتيون": "gym_trading_env.environments.dynamic_feature_real_position",
    "جيم_ترادينج_ينف_ينفيرونمينتس_مولتي_داتاسيت_ترادينج_ينف": "gym_trading_env.environments.MultiDatasetTradingEnv",
    "جيم_ترادينج_ينف_ينفيرونمينتس_مولتي_داتاسيت_ترادينج_ينف_التالي_داتاسيت": "gym_trading_env.environments.MultiDatasetTradingEnv.next_dataset",
    "جيم_ترادينج_ينف_ينفيرونمينتس_مولتي_داتاسيت_ترادينج_ينف_ريسيت": "gym_trading_env.environments.MultiDatasetTradingEnv.reset",
}

GYM_TRADING_ENV_CONTINUOUS_CONSTS = {
}

IMPORT_MODULES = ['gym_trading_env', 'gym_trading_env.downloader', 'gym_trading_env.environments', 'gym_trading_env.renderer', 'gym_trading_env.utils.charts', 'gym_trading_env.utils.history', 'gym_trading_env.utils.portfolio', 'gym_trading_env.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:gym_trading_env)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GYM_TRADING_ENV_CONTINUOUS_HELP = [
    "# gym_trading_env_continuous - مكتبة gym_trading_env للغة APL",
]

_GYM_TRADING_ENV_CONTINUOUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gym_trading_env_continuous_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GYM_TRADING_ENV_CONTINUOUS_CONSTS:
        return GYM_TRADING_ENV_CONTINUOUS_CONSTS[word]
    if word in GYM_TRADING_ENV_CONTINUOUS_FUNCS:
        return GYM_TRADING_ENV_CONTINUOUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GYM_TRADING_ENV_CONTINUOUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GYM_TRADING_ENV_CONTINUOUS_TOKEN.sub(_gym_trading_env_continuous_replace, text)
