import sys, tempfile, pathlib, unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'python_juego'))
import logica as l
class Pruebas(unittest.TestCase):
 def test_integracion(self):
  with tempfile.TemporaryDirectory() as d:
   l.ARCHIVO=pathlib.Path(d)/'registros.csv'; l.RANKING=l.ARCHIVO.with_name('ranking.csv')
   self.assertEqual(l.obtener_ranking(),'No hay partidas registradas')
   j=l.Juego('A','B');j.secreto=2;j.jugar('1')
   with self.assertRaises(ValueError):j.jugar('1')
   j.jugar('2');j.avanzar();j.secreto=3;j.jugar('3');self.assertEqual(j.avanzar(),'B');self.assertIsNone(j.error_ranking)
   self.assertIn('1. B: 1',l.obtener_ranking());self.assertEqual(l.obtener_ranking('Z'),'Sin coincidencias');self.assertIn('B: 1',l.obtener_ranking('B'))
   j=l.Juego('A','B');j.secreto=1;j.jugar('1');j.avanzar();j.secreto=1;j.jugar('1');self.assertEqual(j.avanzar(),'Empate');self.assertIn('B: 1',l.obtener_ranking())
if __name__=='__main__':unittest.main()
