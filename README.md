# Escanear-Puertos-TCP


Este proyecto permite realizar un escaneo básico de puertos TCP en una IP o dominio, identificando servicios expuestos y generando informes automáticos en `.txt` y `.md`. Ideal para tareas OSINT, auditorías internas o como base para herramientas más avanzadas.

## Características

- Escaneo de puertos del 20 al 1024
- Identificación de servicios asociados (FTP, SSH, HTTP, etc.)
- Generación automática de:
  - `puertos_abiertos.txt`
  - `Informe_reconocimiento_puertos.md`
- Documentación clara y adaptable
- Tiempo de espera configurable (default: 0.5s)

## Requisitos

- Python 3.x
- Sistema operativo con soporte de sockets (Windows, Linux, macOS)

## Ejecución

```bash
python escaner.py
