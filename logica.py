import random
import csv
import subprocess
import os
import shutil
from pathlib import Path
from datetime import datetime

BASE = Path(os.path.dirname(os.path.abspath(__file__)))
ARCHIVO = BASE / 'registros.csv'
MOTOR = BASE.parent / 'cpp_datos' / ('motor.exe' if os.name == 'nt' else 'motor')

def ejecutar_cpp(*args):
    fuente = MOTOR.with_name('main.cpp')
    if not MOTOR.is_file():
        compilador = shutil.which('g++') or shutil.which('clang++')
        if not compilador:
            raise OSError('Instala g++ o clang++ y agrégalo al PATH para activar Ranking.')
        proceso = subprocess.run([compilador, '-std=c++17', str(fuente), '-o', str(MOTOR)], capture_output=True, text=True, timeout=60)
        if proceso.returncode:
            raise OSError('Error al compilar C++: ' + proceso.stderr)
    subprocess.run([str(MOTOR), *map(str, args)], cwd=str(MOTOR.parent), check=True, capture_output=True, timeout=30)

def nombres_validos(a, b):
    return bool(a and b and a != b and all(n != 'Empate' and not any(c in n for c in ';"\r\n') for n in (a,b)))

class Juego:
    def __init__(self, a, b):
        if not nombres_validos(a,b):
            raise ValueError('Usa nombres diferentes y válidos, sin comillas ni punto y coma.')
        self.jugadores = [a,b]
        self.turno = 0
        self.resultados = [0,0]
        self.terminado = False
        self.reiniciar_turno()

    def reiniciar_turno(self):
        self.secreto = random.randint(1,20)
        self.vector = [0]*20
        self.intentos = []

    def jugar(self, entrada):
        if self.terminado or self.secreto in self.intentos:
            raise ValueError('El turno ya terminó.')
        try:
            if not isinstance(entrada, str) or not entrada.isascii() or not entrada.isdigit():
                raise ValueError()
            n = int(entrada)
        except ValueError:
            raise ValueError('Ingresa un número entero, no letras.')
        if not 1 <= n <= 20:
            raise ValueError('El número debe estar entre 1 y 20.')
        if self.vector[n-1] != 0:
            raise ValueError('Ese número ya fue seleccionado.')
        self.intentos.append(n)
        self.vector[n-1] = 2 if n == self.secreto else 1
        self.resultados[self.turno] = len(self.intentos)
        return '¡Correcto!' if n == self.secreto else ('El número secreto es MAYOR' if n < self.secreto else 'El número secreto es MENOR')

    def avanzar(self):
        if self.secreto not in self.intentos or self.terminado:
            raise ValueError('Primero acierta el número.')
        if self.turno == 0:
            self.turno = 1
            self.reiniciar_turno()
            return None
        a,b = self.resultados
        ganador = 'Empate' if a == b else self.jugadores[0 if a < b else 1]
        nuevo = not ARCHIVO.exists() or ARCHIVO.stat().st_size == 0
        with ARCHIVO.open('a', encoding='utf-8', newline='') as f:
            w = csv.writer(f, delimiter=';')
            if nuevo: w.writerow(['fecha','jugador1','intentos1','jugador2','intentos2','ganador'])
            w.writerow([datetime.now().strftime('%Y-%m-%d %H:%M:%S'), self.jugadores[0],a,self.jugadores[1],b,ganador])
        self.terminado = True
        self.error_ranking = None
        try:
            obtener_ranking()
        except (OSError, subprocess.SubprocessError) as e:
            self.error_ranking = str(e)
        return ganador


RANKING = BASE / 'ranking.csv'

def obtener_ranking(alias=None):
    if not ARCHIVO.exists():
        ARCHIVO.write_text('fecha;jugador1;intentos1;jugador2;intentos2;ganador\n', encoding='utf-8')
    RANKING.unlink(missing_ok=True)
    ejecutar_cpp(ARCHIVO, RANKING, *([alias] if alias else []))
    with RANKING.open(encoding='utf-8', newline='') as f:
        filas = list(csv.DictReader(f, delimiter=';'))
    return '\n'.join(f"{r['posicion']}. {r['jugador']}: {r['victorias']} victoria(s)" for r in filas) or ('Sin coincidencias' if alias else 'No hay partidas registradas')
