"""Objetivo: Crear un script que recorra un rango de puertos en una IP y verifique cuáles están abiertos.

Instrucciones:

Solicita al usuario una IP o dominio.

Define un rango de puertos (por ejemplo, del 20 al 1024).

Usa el módulo socket para intentar conectarte a cada puerto.

Imprime los puertos que respondan como “abiertos”.

Guarda los resultados en un archivo .txt.

🧪 Ejercicio 2: Analizador de encabezados HTTP
Objetivo: Realizar una petición HTTP a un sitio web y mostrar los encabezados de respuesta.

Instrucciones:

Solicita al usuario una URL.

Usa el módulo requests para hacer una petición GET.

Extrae los encabezados de la respuesta.

Muestra los encabezados en consola de forma ordenada.

Opcional: guarda los encabezados en un archivo .json o .txt."""
from datetime import datetime
import socket
import sys

usuario_ip = input("ingrese una dirección IP o un Dominio:  ")# solicitamos al usuraio la ip o el dominio a escannear
fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S") # obtenemos la fecha y hora actual

puerto_inicio = 20 #definimos el puerto inicial
puerto_final = 1024 #definimos el ultimo puerto

puertos_abiertos = []# creamos la lista donde guardaremos los puertos abiertos.

print(f"\n Escaneando puertos comenzando en el puerto {puerto_inicio} hasta el puerto {puerto_final} en la IP o Dominio: {usuario_ip}\n")

for port in range(puerto_inicio, puerto_final +1): #Recorremos el rango de puertos solicitados
    try:
        #creamos el socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5) # le damos un tiempo de espera breve
        result = sock.connect_ex((usuario_ip, port)) 
        
        if result == 0: # si el puerto esta abierto
            try:
                servicio = socket.getservbyport(port) # intentamos obtener el servicio asociado al puerto
            except:
                servicio = "desconocido"
                
            print(f"puerto {port} está abierto (servicio: {servicio})")
            puertos_abiertos.append((port, servicio))
            
            
        sock.close()# cerramos el socket
        
    except KeyboardInterrupt:
        print(f"\n Escaneo interrumpido por el usuario.")
        sys.exit()
    except socket.gaierror:
        print(f"\n Error de resolución de dominio.")
        sys.exit()
    except socket.error:
        print(f"\n no se puede conectar con el servidor")
        sys.exit()
        
# guardamos los resultados en un archivo .txt
with open("puertos_abiertos.txt", "w") as file:
    file.write(f"Puertos abiertos en {usuario_ip}:\n")
    for port, servicio in puertos_abiertos:
            file.write(f"puerto {port} esta abierto (servicio: {servicio})\n")
            
# Generamos el informe en formato Markdown

with open("Informe_reconocimiento_puertos.md", "w", encoding="utf-8") as md:
    md.write(f"# Informe de  Reconocimientos de Puertos\n")
    md.write(f"**Fecha:** {fecha_actual}\n")
    md.write(f"**Objetivo:** Identificar los servicios expuestos en '{usuario_ip}' mediante escaneo de puertos TCP.\n\n")
    
    md.write("---\n\n Detalles del Escaneo:\n\n")
    md.write(f"- **Rango escaneado:** puertos del {puerto_inicio} al {puerto_final}\n")
    md.write("- **Método:** conexión TCP mediante socket con timeout de 0.5 segundos. \n")
    md.write("- **Herramientta:** Script personalizado en Python. \n\n")
    md.write("## Resultados:\n\n")
    
    md.write("---\n\n# Puertos abiertos detectados:\n\n")
    md.write("| Puerto | Servicio    | \n|-------|-------------------|\n")
    for port, servicio in puertos_abiertos:
        md.write(f"| {port:<6} | {servicio:<12} |\n")
        
    md.write("\n-----\n\n# Recomendaciones Técnicas\n\n")
    md.write("1. **Revisión de Servicios:** Verificar la necesidad de cada servicio expuesto y deshabilitar los innecesarios.\n")
    md.write("2. **Actualizaciones:** Mantener los servicios actualizados para mitigar vulnerabilidades conocidas.\n")
    md.write("3. **Firewall:** Implementar reglas de firewall para limitar el acceso a puertos críticos.\n")
    md.write("4. **Monitoreo:** Establecer monitoreo continuo para detectar actividades sospechosas en los puertos abiertos.\n")
    md.write("5. **Auditorías Regulares:** Realizar escaneos periódicos para identificar cambios en la superficie de ataque.\n")
    md.write("\n---\n\n")
    md.write("**Nota:** Este informe es para uso interno y debe manejarse con confidencialidad.\n")
    
    md.write("\n---\n\n Autor:\n\n")
    md.write("**Rodrigo Moguel Mendoza**\n")
    md.write("OSINT & CyberSecurity Analyst\n")
    md.write("Email:rodrigomoguelmendoza@gmail.com\n")
        
            
print(f"\n Resultados guardados en 'Puertos abiertos.txt")