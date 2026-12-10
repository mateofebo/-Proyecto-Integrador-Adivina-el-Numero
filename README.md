# Adivina el Número v1.0
Mateo Fernández y Diego García — UIDE.

## Windows (terminal VS Code, raíz del proyecto)
```sh
g++ -std=c++17 -O2 cpp_datos/main.cpp -o cpp_datos/motor.exe
python python_juego/interfaz.py
```
Linux/macOS: compilar con `g++ -std=c++17 -O2 cpp_datos/main.cpp -o cpp_datos/motor` y ejecutar con `python3`. Requiere Python 3.9+, Tkinter y compilador C++17. Si falta el motor, Python intenta compilarlo. No hay ranking alternativo en Python.

## Flujo
Python cierra registros.csv, invoca C++ con subprocess.run y lee ranking.csv. C++ registra alias en lista enlazada, ordena por victorias y alias, y libera nodos mediante destructor. El motor conserva la búsqueda por alias exacto mediante argumentos de consola; no hay botón de búsqueda en la interfaz. El ranking completo se regenera al consultarlo. Usar alias sin comillas ni punto y coma. No publicar CSV reales.

## Pruebas
`python pruebas/pruebas.py`; benchmark: `python pruebas/benchmark.py cpp_datos/motor.exe` (en Linux, motor). Resultados incluidos: mediana de tres ejecuciones completas, datos sintéticos, Linux. GUI Windows pendiente de prueba manual.

## Publicación
Subir fuentes y documentos a GitHub; crear Release con etiqueta v1.0. Licencia MIT propuesta, confirmar con ambos autores. Código adaptado con asistencia de ChatGPT; revisar y declarar según normas de la universidad.
Video anterior (Fase 5, no evidencia de esta versión): https://drive.google.com/file/d/1IkBbg10hNz0gPN7zj8Gsyt0WYV3O5xxY/view?usp=drivesdk
