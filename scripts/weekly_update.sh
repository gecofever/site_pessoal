#!/usr/bin/env bash
# Coleta semanal das Novidades e publicação no site.
# Silencioso quando dá certo (watchdog): só imprime em caso de falha, para o
# cron entregar a mensagem apenas quando algo quebra.
set -uo pipefail

cd "$(dirname "$0")/.." || { echo "FALHA novidades: repositório não encontrado"; exit 1; }
REPO="$PWD"
PY="${PY:-$HOME/.venvs/site/bin/python}"
ENV_FILE="${ENV_FILE:-$HOME/cora-deploy/.env}"
LOG_DIR="${LOG_DIR:-$HOME/.local/state/site-pessoal}"
mkdir -p "$LOG_DIR"
LOG="$LOG_DIR/novidades-$(date +%Y-%m-%d).log"

if [ -f "$ENV_FILE" ]; then
  set -a
  # shellcheck disable=SC1090
  . "$ENV_FILE"
  set +a
fi

if ! "$PY" scripts/update_news.py >"$LOG" 2>&1; then
  echo "FALHA na coleta de Novidades ($(date '+%d/%m %H:%M')):"
  tail -n 12 "$LOG"
  exit 1
fi

if git diff --quiet -- app/data/noticias.json; then
  exit 0  # nada novo: silêncio
fi

git add app/data/noticias.json
git commit -q -m "chore(novidades): coleta semanal $(date +%F)" || {
  echo "FALHA no commit das Novidades:"; tail -n 12 "$LOG"; exit 1;
}
if ! git push -q origin master >>"$LOG" 2>&1; then
  echo "FALHA no push das Novidades ($REPO):"
  tail -n 12 "$LOG"
  exit 1
fi
exit 0
