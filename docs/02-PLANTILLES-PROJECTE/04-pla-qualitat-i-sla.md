# 📊 Plantilla d'Indicadors de Qualitat (KPI / SLA) i Registre d'Incidències (`RA4`)

## 1. Quadre d'Indicadors de Qualitat i Acords de Nivell de Servei (`CA 4.1 – 4.2`)

| Codi | Indicador (KPI) | Objectiu / Llindar SLA | Instrument de mesura | Freqüència de revisió |
| :--- | :--- | :--- | :--- | :--- |
| **KPI-01** | Disponibilitat dels serveis crítics (AD, DNS, Xarxa Core, Tallafocs) | ≥ 99,5 % mensual | Zabbix, versió LTS del laboratori (checks ICMP/TCP/Agent) | Setmanal / Mensual |
| **KPI-02** | Temps màxim de recuperació davant fallada greu (RTO) | ≤ 2 hores | Proves de restauració Proxmox / Backup | Trimestral |
| **KPI-03** | Pèrdua màxima tolerable de dades (RPO) | ≤ 24 hores (còpia diària) | Logs de tasques de còpia de seguretat | Diària |
| **KPI-04** | Temps de primera resposta davant incidència Crítica (P1) | ≤ 30 minuts | Sistema de tiquets / Registre d'incidències | Per incident |
| **KPI-05** | Vulnerabilitats crítiques sense pegat (`CVSS ≥ 9.0`) | 0 vulnerabilitats > 48 h | Escaneig periòdic OpenVAS | Setmanal |
| **KPI-06** | Satisfacció global dels usuaris finals | ≥ 4,0 / 5,0 punts | Enquesta post-implantació (UAT) | Al tancament del projecte |

---

## 2. Fitxa Model de Registre i Resolució d'Incidències (`CA 4.3`)

| Camp | Descripció |
| :--- | :--- |
| **ID Incidència** | `INC-2026-001` |
| **Data i hora de detecció** | `DD/MM/AAAA HH:MM` |
| **Prioritat / Severitat** | `[ ] P1 Crítica  [ ] P2 Alta  [ ] P3 Mitjana  [ ] P4 Baixa` |
| **Sistema / Servei afectat** | *(Ex. Tallafocs perimetral / Servidor DNS intern)* |
| **Descripció del símptoma** | *(Què falla, a quins usuaris afecta i com s'ha detectat)* |
| **Causa arrel identificada** | *(Anàlisi tècnica del motiu real de la fallada)* |
| **Acció correctiva aplicada** | *(Comandes, canvis de configuració o pegats aplicats)* |
| **Acció preventiva futura** | *(Canvi en monitoratge o procediment per evitar que es repeteixi)* |
| **Data i hora de resolució** | `DD/MM/AAAA HH:MM` (Temps total de resolució: `___ min`) |

---

## 3. Fitxa Model de Sol·licitud i Registre de Canvis · RFC (`CA 4.4`)

| Camp | Descripció |
| :--- | :--- |
| **ID del canvi** | `RFC-2026-001` |
| **Sol·licitant i data** | *(Qui demana el canvi i quan)* |
| **Tipus de canvi** | `[ ] Estàndard (preaprovat)  [ ] Normal  [ ] Urgent` |
| **Element afectat** | *(Recurs material, humà o tasca del Gantt; servei o configuració)* |
| **Motiu i descripció** | *(Què es vol canviar i per què)* |
| **Anàlisi d'impacte** | *(Serveis i usuaris afectats, risc, cost i efecte sobre el calendari)* |
| **Pla d'implantació** | *(Passos, finestra de manteniment i responsable)* |
| **Pla de marxa enrere** | *(Com es torna a l'estat anterior si el canvi falla)* |
| **Aprovació** | *(Responsable que aprova, data i signatura)* |
| **Resultat i verificació** | `[ ] Èxit  [ ] Marxa enrere aplicada` · *(Proves fetes després del canvi)* |

---

## 4. Enquesta de Satisfacció i Acta de Lliurament (`CA 4.6`)

Escala: 1 (gens d'acord) – 5 (totalment d'acord).

| # | Afirmació | 1 | 2 | 3 | 4 | 5 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Els serveis lliurats funcionen segons el que es va acordar. | | | | | |
| 2 | L'accés als recursos (sessió, Wi-Fi, VPN, carpetes) és senzill. | | | | | |
| 3 | La guia d'usuari és clara i suficient. | | | | | |
| 4 | Les incidències s'han atès dins dels temps acordats. | | | | | |
| 5 | La intervenció ha interferit poc en la feina diària. | | | | | |
| 6 | Valoració global del projecte. | | | | | |

**Observacions i propostes de millora:** ______________________

**Acta de lliurament:** el client declara que ha rebut la infraestructura i la documentació descrites al plec de condicions, amb les reserves següents: ______________. Signatures (client i responsable del projecte) i data.

---

## 5. Matriu de Compliment del Plec de Condicions (`CA 4.7`)

| Codi | Requisit del plec | Evidència de compliment (prova, captura, informe) | Estat | Observacions |
| :--- | :--- | :--- | :---: | :--- |
| **REQ-01** | *(Ex. Segmentació en VLANs per departament)* | *(Ex. `show vlan brief` + prova de no connectivitat entre VLANs)* | ✅ / ⚠️ / ❌ | |
| **REQ-02** | *(Ex. Còpia de seguretat diària amb restauració verificada)* | *(Ex. Registre de la tasca + prova de restauració)* | ✅ / ⚠️ / ❌ | |
| **REQ-03** | | | | |
