# ✍️ Normes de Redacció Tècnica, Citació (APA 7) i Ús d'IA

Un projecte d'enginyeria de sistemes es jutja tant per la solidesa de la seva arquitectura com per la claredat i rigor de la seva documentació.

## 0. Format de la memòria
- **Arial 11, interlineat 1,5, marges de 2,5 cm**, pàgines numerades i justificació a l'esquerra o completa.
- Títols de capítol i d'apartat amb estils de títol (per generar l'índex automàtic).
- Lliurament en **PDF** amb les fonts incrustades.
- És el format que demanen els Premis Noves i Nous Professionals de Terrassa, i serveix també per als altres premis.

## 1. Estil de redacció tècnica
- **Registre formal i impersonal:** Utilitza formes impersonals o la tercera persona (*"S'ha desplegat..."*, *"Aquest disseny permet..."*). Evita expressions col·loquials.
- **Justificació basada en evidències:** No n'hi ha prou amb dir *"Instal·larem Zabbix"*. Cal presentar una taula comparativa breu amb alternatives (p. ex. Zabbix vs. Nagios vs. Prometheus) i justificar l'elecció per requisits tècnics, llicenciament i escalabilitat.
- **Claredat visual:**
  - Totes les figures, captures i diagrames han d'anar numerats (`Figura 1`, `Figura 2`...) amb un peu explicatiu i referenciats dins el text.
  - Totes les taules han d'anar numerades (`Taula 1`, `Taula 2`...) amb encapçalament superior.
  - Les captures de terminal o configuració han de ser llegibles (fons clar o alt contrast) i mostrar només les línies rellevants.

## 2. Citació bibliogràfica (Normativa APA 7a edició)
Qualsevol dada de mercat, normativa legal, estàndard tècnic (RFC, ISO) o guia de fabricant ha de citar-se al text i incloure's a l'apartat de **Referències bibliogràfiques**:
- **Cita dins del text:** `(Autor/Organisme, Any)` — Exemple: *(INCIBE, 2025)* o *(Cisco Systems, 2026)*.
- **Documentació tècnica o web institucional:**  
  `Institut Nacional de Ciberseguretat [INCIBE]. (2025). Guia de bastionat d'infraestructures empresarials. https://www.incibe.es/...`
- **Normativa legal:**  
  `Reglament (UE) 2016/679 del Parlament Europeu i del Consell, de 27 d'abril de 2016, relatiu a la protecció de les persones físiques pel que fa al tractament de dades personals (RGPD).`

## 3. Documentació en anglès (`CA 2.10 (*)`)
- La memòria inclou un ***abstract*** **en anglès** al costat del resum executiu.
- Les decisions tècniques s'han de basar en la **documentació original** del fabricant o de l'estàndard (p. ex. *Proxmox VE Administration Guide*, *Cisco Configuration Guides*, RFC de l'IETF, *CIS Benchmarks*). Cita-la en APA 7 amb el títol original, sense traduir.
- Mantén en anglès els termes tècnics sense equivalent català consolidat i posa'ls en cursiva la primera vegada.

## 4. Política d'ús responsable de la Intel·ligència Artificial
- **Permès:** Ús d'eines d'IA per revisar ortografia i estil, generar esquemes inicials, depurar scripts propis o contrastar alternatives tecnològiques.
- **Prohibit:** Lliurar text generat automàticament sense revisió tècnica, inventar pressupostos o dades de fabricants, o incloure configuracions que l'alumne no sàpiga explicar ni reproduir.
- **Transparència:** Si utilitzes eines d'IA com a suport puntual, indica-ho breument a l'apartat de metodologia explicant amb quin propòsit s'han emprat i com s'ha validat tècnicament el resultat.
