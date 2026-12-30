# Патчи vLLM под Turing (sm_75)

## `vllm-0.36.0-muse-sm75/`

Перенос патчей weicj с vLLM 0.34 на 0.36.0 для Muse Glimmer INT4 на двух картах. Патч снят с работающей установки и чисто ложится на пакет vLLM 0.36.0:

```bash
cd <venv>/lib/python3.12/site-packages
patch -p1 < vllm-0.36.0-muse-sm75.patch
```

Патч содержит только файлы Python. Ядра (`vllm_sm75_muse`, `int4_g32*.so`) собираются скриптом `docker/sm75/runtime/muse/build.sh` из [weicj/vLLM-2080Ti-Definitive](https://github.com/weicj/vLLM-2080Ti-Definitive) v0.3.8, нужна CUDA 13. Запуск: `launch/vllm036-muse.sh`, переменные окружения: `env`.

В патч входит и наше исправление `vllm/reasoning/muse_reasoning_parser.py`: без него при ответе в JSON сервер после каждого токена заново разбирает весь ответ, и генерация падает с 43 до 12 токенов в секунду. В weicj v0.3.8 эта ошибка осталась. Отдельно правку делает `fix-json-reasoning-parser.py`, путь к файлу передаётся аргументом.

## `vllm-0.33-sm75/`

Файлы, которыми заменялись файлы пакета vLLM 0.33 для Qwen3.8-27B с драфтером DFlash2 на двух картах, ноябрь 2026. Включаются переменной `ASM_VLLM033_SM75=1`. На других версиях vLLM не проверялись.

## HyperQwen

Тесты шли на исходном [syv-ai/HyperQwen](https://github.com/syv-ai/HyperQwen), коммит `5db33c8`, без изменений кода. Команда запуска: `launch/hyperqwen-swift27b.sh`.

## Лицензия

vLLM и weicj распространяются по Apache 2.0, на патчи распространяется она же.
