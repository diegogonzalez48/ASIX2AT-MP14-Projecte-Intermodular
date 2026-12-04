# 📊 Plantilla d'Indicadors de Qualitat (KPI / SLA) i Registre d'Incidències (`RA4`)

## 1. Quadre d'Indicadors de Qualitat i Acords de Nivell de Servei (`CA 4.2`)

| Codi | Indicador (KPI) | Objectiu / Llindar SLA | Instrument de mesura | Freqüència de revisió |
| :--- | :--- | :--- | :--- | :--- |
| **KPI-01** | Disponibilitat dels serveis crítics (AD, DNS, Xarxa Core, Tallafocs) | ≥ 99,5 % mensual | Zabbix 8.0 LTS (checks ICMP/TCP/Agent) | Setmanal / Mensual |
| **KPI-02** | Temps màxim de recuperació davant fallada greu (RTO) | ≤ 2 hores | Proves de restauració Proxmox / Backup | Trimestral |
| **KPI-03** | Pèrdua màxima tolerable de dades (RPO) | ≤ 24 hores (còpia diària) | Logs de tasques de còpia de seguretat | Diària |
| **KPI-04** | Temps de primera resposta davant incidència Crítica (P1) | ≤ 30 minuts | Sistema de tiquets / Registre d'incidències | Per incident |
| **KPI-05** | Vulnerabilitats crítiques sense pegat (`CVSS ≥ 9.0`) | 0 vulnerabilitats > 48 h | Escaneig periòdic OpenVAS | Setmanal |
| **KPI-06** | Satisfacció global dels usuaris finals | ≥ 4,0 / 5,0 punts | Enquesta post-implantació (UAT) | Al tancament del projecte |

---

## 2. Fitxa Model de Registre i Resolució d'Incidències (`CA 4.3 – 4.4`)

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
