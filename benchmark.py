import csv, subprocess, tempfile, time, statistics, pathlib, sys
motor=pathlib.Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as d:
 p=pathlib.Path(d)/'registros.csv'; q=p.with_name('ranking.csv')
 for n in (10,100,1000,10000):
  with p.open('w') as f:
   f.write('fecha;jugador1;intentos1;jugador2;intentos2;ganador\n')
   for i in range(n): f.write(f'2026;A{i};1;B{i};2;A{i}\n')
  tiempos=[]
  for _ in range(3):
   t=time.perf_counter();subprocess.run([str(motor),str(p),str(q)],check=True);tiempos.append((time.perf_counter()-t)*1000)
  assert len(q.read_text().splitlines())==2*n+1
  print(f'{n};{2*n};{statistics.median(tiempos):.3f}')
