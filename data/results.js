window.RESULTS = {
  updated: "2026-12-30",
  tasks: ["shop", "ttlcache", "duration", "todo", "ratelimit", "tsfix", "legacy", "jobqueue"],
  models: [
    {
      id: "qwen4", name: "Qwen4-35B-A3B", about: "MoE, 35 млрд параметров", state: "готово",
      title: "Лучший вариант: NInfer с квантом UD-Q4_K_M",
      text: "Он сдал больше агентских задач, ни разу не исказил цитату и быстрее всех генерирует. На промптах до 60k его догоняет weicj, но на 188k weicj медленнее.",
      notes: [
        "Три прогона дают ориентир, а не доказательство: 21 из 24 против 16–17 из 24 ещё может быть случайностью.",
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
          code: 186.2, prose: 164.2, deep: 144.5, cached: 0.8, start: 28, vram: "15,8 + 14,1"
        },
        {
          slot: 2, engine: "Strata", version: "0.2.46", quant: "Ultra, ~6,2 бита", size: "28 ГБ + таблица 11,5", state: "готово",
          fails: [["tsfix", "legacy", "jobqueue"], ["jobqueue"], ["tsfix", "legacy", "jobqueue"]],
          quotes: [89, 91], analysis: [94, 155], cjk: 2, glue: 4,
          prefill: { "8k": 1176, "30k": 2146, "60k": 2413, "188k": 2578 },
          code: 117.0, prose: 93.9, deep: 90.2, cached: 7.9, start: 45, vram: "17,8 + 16,6"
        },
        {
          slot: 3, engine: "weicj vLLM", version: "0.3.8", quant: "NVFP4", size: "46,9 ГБ", state: "готово",
          fails: [["shop", "tsfix", "jobqueue"], ["jobqueue"], ["shop", "tsfix", "legacy", "jobqueue"]],
          quotes: [82, 84], analysis: [79, 100], cjk: 14, glue: 7,
          prefill: { "8k": 3082, "30k": 2986, "60k": 2881, "188k": 2500 },
          code: 173.1, prose: 118.1, deep: 64.1, cached: 0.7, vram: "19,0 + 19,0"
        }
      ]
    },
    {
      id: "swift27", name: "Swift 1.5 27B", about: "на базе Qwen3.8-27B", state: "тесты идут",
      title: "Проверен один движок, агентские задачи ещё идут",
      text: "На коде HyperQwen генерирует 173 токена в секунду, на обычном тексте 76: драфтер DFlash2 лучше угадывает код.",
      notes: [
        "Перед запуском модель подготовлена скриптом HyperQwen: выходной слой и таблица токенов переведены в int8. Это ускорило генерацию на 6–10 %, чтение промпта не изменилось.",
        "Исходная модель с Hugging Face весит 19,5 ГБ, после подготовки 16,5 ГБ."
      ],
      runs: [
        {
          slot: 4, engine: "HyperQwen", version: "vLLM 0.34.0", quant: "INT4 (W4A16)", size: "16,5 ГБ", state: "агентские задачи идут",
          quotes: [58, 63], analysis: [103, 124],
          prefill: { "8k": 1221, "30k": 1134, "60k": 1029 },
          code: 173.3, prose: 76.3, vram: "19,6 + 19,6"
        }
      ]
    },
    {
      id: "muse", name: "Muse Glimmer 1.5 30B", about: "30 млрд параметров", state: "в очереди",
      title: "Тесты ещё не начались",
      text: "Сравним два движка на одних и тех же файлах модели.",
      notes: [],
      runs: [
        { slot: 3, engine: "weicj vLLM", version: "0.3.8", quant: "INT4", size: "15 ГБ", state: "в очереди" },
        { slot: 5, engine: "vLLM", version: "0.32.0 с патчами", quant: "INT4", size: "15 ГБ", state: "в очереди" }
      ]
    },
    {
      id: "nemochonk", name: "NemoChonk Nano 95B", about: "95 млрд параметров", state: "в очереди",
      title: "Тесты ещё не начались",
      text: "Очередь дойдёт после Muse Glimmer. Кванты ещё не выбраны.",
      notes: [],
      runs: [
        { slot: 2, engine: "Strata", state: "в очереди" },
        { slot: 1, engine: "NInfer", state: "в очереди" }
      ]
    }
  ]
};
