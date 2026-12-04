cat << 'EOF' > configurar_mkdocs.sh
#!/usr/bin/env bash
set -euo pipefail

echo "⚙️ Configurant MkDocs Material + GitHub Actions..."

mkdir -p docs
mkdir -p .github/workflows

# 1. Movem les carpetes i el README dins de docs/ (que és l'arrel de MkDocs)
cp README.md docs/index.md
mv 01-GUIA-METODOLOGICA docs/
mv 02-PLANTILLES-PROJECTE docs/
mv 03-AVALUACIO-I-RUBRIQUES docs/
mv 04-RECURSOS-I-EXEMPLES docs/

# 2. Creem el fitxer de configuració mkdocs.yml
cat << 'YAML' > mkdocs.yml
site_name: MP14 (0379) · Projecte Intermodular ASIX
site_description: Guia metodològica, plantilles i rúbriques del Projecte Intermodular (0379) - ASIX2AT · Institut Nicolau Copèrnic
site_author: Diego González
site_url: https://diegogonzalez48.github.io/ASIX2AT-MP14-Projecte-Intermodular/

theme:
  name: material
  language: ca
  palette:
    - scheme: default
      primary: indigo
      accent: blue
      toggle:
        icon: material/brightness-7
        name: Canvia a mode fosc
    - scheme: slate
      primary: indigo
      accent: blue
      toggle:
        icon: material/brightness-4
        name: Canvia a mode clar
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.top
    - search.suggest
    - search.highlight
    - content.code.copy

markdown_extensions:
  - admonition
  - pymdownx.details
  - pymdownx.superfences
  - tables
  - attr_list

nav:
  - Inici: index.md
  - Guia Metodològica:
      - Fases i Entregables (198 h): 01-GUIA-METODOLOGICA/01-fases-i-entregables.md
      - Estil de Redacció i APA 7: 01-GUIA-METODOLOGICA/02-estil-redaccio-i-apa7.md
      - Guia de Defensa Oral: 01-GUIA-METODOLOGICA/03-guia-defensa-oral.md
  - Plantilles del Projecte:
      - 00 · Avantprojecte (RA1): 02-PLANTILLES-PROJECTE/00-avantprojecte-proposta.md
      - 01 · Memòria Tècnica (RA1–RA4): 02-PLANTILLES-PROJECTE/01-memoria-tecnica.md
      - 03 · Pla d'Execució i PRL (RA3): 02-PLANTILLES-PROJECTE/03-pla-execucio-i-prl.md
      - 04 · Pla de Qualitat i SLA (RA4): 02-PLANTILLES-PROJECTE/04-pla-qualitat-i-sla.md
      - 05 · Manuals Admin i Usuari: 02-PLANTILLES-PROJECTE/05-manual-admin-i-usuari.md
  - Avaluació i Rúbriques:
      - Rúbrica Memòria Tècnica: 03-AVALUACIO-I-RUBRIQUES/rubrica-memoria-tecnica.md
      - Rúbrica Defensa Oral: 03-AVALUACIO-I-RUBRIQUES/rubrica-defensa-oral.md
      - Checklist Final de Qualitat: 03-AVALUACIO-I-RUBRIQUES/checklist-qualitat.md
  - Recursos i Bibliografia:
      - Enllaços Oficials i Referències: 04-RECURSOS-I-EXEMPLES/enllacos-oficials.md
YAML

# 3. Creem el workflow de GitHub Actions per compilar i desplegar MkDocs automàticament
cat << 'YAML' > .github/workflows/ci.yml
name: ci
on:
  push:
    branches:
      - master
      - main
permissions:
  contents: write
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Configure Git Credentials
        run: |
          git config user.name github-actions[bot]
          git config user.email 41898282+github-actions[bot]@users.noreply.github.com
      - uses: actions/setup-python@v5
        with:
          python-version: 3.x
      - run: echo "cache_id=$(date --utc '+%V')" >> $GITHUB_ENV
      - uses: actions/cache@v4
        with:
          key: mkdocs-material-${{ env.cache_id }}
          path: .cache
          restore-keys: |
            mkdocs-material-
      - run: pip install mkdocs-material
      - run: mkdocs gh-deploy --force
YAML

echo "✅ Configuració de MkDocs Material creada!"
EOF
chmod +x configurar_mkdocs.sh
./configurar_mkdocs.sh
rm configurar_mkdocs.sh
