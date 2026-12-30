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
          slot: 3, engine: "weicj vLLM", version: "0.3.8", quant: "NVFP4", size: "46,9 ГБ", state: "готово",
          fails: [["shop", "tsfix", "jobqueue"], ["jobqueue"], ["shop", "tsfix", "legacy", "jobqueue"]],
          quotes: [82, 84], analysis: [79, 100], cjk: 14, glue: 7,
          prefill: { "8k": 3082, "30k": 2986, "60k": 2881, "188k": 2500 },
          code: 173.1, prose: 118.1, deep: 64.1, cached: 0.7, vram: [19.0, 19.0], wait: { "8k": 2.6, "30k": 10.0, "60k": 20.8, "188k": 75.0 }
        }
      ]
    },
    {
      id: "swift27", pack: "Один движок и две версии модели: Swift 1.5 и Qwen3.8-27B со вшитым адаптером opencode.", name: "Qwen3.8-27B", about: "Swift 1.5 и версия с opencode", state: "готово",
      title: "27B быстра в коде, но ошибается чаще",
      text: "На коде HyperQwen выдаёт 173 токена в секунду, на обычном тексте 76: драфтер DFlash2 лучше угадывает код. Без thinking обе версии решают задачи хуже Qwen4. Swift с thinking в одном прогоне сдала все 8, но за 22 минуты.",
      notes: [
        "Перед запуском модель подготовлена скриптом HyperQwen: выходной слой и таблица токенов переведены в int8. Это ускорило генерацию на 6–10 %, чтение промпта не изменилось.",
        "Агентские задачи шли без thinking, как и у Qwen4. У Swift с thinking сделан один прогон: 8 из 8 за 1345 с, лимит на задачу 15 минут вместо 5. У Qwen4 на NInfer с thinking в одном прогоне 7 из 8 за 188 с, не сдана jobqueue.",
        "Swift с Hugging Face весит 19,5 ГБ, после подготовки 16,5 ГБ.",
        "Версия с opencode сдала 6, 8 и 4 задачи из 8. Разброс большой, поэтому один удачный прогон ничего не доказывает.",
        "У версии с opencode не мерили промпт 188k и десять русских ответов."
      ],
      runs: [
        {
          slot: 4, engine: "Swift 1.5", version: "HyperQwen, vLLM 0.34.0", quant: "INT4 (W4A16)", size: "16,5 ГБ", state: "готово",
          quotes: [58, 63], analysis: [103, 124], cjk: 0, glue: 0,
          prefill: { "8k": 1221, "30k": 1134, "60k": 1029, "188k": 736 },
          code: 173.3, prose: 76.3, deep: 54.2, cached: 1.0, vram: [19.6, 19.6], wait: { "8k": 6.5, "30k": 26.4, "60k": 58.1, "188k": 254.8 },
          fails: [["legacy", "jobqueue"], ["duration", "tsfix", "jobqueue"], ["duration", "ratelimit", "legacy", "jobqueue"]]
        },
        {
          slot: 5, engine: "С opencode", version: "HyperQwen, vLLM 0.34.0", quant: "GPTQ INT4 (W4A16)", size: "16,8 ГБ", state: "готово",
          quotes: [58, 69], analysis: [135, 239],
          prefill: { "8k": 1220, "30k": 1148, "60k": 1053 },
          code: 169.5, prose: 79.2, start: 132, vram: [19.6, 19.6], wait: { "8k": 6.6, "30k": 26.1, "60k": 56.8 },
          fails: [["tsfix", "jobqueue"], [], ["ttlcache", "ratelimit", "tsfix", "jobqueue"]]
        }
      ]
    },
    {
      id: "muse", pack: "Оба движка берут одни и те же файлы.", name: "Muse Glimmer 1.5 30B", about: "30 млрд параметров", state: "готово",
      title: "Muse Glimmer на weicj сдала все 24 задачи",
      text: "Это лучший агентский результат на странице. Промпт weicj читает в 4,5–8,6 раза быстрее, чем vLLM 0.32.0. Слабое место модели — генерация: 72 токена в секунду на коде и 53 на обычном тексте.",
      notes: [
        "Muse всегда рассуждает перед ответом. Агентские задачи и замеры скорости шли с коротким рассуждением (reasoning_effort low), а Qwen4 и 27B в трёх основных прогонах решали задачи без thinking. Условия не равные.",
        "Первый агентский прогон не засчитан: на сервере не был включён вызов инструментов. После исправления сделаны три новых.",
        "vLLM 0.32.0 не уложился в 20 минут на промпте 188k. Встречу и агентские задачи на нём не гоняли: по скорости он уже проиграл.",
        "Старт weicj 92 с, самый первый запуск занял 177 с."
      ],
      runs: [
        {
          slot: 3, best: true, engine: "weicj vLLM", version: "0.3.8", quant: "INT4", size: "15 ГБ", state: "готово",
          fails: [[], [], []],
          quotes: [68, 70], analysis: [141, 410], cjk: 0, glue: 1,
          prefill: { "8k": 2667, "30k": 2527, "60k": 2415, "188k": 1830 },
          code: 72.0, prose: 52.7, deep: 40.0, cached: 2.0, start: 92, vram: [19.1, 19.1], wait: { "8k": 3.0, "30k": 11.8, "60k": 24.8, "188k": 102.1 }
        },
        {
          slot: 5, engine: "vLLM", version: "0.32.0 с патчами", quant: "INT4", size: "15 ГБ", state: "только скорость",
          prefill: { "8k": 586, "30k": 397, "60k": 280 },
          code: 46.3, prose: 46.3, start: 89, vram: [18.6, 18.6], wait: { "8k": 13.5, "30k": 75.4, "60k": 213.9 }
        }
      ]
    },
    {
      id: "nemochonk", pack: "Движки, на которых модель должна поместиться в две карты.", name: "NemoChonk Nano 95B", about: "95 млрд параметров", state: "в очереди",
      title: "NemoChonk 95B пойдёт последней",
      text: "Очередь дойдёт после Muse Glimmer. Кванты ещё не выбраны.",
      notes: [],
      runs: [
        { slot: 2, engine: "Strata", state: "в очереди" },
        { slot: 1, engine: "NInfer", state: "в очереди" }
      ]
    }
  ]
};
