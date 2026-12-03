#!/usr/bin/env bash
set -euo pipefail

report=${1:-reports/factual.md}
mkdir -p "$(dirname "$report")"
log=$(mktemp)
trap 'rm -f "$log"' EXIT

{
    echo '# Результаты проверок'
    echo
    printf 'Python %s\n' "$(python -c 'import platform; print(platform.python_version())')"
    if [[ -n ${GITHUB_RUN_ID:-} ]]; then
        printf '\n[Запуск GitHub Actions](%s/%s/actions/runs/%s) · коммит `%s`\n' \
            "$GITHUB_SERVER_URL" "$GITHUB_REPOSITORY" "$GITHUB_RUN_ID" "$GITHUB_SHA"
    fi
} > "$report"

check() {
    local title=$1 status=0
    shift
    printf '\n%s\n' "$title"
    "$@" > "$log" 2>&1 || status=$?
    cat "$log"
    {
        printf '\n## %s\n\n' "$title"
        printf '`%s`\n\n' "$*"
        printf 'Код выхода: %d\n\n' "$status"
        echo '```text'
        if [[ -s $log ]]; then
            cat "$log"
        else
            echo '(пустой вывод)'
        fi
        echo '```'
    } >> "$report"
    return "$status"
}

check '1. Black' black --check --diff src tests vulture_whitelist.py ci/vulture_test_whitelist.py
check '2. Flake8' flake8 src --extend-ignore=CCR001
check '3. Когнитивная сложность' flake8 src --max-cognitive-complexity=7 --select=CCR001
check '4. Pyrefly' pyrefly check --config pyrefly.toml
check '5. Vulture · src' vulture src vulture_whitelist.py
check '5. Vulture · src и tests' vulture src tests vulture_whitelist.py ci/vulture_test_whitelist.py
check '6. Bandit · src' bandit -r src
check '6. Bandit · tests' bandit -c bandit-tests.yaml -r tests
check '7. Pytest' pytest -q
