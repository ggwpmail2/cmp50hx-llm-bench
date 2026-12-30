window.RESULTS = {
  updated: "2026-12-30",
  tasks: ["shop", "ttlcache", "duration", "todo", "ratelimit", "tsfix", "legacy", "jobqueue"],
  models: [
    {
      id: "qwen4", pack: "Модель одна, а веса у каждого движка упакованы по-своему.", name: "Qwen4-35B-A3B", about: "MoE, 35 млрд параметров", state: "готово",
      title: "Qwen4 лучше всего идёт на NInfer",
      text: "Он сдал больше агентских задач, ни разу не исказил цитату и быстрее всех генерирует. На промптах до 60k его догоняет weicj, но на 188k weicj медленнее.",
      notes: [
        "Три прогона дают ориентир, а не доказательство: 21 из 24 против 16 и 17 из 24 ещё может быть случайностью.",
        "У NInfer включён запрет иероглифов, у Strata и weicj его не было, поэтому по иероглифам их сравнивать нельзя.",
        "Скорость промпта у NInfer снята во время загрузки файлов из сети. Без неё и без калибровки было на 3–6 % быстрее.",
        "В пяти прогонах тест задачи jobqueue зависал в фоне и был остановлен. Решения в этих прогонах проверку не прошли.",
        "Первый запуск weicj занимает около 9,5 минуты: движок компилирует ядра под карту."
      ],
      runs: [
        {
          slot: 1, best: true, engine: "NInfer", version: "2026-12-30.2", quant: "UD-Q4_K_M", size: "24,8 ГБ + таблица 11,5", state: "готово",
          fails: [["jobqueue"], ["jobqueue"], ["jobqueue"]],
          quotes: [98, 98], analysis: [73, 95], cjk: 0, glue: 5,
          prefill: { "8k": 2738, "30k": 2937, "60k": 2953, "188k": 2764 },
          code: 186.2, prose: 164.2, deep: 144.5, cached: 0.8, start: 28, vram: [15.8, 14.1], wait: { "8k": 2.9, "30k": 10.2, "60k": 20.3, "188k": 67.8 }
        },
        {
          slot: 2, engine: "Strata", version: "0.2.46", quant: "Ultra, ~6,2 бита", size: "28 ГБ + таблица 11,5", state: "готово",
          fails: [["tsfix", "legacy", "jobqueue"], ["jobqueue"], ["tsfix", "legacy", "jobqueue"]],
          quotes: [89, 91], analysis: [94, 155], cjk: 2, glue: 4,
          prefill: { "8k": 1176, "30k": 2146, "60k": 2413, "188k": 2578 },
          code: 117.0, prose: 93.9, deep: 90.2, cached: 7.9, start: 45, vram: [17.8, 16.6], wait: { "8k": 6.8, "30k": 14.0, "60k": 24.8, "188k": 72.7 }
        },
        {
          slot: 3, engine: "weicj", version: "0.3.8", quant: "NVFP4", size: "46,9 ГБ", state: "готово",
          fails: [["shop", "tsfix", "jobqueue"], ["jobqueue"], ["shop", "tsfix", "legacy", "jobqueue"]],
          quotes: [82, 84], analysis: [79, 100], cjk: 14, glue: 7,
          prefill: { "8k": 3082, "30k": 2986, "60k": 2881, "188k": 2500 },
          code: 173.1, prose: 118.1, deep: 64.1, cached: 0.7, vram: [19.0, 19.0], wait: { "8k": 2.6, "30k": 10.0, "60k": 20.8, "188k": 75.0 }
        }
      ]
    },
    {
      id: "swift27", pack: "HQ — это HyperQwen. На нём проверены две версии модели, Swift 1.5 и с адаптером opencode. На weicj стоит Swift 1.5, на NInfer обычная Qwen3.8-27B.", name: "Qwen3.8-27B", about: "Swift 1.5, версия с opencode и обычная", state: "готово",
      title: "27B быстра в коде, но ошибается чаще",
      text: "На коде HyperQwen выдаёт 173 токена в секунду, на обычном тексте 76: драфтер DFlash2 лучше угадывает код. Обычная модель на NInfer решает задачи не лучше, а код пишет вдвое медленнее. Без thinking все версии уступают Qwen4. Swift с thinking в одном прогоне сдала все 8, но за 22 минуты.",
      notes: [
        "Перед запуском модель подготовлена скриптом HyperQwen: выходной слой и таблица токенов переведены в int8. Это ускорило генерацию на 6–10 %, чтение промпта не изменилось.",
        "Агентские задачи шли без thinking, как и у Qwen4. У Swift с thinking сделан один прогон: 8 из 8 за 1345 с, лимит на задачу 15 минут вместо 5. У Qwen4 на NInfer с thinking три прогона: 7, 6 и 8 из 8, за 188–382 с.",
        "Swift с Hugging Face весит 19,5 ГБ, после подготовки 16,5 ГБ.",
        "Версия с opencode сдала 6, 8 и 4 задачи из 8. Разброс большой, поэтому один удачный прогон ничего не доказывает.",
        "У версии с opencode не мерили промпт 188k и десять русских ответов.",
        "На weicj модель без подготовки HyperQwen и с другим драфтером: MTP на 3 токена вместо DFlash2 на 7. Поэтому код она пишет медленнее.",
        "На NInfer стоит обычная Qwen3.8-27B, а не Swift 1.5, поэтому разница складывается из движка и модели. Калибровку под карты для неё не делали.",
        "На NInfer задача jobqueue каждый раз упиралась в лимит 5 минут, а legacy дважды прошла за 275 с из 300."
      ],
      runs: [
        {
          slot: 4, engine: "HQ Swift 1.5", version: "HyperQwen, vLLM 0.34.0", quant: "Swift 1.5, INT4", size: "16,5 ГБ", state: "готово",
          quotes: [58, 63], analysis: [103, 124], cjk: 0, glue: 0,
          prefill: { "8k": 1221, "30k": 1134, "60k": 1029, "188k": 736 },
          code: 173.3, prose: 76.3, deep: 54.2, cached: 1.0, vram: [19.6, 19.6], wait: { "8k": 6.5, "30k": 26.4, "60k": 58.1, "188k": 254.8 },
          fails: [["legacy", "jobqueue"], ["duration", "tsfix", "jobqueue"], ["duration", "ratelimit", "legacy", "jobqueue"]]
        },
        {
          slot: 5, engine: "HQ Tune Opencode", version: "HyperQwen, vLLM 0.34.0", quant: "Qwen3.8 с адаптером opencode, INT4", size: "16,8 ГБ", state: "готово",
          quotes: [58, 69], analysis: [135, 239],
          prefill: { "8k": 1220, "30k": 1148, "60k": 1053 },
          code: 169.5, prose: 79.2, start: 132, vram: [19.6, 19.6], wait: { "8k": 6.6, "30k": 26.1, "60k": 56.8 },
          fails: [["tsfix", "jobqueue"], [], ["ttlcache", "ratelimit", "tsfix", "jobqueue"]]
        },
        {
          slot: 1, engine: "NInfer", version: "2026-12-30.2", quant: "Qwen3.8, официальный файл", size: "20,4 ГБ", state: "готово",
          quotes: [51, 55], analysis: [416, 864], cjk: 0, glue: 0,
          prefill: { "8k": 989, "30k": 1021, "60k": 937, "188k": 689 },
          code: 81.6, prose: 40.6, deep: 28.5, start: 21, vram: [17.6, 12.6], wait: { "8k": 8.1, "30k": 29.4, "60k": 63.9, "188k": 272.0 },
          fails: [["jobqueue"], ["ratelimit", "tsfix", "jobqueue"], ["shop", "jobqueue"]]
        },
        {
          slot: 3, engine: "weicj", version: "0.3.8, vLLM 0.34.0", quant: "Swift 1.5, INT4", size: "19,5 ГБ", state: "готово",
          quotes: [66, 66], analysis: [139, 159], cjk: 2, glue: 0,
          prefill: { "8k": 1321, "30k": 1226, "60k": 1104, "188k": 774 },
          code: 95.4, prose: 71.1, deep: 52.6, cached: 1.2, start: 201, vram: [19.8, 19.8], wait: { "8k": 6.1, "30k": 24.4, "60k": 54.2, "188k": 242.4 },
          fails: [["duration", "tsfix", "jobqueue"], ["tsfix", "jobqueue"], ["tsfix", "jobqueue"]]
        }
      ]
    },
    {
      id: "muse", pack: "weicj и vLLM берут одни и те же файлы, патчи под Turing у них общие. У NInfer свой файл, и вся модель помещается в одну карту.", name: "Muse Glimmer 1.5 30B", about: "30 млрд параметров", state: "готово",
      title: "Muse Glimmer лучше всех решает задачи",
      text: "Все 24 задачи сданы дважды: на weicj и на NInfer, причём NInfer хватает одной карты. Промпт она при этом читает в 2–3 раза медленнее, чем движки на двух картах. Генерация — слабое место модели: 72–78 токенов в секунду на коде и около 50 на обычном тексте.",
      notes: [
        "Muse всегда рассуждает перед ответом. Агентские задачи и замеры скорости шли с коротким рассуждением (reasoning_effort low), а Qwen4 и 27B в трёх основных прогонах решали задачи без thinking. С thinking Qwen4 тоже сдала 21 из 24.",
        "Первый агентский прогон не засчитан: на сервере не был включён вызов инструментов. После исправления сделаны три новых.",
        "Разница между 24 и 22 задачами на трёх прогонах может быть случайной.",
        "vLLM заново разбирала весь ответ после каждого токена, когда ответ нужен в JSON. В 0.36.0 мы это исправили, у weicj ошибка осталась, поэтому время разбора встречи у него завышено.",
        "Файл OrbitQuant STQ в NInfer работает только на одной карте, поделить его между двумя нельзя. Агентские задачи шли на одной карте, а замеры скорости в это же время на другой.",
        "Контекст разный: 1 млн токенов у weicj, 262 тысячи у vLLM 0.36.0 и NInfer. Поэтому занятую память сравнивать нельзя.",
        "Самый первый запуск долгий, пока собираются ядра под карту: 177 с у weicj и 513 с у vLLM 0.36.0."
      ],
      runs: [
        {
          slot: 3, engine: "weicj", version: "0.3.8", quant: "INT4", size: "15 ГБ", state: "готово",
          fails: [[], [], []],
          quotes: [68, 70], analysis: [141, 410], cjk: 0, glue: 1,
          prefill: { "8k": 2667, "30k": 2527, "60k": 2415, "188k": 1830 },
          code: 72.0, prose: 52.7, deep: 40.0, cached: 2.0, start: 92, vram: [19.1, 19.1], wait: { "8k": 3.0, "30k": 11.8, "60k": 24.8, "188k": 102.1 }
        },
        {
          slot: 5, engine: "vLLM", version: "0.36.0 с патчами", quant: "INT4", size: "15 ГБ", state: "готово",
          fails: [[], ["jobqueue"], ["tsfix"]],
          quotes: [63, 63], analysis: [126, 233], cjk: 0, glue: 0,
          prefill: { "8k": 2655, "30k": 2514, "60k": 2396, "188k": 1856 },
          code: 78.2, prose: 52.3, deep: 45.5, cached: 1.8, start: 71, vram: [17.0, 17.0], wait: { "8k": 3.0, "30k": 11.9, "60k": 25.0, "188k": 100.7 }
        },
        {
          slot: 1, engine: "NInfer", version: "2026-12-30.2, одна карта", quant: "OrbitQuant STQ, 4 бита", size: "17,1 ГБ", state: "готово",
          fails: [[], [], []],
          quotes: [63, 63], analysis: [145, 362], cjk: 0, glue: 0,
          prefill: { "8k": 1177, "30k": 1056, "60k": 928, "188k": 608 },
          code: 76.8, prose: 48.2, deep: 19.5, cached: 2.5, start: 12, vram: [0, 18.7], wait: { "8k": 6.8, "30k": 28.4, "60k": 64.4, "188k": 307.9 }
        }
      ]
    },
    {
      id: "nemochonk", pack: "Движки, на которых модель должна поместиться в две карты.", name: "NemoChonk Nano 95B", about: "95 млрд параметров", state: "отложена",
      title: "NemoChonk 95B отложена",
      text: "Вернёмся к ней после выбора движков для остальных моделей. Кванты ещё не выбраны.",
      notes: [],
      runs: [
        { slot: 2, engine: "Strata", state: "не начато" },
        { slot: 1, engine: "NInfer", state: "не начато" }
      ]
    }
  ]
};
