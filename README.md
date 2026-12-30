# LLM на двух CMP 50HX: сравнение движков

Тесты локальных LLM на двух майнинговых картах CMP 50HX 20 ГБ (Turing, sm_75). Цель: выбрать движок для каждой модели. Порядок важности: качество ответов, скорость промпта, скорость генерации.

Результаты: https://ggwpmail2.github.io/cmp50hx-llm-bench/

## Состояние

| Модель | Движок | Тесты |
|---|---|---|
| Qwen4-35B-A3B | NInfer, UD-Q4_K_M | готово |
| Qwen4-35B-A3B | Strata, Ultra | готово |
| Qwen4-35B-A3B | weicj vLLM-2080Ti-Definitive, NVFP4 | готово |
| Swift 1.5 Qwen3.8-27B INT4 | HyperQwen | готово |
| Qwen3.8-27B с адаптером opencode, GPTQ INT4 | HyperQwen | готово |
| Qwen3.8-27B | NInfer 2026-12-30.2 | готово |
| Swift 1.5 Qwen3.8-27B INT4 | weicj vLLM-2080Ti-Definitive | готово |
| Muse Glimmer 1.5 30B INT4 | weicj vLLM-2080Ti-Definitive | готово |
| Muse Glimmer 1.5 30B INT4 | vLLM 0.36.0 с патчами | готово |
| Muse Glimmer 1.5 30B OrbitQuant 4 бита | NInfer 2026-12-30.2, одна карта | готово |

## Состав

- `bench/dec.py`: генерация, три промпта по 500 токенов.
- `bench/pf.py`: скорость промпта на 8k, 30k и 60k токенов свежего текста. Метки в выводе (`4k`, `15k`, `30k`) — число слов по старой разметке, верное число токенов стоит рядом.
- `bench/ctx.py`: 188k токенов, поиск факта в начале текста, затем генерация на этой глубине.
- `bench/russian.py`: десять русских ответов, подсчёт иероглифов и слов со смешанными алфавитами.
- `agent/`: восемь задач для opencode со скрытыми тестами.
- `patches/`: наши патчи vLLM под Turing.
- `launch/`: команды и конфиги запуска. Пути в них указаны для нашего сервера.
- `data/raw/`: сырой вывод. `data/results.js`: данные страницы: список моделей, у каждой свои движки, кванты и результаты.

## Запуск

```bash
export U=http://127.0.0.1:8090/v1/chat/completions M=qwen4-35b-a3b
python3 bench/dec.py
SEED=303 python3 bench/pf.py
SEED=12 python3 bench/ctx.py
BASE=http://127.0.0.1:8090 MODEL=$M python3 bench/russian.py
python3 agent/run.py my-run ninfer/nothink --timeout 300
```

`agent/run.py` запускает opencode с автоматическим подтверждением команд, поэтому лучше делать это в изолированной среде. Адреса серверов заданы в `agent/xdg/cfg/opencode/opencode.json`.

Разбор рабочей встречи (проверка дословности цитат) сделан на закрытом тексте, поэтому опубликованы только итоговые числа.
