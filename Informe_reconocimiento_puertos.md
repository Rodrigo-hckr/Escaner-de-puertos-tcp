# Informe de  Reconocimientos de Puertos
**Fecha:** 2025-09-06 18:32:33
**Objetivo:** Identificar los servicios expuestos en 'kidneylife.com.mx' mediante escaneo de puertos TCP.

---

 Detalles del Escaneo:

- **Rango escaneado:** puertos del 20 al 1024
- **Método:** conexión TCP mediante socket con timeout de 0.5 segundos. 
- **Herramientta:** Script personalizado en Python. 

## Resultados:

---

 Puertos abiertos detectados:

| Puerto | Servicio  | 
|---|------------------|
| 21     | ftp          |
| 22     | ssh          |
| 26     | desconocido  |
| 53     | domain       |
| 80     | http         |
| 110    | pop3         |
| 143    | imap         |
| 443    | https        |
| 465    | desconocido  |
| 587    | desconocido  |
| 993    | imaps        |
| 995    | pop3s        |

-----

 Recomendaciones Técnicas

1. **Revisión de Servicios:** Verificar la necesidad de cada servicio expuesto y deshabilitar los innecesarios.
2. **Actualizaciones:** Mantener los servicios actualizados para mitigar vulnerabilidades conocidas.
3. **Firewall:** Implementar reglas de firewall para limitar el acceso a puertos críticos.
4. **Monitoreo:** Establecer monitoreo continuo para detectar actividades sospechosas en los puertos abiertos.
5. **Auditorías Regulares:** Realizar escaneos periódicos para identificar cambios en la superficie de ataque.

---

**Nota:** Este informe es para uso interno y debe manejarse con confidencialidad.

---

 Autor:

**Rodrigo Moguel Mendoza**
OSINT & CyberSecurity Analyst
Email:rodrigomoguelmendoza@gmail.com
