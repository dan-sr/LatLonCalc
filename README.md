# Calculadora Lat/Lon

Plugin para QGIS que convierte coordenadas de **grados, minutos y segundos** a **grados decimales** y viceversa, para latitud y longitud.

- Latitud: 0° a 90°, hemisferio N / S (S es negativo).
- Longitud: 0° a 180°, hemisferio E / W (W es negativo).
- Al cambiar grados, minutos, segundos o hemisferio se actualizan los grados decimales.
- Al escribir los grados decimales y presionar Enter se actualizan los grados, minutos, segundos y el hemisferio.

## Instalación

1. Descargar el repositorio (**Code > Download ZIP**) y descomprimirlo.
2. Cambiar el nombre de la carpeta a `latloncalc`.
3. Copiarla en la carpeta de plugins de QGIS:
   `%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\`
4. Abrir QGIS, ir a **Complementos > Administrar e instalar complementos** y activar **Calculadora Lat/Lon**.

## Autor

Daniel Sierra — desierrar@unah.hn
