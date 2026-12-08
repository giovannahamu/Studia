#!/usr/bin/env bash
# Análise estática (SAST) do studia: Bandit (código) + pip-audit (dependências)
# + Semgrep (opcional, se estiver instalado).
# Uso (na raiz do repositório, com o ambiente virtual ativo):
#   bash scripts/sast.sh antes      # varredura inicial
#   bash scripts/sast.sh depois     # nova varredura, após as correções
# Os relatórios ficam em docs/seguranca/sast/<rótulo>/ (evidência para o professor).
set -u

ROTULO="${1:-execucao}"
SAIDA="docs/seguranca/sast/${ROTULO}"
mkdir -p "$SAIDA"

# 1) Registro do que foi analisado (o PDF pede commit/branch, data e versões)
{
  echo "data: $(date -Iseconds)"
  echo "commit: $(git rev-parse HEAD 2>/dev/null || echo 'sem git')"
  echo "branch: $(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo 'sem git')"
  echo "bandit: $(bandit --version 2>&1 | head -1)"
  echo "pip-audit: $(pip-audit --version 2>&1 | head -1)"
  command -v semgrep >/dev/null && echo "semgrep: $(semgrep --version)"
} > "${SAIDA}/metadados.txt"

# 2) Bandit: procura padrões inseguros no código Python
bandit -r src/backend -x src/backend/staticfiles,tests \
  -f json -o "${SAIDA}/bandit.json"
bandit -r src/backend -x src/backend/staticfiles,tests \
  -f txt -o "${SAIDA}/bandit.txt"

# 3) pip-audit: dependências com vulnerabilidades conhecidas
pip-audit -r requirements.txt -f json -o "${SAIDA}/pip-audit.json"
pip-audit -r requirements.txt > "${SAIDA}/pip-audit.txt" 2>&1

# 4) Semgrep (opcional): regras da comunidade para Python/Django
if command -v semgrep >/dev/null; then
  semgrep --config p/python --config p/django --json \
    -o "${SAIDA}/semgrep.json" src/backend
else
  echo "Semgrep não instalado: pulando (pip install semgrep)." | tee -a "${SAIDA}/metadados.txt"
fi

echo "Relatórios salvos em ${SAIDA}/"
