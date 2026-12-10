#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <utility>
using namespace std;
struct Nodo { string nombre; int victorias; Nodo* siguiente; };
struct Lista {
 Nodo* cabeza=nullptr;
 ~Lista(){while(cabeza){auto p=cabeza;cabeza=p->siguiente;delete p;}}
 Nodo* buscar(const string& n){for(auto p=cabeza;p;p=p->siguiente)if(p->nombre==n)return p;return nullptr;}
 Nodo* registrar(const string& n){auto p=buscar(n);if(p)return p;return cabeza=new Nodo{n,0,cabeza};}
 void ordenar(){bool cambio;do{cambio=false;for(auto p=cabeza;p&&p->siguiente;p=p->siguiente){auto q=p->siguiente;if(p->victorias<q->victorias||(p->victorias==q->victorias&&p->nombre>q->nombre)){swap(p->nombre,q->nombre);swap(p->victorias,q->victorias);cambio=true;}}}while(cambio);}
};
int main(int argc,char** argv){
 if(argc!=3&&argc!=4){cerr<<"Uso: motor registros.csv ranking.csv [alias]\n";return 1;}
 Lista lista; ifstream f(argv[1]); if(!f){cerr<<"No se pudo leer registros.csv\n";return 2;}
 string linea;getline(f,linea);
 while(getline(f,linea)){
 if(!linea.empty()&&linea.back()=='\r')linea.pop_back();
 stringstream ss(linea);string fecha,a,x,b,y,g;
 if(!getline(ss,fecha,';')||!getline(ss,a,';')||!getline(ss,x,';')||!getline(ss,b,';')||!getline(ss,y,';')||!getline(ss,g)||a.empty()||b.empty()||a==b)continue;
 if(g!=a&&g!=b&&g!="Empate")continue;
 auto p=lista.registrar(a);auto q=lista.registrar(b);if(g==a)p->victorias++;else if(g==b)q->victorias++;
 }
 lista.ordenar();ofstream out(argv[2]);if(!out)return 3;
 out<<"posicion;jugador;victorias\n";int i=0;
 for(auto p=lista.cabeza;p;p=p->siguiente){++i;if(argc==3||p->nombre==argv[3])out<<i<<';'<<p->nombre<<';'<<p->victorias<<'\n';}
 out.close();return out?0:4;
}
