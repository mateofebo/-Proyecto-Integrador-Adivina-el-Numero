import tkinter as tk
from tkinter import messagebox
import subprocess
from logica import Juego, obtener_ranking

BG='#0b1120'; PANEL='#1e293b'; CYAN='#38bdf8'; GREEN='#86efac'; RED='#fca5a5'
j=None

def aviso(texto,color=CYAN):
    mensaje.config(text=texto,fg=color)

def actualizar():
    activo=j is not None and not j.terminado
    for i,b in enumerate(botones):
        estado=j.vector[i] if j else 0
        b.config(text=str(i+1)+(' ×' if estado==1 else ' ✓' if estado==2 else ''),bg=['#0891b2',RED,GREEN][estado],disabledforeground=['#94a3b8','#450a0a','#14532d'][estado],state='normal' if activo and estado==0 and 2 not in j.vector else 'disabled')
    for campo in (n1,n2,inicio): campo.config(state='disabled' if activo else 'normal')
    if j:
        contador.config(text=f'{j.jugadores[0]}: {j.resultados[0]}  |  {j.jugadores[1]}: {j.resultados[1]} intentos')
        turno.config(text='Turno: '+j.jugadores[j.turno] if activo else 'Partida finalizada')

def iniciar():
    global j
    try:
        j=Juego(n1.get().strip(),n2.get().strip()); actualizar()
        aviso('Elige un número del 1 al 20')
    except ValueError as e: aviso(str(e),RED)

def jugar(dato):
    if j is None or j.terminado: return
    try:
        pista=j.jugar(dato); actualizar()
        aviso(pista,GREEN if 2 in j.vector else '#fbbf24')
        if 2 in j.vector:
            messagebox.showinfo('Correcto',f'{j.jugadores[j.turno]} acertó en {len(j.intentos)} intentos')
            terminar_turno()
    except (ValueError,OSError) as e: aviso(str(e),RED)

def terminar_turno():
    try:
        ganador=j.avanzar(); actualizar()
        aviso('Elige un número del 1 al 20' if ganador is None else 'Resultado: '+ganador,GREEN if ganador is not None else CYAN)
        if ganador is not None and j.error_ranking: messagebox.showwarning('Ranking', 'Partida guardada. Motor pendiente: '+j.error_ranking)
    except OSError as e:
        aviso('No se pudo guardar el historial.',RED)
        messagebox.showerror('Historial', str(e))
        j.terminado = True
        actualizar()

def ranking():
    try: messagebox.showinfo('Ranking de victorias',obtener_ranking())
    except (OSError,ValueError,subprocess.SubprocessError) as e: messagebox.showerror('Ranking',str(e))

def boton(texto,accion,color='#7c3aed'):
    b=tk.Button(v,text=texto,command=accion,bg=color,fg='white',font=('Arial',11,'bold'),relief='flat',width=28); b.pack(pady=3); return b

def etiqueta(texto,color='white',tam=12):
    l=tk.Label(v,text=texto,bg=BG,fg=color,font=('Arial',tam,'bold'),wraplength=580); l.pack(pady=3); return l

v=tk.Tk(); v.title('Adivina el Número - v1.0'); v.geometry('640x750'); v.configure(bg=BG)
etiqueta('ADIVINA EL NÚMERO',CYAN,24); etiqueta('Piensa · Adivina · Gana','#94a3b8')
etiqueta('Jugador 1 (alias)'); n1=tk.Entry(v,font=('Arial',13)); n1.pack()
etiqueta('Jugador 2 (alias)'); n2=tk.Entry(v,font=('Arial',13)); n2.pack()
inicio=boton('INICIAR PARTIDA',iniciar)
turno=etiqueta('Esperando jugadores',CYAN,16); mensaje=etiqueta('Usa alias y comienza la partida')
cuadricula=tk.Frame(v,bg=BG); cuadricula.pack(pady=8); botones=[]
for n in range(1,21):
    b=tk.Button(cuadricula,text=str(n),width=6,height=2,bg=PANEL,fg='white',font=('Arial',12,'bold'),relief='flat',command=lambda n=n:jugar(str(n)))
    b.grid(row=(n-1)//5,column=(n-1)%5,padx=3,pady=3); botones.append(b)
etiqueta('Celeste: disponible | Rojo: incorrecto | Verde: correcto','#94a3b8',10)
contador=etiqueta('Intentos: 0',CYAN,15)
boton('VER RANKING (C++)',ranking,'#a16207')
boton('SALIR',v.destroy,'#334155'); actualizar(); v.mainloop()
