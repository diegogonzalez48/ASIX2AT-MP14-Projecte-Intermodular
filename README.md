# 🚀 MP14 (0379) · Projecte Intermodular d'Administració de Sistemes Informàtics en Xarxa

**CFGS ASIX · Perfil Ciberseguretat** · Institut Nicolau Copèrnic (Terrassa) · Grup ASIX2AT · Curs 2026–2027
**198 hores** (6 h/setmana × 33 setmanes) · 5 crèdits ECTS

📖 **Web del mòdul:** https://diegogonzalez48.github.io/ASIX2AT-MP14-Projecte-Intermodular/

Guia metodològica, calendari de fites, plantilles, rúbriques i sistema de qualificació del Projecte Intermodular (RA1–RA4), integrat a l'ABP sincronitzat de 2n d'ASIX (0370, 0374, 0375, C037, C038).

## Estructura

| Carpeta | Contingut |
| :--- | :--- |
| `docs/05-TEORIA/` | Teoria general per RA i criteris d'avaluació oficials, amb glossari i autoavaluació |
| `docs/01-GUIA-METODOLOGICA/` | Fases, calendari i entregables; estil de redacció, APA 7, anglès i ús d'IA; guia de defensa oral; documentació per a premis |
| `docs/02-PLANTILLES-PROJECTE/` | Avantprojecte, memòria tècnica, pressupost i finançament, pla d'execució i PRL, pla de qualitat i SLA, manuals |
| `docs/03-AVALUACIO-I-RUBRIQUES/` | Qualificació, rúbriques de la memòria, de la defensa i del seguiment individual, checklist final |
| `docs/04-RECURSOS-I-EXEMPLES/` | Materials oficials, guies d'estil, ciberseguretat i normativa, repositoris de referència, premis i concursos |

## Construir el web en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes -r requirements.txt
zensical serve          # http://127.0.0.1:8000
```

El web es genera amb [Zensical](https://zensical.org/), que llegeix el `mkdocs.yml`. Cada *push* a `main` el construeix amb
`zensical build --strict` i el publica a GitHub Pages amb GitHub Actions
(*Settings → Pages → Build and deployment → Source: GitHub Actions*).

## Manteniment

Revisat el 7/12/2026. El web és estàtic: el risc és a la cadena de construcció (Python, Zensical i les actions), no al servidor.

| Component | Versió fixada | Fi de suport | Font |
| --- | --- | --- | --- |
| Zensical (generador del web) | 0.1.8 (beta, MIT) | Sense data; el suport de `mkdocs.yml` es mantindrà sempre (fora del nucli més endavant) | [Documentació de Zensical](https://zensical.org/docs/setup/basics/) |
| Python (CI) | 3.14 | 31/10/2030 | [endoflife.date/python](https://endoflife.date/python) |
| Runner de GitHub Actions | `ubuntu-26.04` | 29/05/2031 (Ubuntu); GitHub manté les dues últimes versions | [endoflife.date/ubuntu](https://endoflife.date/ubuntu) |
| `actions/checkout`, `setup-python`, `upload-pages-artifact`, `deploy-pages` | v7.0.1, v7.1.0, v5.0.1, v5.0.1 (per SHA) | Node 24: 30/04/2028 | [endoflife.date/nodejs](https://endoflife.date/nodejs) |
| `pip-audit` (només CI) | 2.10.1 | — | [PyPI](https://pypi.org/project/pip-audit/) |
| `lycheeverse/lychee-action` (només CI) | v2.9.0 (per SHA) | — | [GitHub](https://github.com/lycheeverse/lychee-action) |
| Material for MkDocs (substituït) | — | 05/05/2027 | [PyPI](https://pypi.org/project/mkdocs-material/) |

**Automàtic**

- Dependabot obre cada dilluns una PR agrupada si hi ha versions noves de Zensical, de l'eina d'auditoria o de les actions (amb 7 dies d'espera per evitar versions retirades).
- El workflow *Auditoria de seguretat* passa `pip-audit` (PyPI i OSV) a cada *push*, a cada PR i el dia 1 de cada mes, i revisa els enllaços externs.
- Les alertes de Dependabot i el *secret scanning* amb *push protection* han d'estar actius a *Settings → Advanced Security*.

**Revisions manuals**

- Cada setembre, a l'inici de curs: fusionar les PR pendents de Dependabot i revisar aquesta taula.
- Abans de l'abril de 2028: comprovar que les actions ja fan servir Node 26 o posterior.
- Quan Zensical arribi a la 1.0: llegir les notes de versió abans d'actualitzar.
- Abans de l'octubre de 2030: passar a Python 3.15 o posterior (al workflow i en regenerar `requirements.txt`).
- Abans del maig de 2031: canviar el runner a la següent LTS d'Ubuntu.

### Actualitzar les dependències a mà

```bash
pip install pip-tools
pip-compile --generate-hashes --strip-extras --allow-unsafe -o requirements.txt requirements.in
pip-compile --generate-hashes --strip-extras --allow-unsafe -o .github/audit/requirements.txt .github/audit/requirements.in
```

## Dibuixos

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard), amb el mateix estil que MP07 i MP08. No es retoquen a mà: si canvia una taula (pesos, fites, exemples), cal canviar també la funció corresponent i tornar-los a generar. El web no carrega cap script ni cap CDN.

## Llicència

[CC BY-SA 4.0](LICENSE) · Diego González
