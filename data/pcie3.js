window.PCIE3 = {
  "date": "2027-01-01",
  "runs": [
    {
      "id": "muse",
      "slot": 3,
      "name": "Muse Glimmer на двух картах",
      "engine": "weicj, INT4",
      "verdict": "Заметно быстрее",
      "was": {
        "prefill": {
          "8k": 2667,
          "30k": 2527,
          "60k": 2415,
          "188k": 1830
        },
        "code": 72.0,
        "prose": 52.7,
        "deep": 40.0
      },
      "now": {
        "prefill": {
          "8k": 3496,
          "30k": 3331,
          "60k": 3036,
          "188k": 2153
        },
        "code": 89.5,
        "prose": 56.5,
        "deep": 48.2
      }
    },
    {
      "id": "swift27",
      "slot": 5,
      "name": "Qwen3.8-27B на двух картах",
      "engine": "HyperQwen, INT4, версия для opencode",
      "verdict": "Заметно быстрее",
      "was": {
        "prefill": {
          "8k": 1220,
          "30k": 1148,
          "60k": 1053,
          "188k": 775
        },
        "code": 169.5,
        "prose": 79.2,
        "deep": 53.8
      },
      "now": {
        "prefill": {
          "8k": 1500,
          "30k": 1388,
          "60k": 1247,
          "188k": 875
        },
        "code": 177.2,
        "prose": 88.0,
        "deep": 55.3
      }
    },
    {
      "id": "qwen4",
      "slot": 1,
      "name": "Qwen4 на двух картах",
      "engine": "NInfer, Q4_K_M",
      "verdict": "Ответ чуть быстрее, чтение почти без изменений",
      "was": {
        "prefill": {
          "8k": 2907,
          "30k": 3049,
          "60k": 3057,
          "188k": 2764
        },
        "code": 186.2,
        "prose": 164.2,
        "deep": 144.5
      },
      "now": {
        "prefill": {
          "8k": 2998,
          "30k": 3079,
          "60k": 3058,
          "188k": 2860
        },
        "code": 196.1,
        "prose": 175.2,
        "deep": 155.5
      }
    },
    {
      "id": "muse-stq",
      "slot": 1,
      "name": "Muse Glimmer на одной карте",
      "engine": "NInfer, OrbitQuant STQ, 4 бита",
      "verdict": "Выигрыша нет: модель целиком на одной карте",
      "was": {
        "prefill": {
          "8k": 1177,
          "30k": 1056,
          "60k": 928,
          "188k": 608
        },
        "code": 76.8,
        "prose": 48.2,
        "deep": 19.5
      },
      "now": {
        "prefill": {
          "8k": 1186,
          "30k": 1063,
          "60k": 930,
          "188k": 607
        },
        "code": 74.8,
        "prose": 45.6,
        "deep": 19.8
      }
    },
    {
      "id": "muse-nvfp4",
      "slot": 2,
      "name": "Muse Glimmer NVFP4 на двух картах",
      "engine": "NInfer. На PCIe 2.0 не измеряли, сравнить не с чем",
      "now": {
        "prefill": {
          "8k": 1408,
          "30k": 1385,
          "60k": 1284,
          "188k": 946
        },
        "code": 53.8,
        "prose": 39.6,
        "deep": 22.8
      }
    }
  ]
};
