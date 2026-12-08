# مكتبة gym_trading_env_continuous للغة APL

مكتبة gym_trading_env للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gym_trading_env`.

## التثبيت

```
عمار مكتبة تحميل gym_trading_env_continuous
```

أو من داخل مشروعك:

```apl
استورد gym_trading_env
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gym_trading_env`، فلازم تكون متسطبة:

```
pip install gym-trading-env-continuous
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 38، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيم_ترادينج_ينف_دونلودير_دونلود` | `gym_trading_env.downloader.download` | دالة |
| `جيم_ترادينج_ينف_دونلودير_مين` | `gym_trading_env.downloader.main` | دالة |
| `جيم_ترادينج_ينف_رينديرير_رينديرير` | `gym_trading_env.renderer.Renderer` | دالة |
| `جيم_ترادينج_ينف_رينديرير_رينديرير_أضف_سطر` | `gym_trading_env.renderer.Renderer.add_line` | دالة |
| `جيم_ترادينج_ينف_رينديرير_رينديرير_أضف_متري` | `gym_trading_env.renderer.Renderer.add_metric` | دالة |
| `جيم_ترادينج_ينف_رينديرير_رينديرير_شغّل` | `gym_trading_env.renderer.Renderer.run` | دالة |
| `جيم_ترادينج_ينف_رينديرير_رينديرير_كومبوت_ميتريكس` | `gym_trading_env.renderer.Renderer.compute_metrics` | دالة |
| `جيم_ترادينج_ينف_غلاف_ديسكريت_اكتيونس_غلاف` | `gym_trading_env.wrapper.DiscreteActionsWrapper` | دالة |
| `جيم_ترادينج_ينف_غلاف_ديسكريت_اكتيونس_غلاف_ستيب` | `gym_trading_env.wrapper.DiscreteActionsWrapper.step` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو` | `gym_trading_env.utils.portfolio.Portfolio` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_بوسيتيون` | `gym_trading_env.utils.portfolio.Portfolio.position` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_تراد_إلى_بوسيتيون` | `gym_trading_env.utils.portfolio.Portfolio.trade_to_position` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_جلب_بورتفوليو_ديستريبوتيون` | `gym_trading_env.utils.portfolio.Portfolio.get_portfolio_distribution` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_حدّث_ينتيريست` | `gym_trading_env.utils.portfolio.Portfolio.update_interest` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_ديسكريب` | `gym_trading_env.utils.portfolio.Portfolio.describe` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_ريل_بوسيتيون` | `gym_trading_env.utils.portfolio.Portfolio.real_position` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_بورتفوليو_فالوريساتيون` | `gym_trading_env.utils.portfolio.Portfolio.valorisation` | دالة |
| `جيم_ترادينج_ينف_وتيلس_بورتفوليو_تارجيت_بورتفوليو` | `gym_trading_env.utils.portfolio.TargetPortfolio` | دالة |
| `جيم_ترادينج_ينف_وتيلس_تشارتس_تشارتس` | `gym_trading_env.utils.charts.charts` | دالة |
| `جيم_ترادينج_ينف_وتيلس_هيستوري_هيستوري` | `gym_trading_env.utils.history.History` | دالة |
| `جيم_ترادينج_ينف_وتيلس_هيستوري_هيستوري_أضف` | `gym_trading_env.utils.history.History.add` | دالة |
| `جيم_ترادينج_ينف_وتيلس_هيستوري_هيستوري_ضبط` | `gym_trading_env.utils.history.History.set` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_باسيك_ريوارد_فونكتيون` | `gym_trading_env.environments.basic_reward_function` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف` | `gym_trading_env.environments.TradingEnv` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_أضف_حد_وردير` | `gym_trading_env.environments.TradingEnv.add_limit_order` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_أضف_متري` | `gym_trading_env.environments.TradingEnv.add_metric` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_جلب_ميتريكس` | `gym_trading_env.environments.TradingEnv.get_metrics` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_ريسيت` | `gym_trading_env.environments.TradingEnv.reset` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_ريندير` | `gym_trading_env.environments.TradingEnv.render` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_ساف_فور_ريندير` | `gym_trading_env.environments.TradingEnv.save_for_render` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_ستيب` | `gym_trading_env.environments.TradingEnv.step` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_سجل` | `gym_trading_env.environments.TradingEnv.log` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ترادينج_ينف_كالكولات_ميتريكس` | `gym_trading_env.environments.TradingEnv.calculate_metrics` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ديناميك_فيتور_آخر_بوسيتيون_تاكين` | `gym_trading_env.environments.dynamic_feature_last_position_taken` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_ديناميك_فيتور_ريل_بوسيتيون` | `gym_trading_env.environments.dynamic_feature_real_position` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_مولتي_داتاسيت_ترادينج_ينف` | `gym_trading_env.environments.MultiDatasetTradingEnv` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_مولتي_داتاسيت_ترادينج_ينف_التالي_داتاسيت` | `gym_trading_env.environments.MultiDatasetTradingEnv.next_dataset` | دالة |
| `جيم_ترادينج_ينف_ينفيرونمينتس_مولتي_داتاسيت_ترادينج_ينف_ريسيت` | `gym_trading_env.environments.MultiDatasetTradingEnv.reset` | دالة |
