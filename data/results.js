window.RESULTS = {
  updated: "2026-12-30",
  verdict: {
    title: "Для Qwen4-35B лучший вариант — NInfer",
    text: "Он сдал больше агентских задач, ни разу не исказил цитату и быстрее всех генерирует. На промптах до 60k его догоняет weicj, но на 188k weicj медленнее."
  },
  tasks: ["shop", "ttlcache", "duration", "todo", "ratelimit", "tsfix", "legacy", "jobqueue"],
  engines: [
    {
      id: "ninfer", slot: 1, name: "NInfer", quant: "UD-Q4_K_M", version: "2026-12-30.2",
      fails: [["jobqueue"], ["jobqueue"], ["jobqueue"]],
      quotes: [98, 98], analysis: [73, 95], cjk: 0, glue: 5,
      prefill: { "8k": 2738, "30k": 2937, "60k": 2953, "188k": 2764 },
      decode: 171.5, decodeDeep: 144.5, cached: 0.8, start: 28, vram: "15,8 + 14,1"
    },
    {
      id: "strata", slot: 2, name: "Strata", quant: "Ultra, ~6,2 бита", version: "0.2.46",
      fails: [["tsfix", "legacy", "jobqueue"], ["jobqueue"], ["tsfix", "legacy", "jobqueue"]],
      quotes: [89, 91], analysis: [94, 155], cjk: 2, glue: 4,
      prefill: { "8k": 1176, "30k": 2146, "60k": 2413, "188k": 2578 },
      decode: 101.6, decodeDeep: 90.2, cached: 7.9, start: 45, vram: "17,8 + 16,6"
    },
    {
      id: "weicj", slot: 3, name: "weicj vLLM", quant: "NVFP4", version: "0.3.8",
      fails: [["shop", "tsfix", "jobqueue"], ["jobqueue"], ["shop", "tsfix", "legacy", "jobqueue"]],
      quotes: [82, 84], analysis: [79, 100], cjk: 14, glue: 7,
      prefill: { "8k": 3082, "30k": 2986, "60k": 2881, "188k": 2500 },
      decode: 136.4, decodeDeep: 64.1, cached: 0.7, start: null, vram: "19,0 + 19,0"
    }
  ],
  others: [
    { model: "Swift 1.5 Qwen3.8-27B INT4", engine: "HyperQwen, vLLM 0.34.0", state: "перемеряется: модель была не подготовлена", prefill: "1217 / 1132", decode: "100,5" },
    { model: "Muse Glimmer 1.5 30B INT4", engine: "weicj, vLLM", state: "в очереди", prefill: "", decode: "" },
    { model: "NemoChonk Nano 95B", engine: "Strata, NInfer", state: "в очереди", prefill: "", decode: "" }
  ]
};
