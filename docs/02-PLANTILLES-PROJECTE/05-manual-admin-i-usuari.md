# 🛠️ Estructura dels Annexos Tècnics (Manual d'Administrador i Guia d'Usuari)

## Annex A · Manual d'Implantació i Administració del Sistema
1. **Inventari d'actius desplegats:** Taula amb noms de host (`hostname`), adreces IP, VLAN, sistema operatiu, rols instal·lats i recursos assignats (vCPU, RAM, disc).
2. **Esquema d'adreçament IP i VLANs:** Taula completa de subxarxes, màscares, passarel·les, servidors DNS i rangs DHCP.
3. **Polítiques de seguretat aplicades:** Resum de regles de tallafocs, polítiques de contrasenyes/GPO, control d'accés (SSH/VPN) i mecanismes de bastionat.
4. **Procediments de manteniment rutinari:**
   - Comprovació de l'estat dels serveis i panells de monitoratge (Zabbix/Grafana).
   - Verificació i prova de restauració de còpies de seguretat.
   - Política d'actualitzacions de seguretat.
5. **Procediments d'emergència (Disaster Recovery):** Passos ordenats per aixecar la infraestructura en cas de caiguda elèctrica o corrupció d'un node.

---

## Annex B · Guia Ràpida per a l'Usuari Final
1. **Accés als recursos corporatius:** Com iniciar sessió als equips del domini, connexió a la xarxa WiFi corporativa i accés remot segur mitjançant VPN (WireGuard).
2. **Ús dels serveis principals:** Accés a carpetes compartides, impressió en xarxa, intranet/web interna i gestor de correu.
3. **Bones pràctiques de ciberseguretat per a l'usuari:** Gestió segura de contrasenyes, identificació de *phishing*, bloqueig de sessió i notificació d'incidents al suport tècnic.
