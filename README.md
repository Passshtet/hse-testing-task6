# ДЗ 6. Статический анализ и CI

Python-клиент учебного сервера счетов. Исходные замечания и исправления описаны в [отчёте](Отчёт.md). Вывод последнего запуска находится в сводке GitHub Actions и в артефакте `static-analysis-report`. [История запусков](https://github.com/Passshtet/hse-testing-task6/actions/workflows/static-analysis.yml).

## Локальный запуск

Нужны Python 3.12 и Java 21. Команды для Linux и macOS из корня проекта:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
bash ci/check.sh
```

Скрипт сохранит консольный вывод в `reports/factual.md` и остановится на первой упавшей проверке. Только тесты можно запустить командой `pytest -q`. Для системных тестов фикстура сама запускает JAR из `server/` на свободном порту и создаёт временную базу. Для работы с уже запущенным учебным сервером можно задать `SERVER_URL`.
