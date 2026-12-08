#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# Resumen:     resuelve el código de error de un job fallido y lo explica.
# Propósito:   traduce una falla técnica a un código del catálogo, con su título,
#              qué revisar primero y el enlace a la ficha, para quien revisa la
#              corrida sin conocer el pipeline.
# Cómo encaja: lo ejecuta action.yml. Lee errores.yml (copia mínima del
#              catálogo de platform-runbooks) y escribe una anotación, el
#              resumen del job y la salida code.
# Referencias: https://github.com/alftorr0/lab-cfgserver-workflows/pull/46; regla R19 de github-actions.
# -----------------------------------------------------------------------------
set -uo pipefail

# Escapa un texto para un comando de flujo de trabajo (::error). En el título
# también hay que escapar ":" y "," porque separan los parámetros.
escape_data() { local s="${1//%/%25}"; s="${s//$'\r'/%0D}"; printf '%s' "${s//$'\n'/%0A}"; }
escape_prop() { local s; s="$(escape_data "$1")"; s="${s//:/%3A}"; printf '%s' "${s//,/%2C}"; }

run_url="${GITHUB_SERVER_URL}/${GITHUB_REPOSITORY}/actions/runs/${GITHUB_RUN_ID}/attempts/${GITHUB_RUN_ATTEMPT}"

# 1. Código explícito: el paso que falló lo dejó en $GITHUB_ENV (D4, punto 1).
code="${ERR_CODE:-}"
source_desc="el paso que falló lo indicó"
failed_step=""

# 2. Mapa por paso: el primer paso con outcome failure (D4, punto 2).
#    Solo aparecen en steps los pasos que tienen id.
if [[ -z "$code" ]]; then
  failed_step="$(jq -r 'to_entries | map(select(.value.outcome == "failure")) | .[0].key // empty' <<<"$STEPS_JSON" 2>/dev/null || true)"
  if [[ -n "$failed_step" ]]; then
    code="$(awk -F= -v id="$failed_step" '{gsub(/[[:space:]]/, "")} $1 == id {print $2; exit}' <<<"$STEP_CODES")"
    source_desc="mapa del paso \`$failed_step\`"
  fi
fi

# 3. Sin coincidencia: falla no tipificada (D4, punto 3).
if [[ -z "$code" ]]; then
  code="ERR-GEN-000"
  source_desc="ningún paso con código"
fi

catalog_json="$(yq -o=json '.' "$ERRORES_FILE" 2>/dev/null || echo '[]')"
entry="$(jq -c --arg c "$code" '.[] | select(.codigo == $c)' <<<"$catalog_json" 2>/dev/null || true)"

# Un código que no está en la copia del catálogo no se inventa: se reporta
# como ERR-GEN-000 y se deja constancia del código recibido.
unknown=""
if [[ -z "$entry" ]]; then
  unknown="$code"
  code="ERR-GEN-000"
  entry="$(jq -c '.[] | select(.codigo == "ERR-GEN-000")' <<<"$catalog_json" 2>/dev/null || true)"
fi

[[ -n "$entry" ]] || entry='{}'

titulo="$(jq -r '.titulo // "Falla no tipificada"' <<<"$entry")"
resumen="$(jq -r '.resumen // "El detalle está en el log del paso que falló."' <<<"$entry")"
ficha="${RUNBOOKS_URL%/}/${code}.md"

# Una sola anotación por job.
echo "::error title=$(escape_prop "$code · $titulo")::$(escape_data "$resumen")"

{
  echo "## Qué falló: $code · $titulo"
  echo
  echo "$resumen"
  echo
  echo "**Qué revisar primero:**"
  echo
  jq -r '.revisar // [] | to_entries[] | "\(.key + 1). \(.value)"' <<<"$entry"
  echo
  echo "**Ficha completa:** [$code]($ficha)"
  echo
  echo "**Cómo se resolvió el código:** $source_desc."
  if [[ -n "$unknown" ]]; then
    echo
    echo "El código \`$unknown\` no está en la copia del catálogo de esta versión de los workflows. Se reporta como $code."
  fi
  echo
  echo "El log técnico sigue completo en el paso que falló: [abrir la corrida]($run_url)."
} >>"$GITHUB_STEP_SUMMARY"

echo "code=$code" >>"$GITHUB_OUTPUT"
# Nunca cambia el resultado del job: la falla original ya lo marcó en rojo.
exit 0
