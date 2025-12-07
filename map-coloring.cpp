#include <iostream>
#include <list>
using namespace std;
class Graph
{
    int V;  
    list<int> *adj;   
public:
    Graph(int V)   { this->V = V; adj = new list<int>[V]; }
    ~Graph()       { delete [] adj; }
    void addEdge(int v, int w);
    void greedyColoring();
};
 
void Graph::addEdge(int v, int w)
{
    adj[v].push_back(w);
    adj[w].push_back(v);  
}
void Graph::greedyColoring()
{
    int result[V];
    result[0]  = 0;
    for (int u = 1; u < V; u++)
        result[u] = -1;  
        
    bool available[V];
    for (int cr = 0; cr < V; cr++)
        available[cr] = false;

    for (int u = 1; u < V; u++)
    {

        list<int>::iterator i;
        for (i = adj[u].begin(); i != adj[u].end(); ++i)
            if (result[*i] != -1)
                available[result[*i]] = true;
 
        int cr;
        for (cr = 0; cr < V; cr++)
            if (available[cr] == false)
                break;
 
        result[u] = cr; 
        for (i = adj[u].begin(); i != adj[u].end(); ++i)
            if (result[*i] != -1)
                available[result[*i]] = false;
    }
 
    for (int u = 0; u < V; u++)
        cout << "Vertex " << u << " --->  Color "
             << result[u] << endl;
}

int main()
{
    Graph g1(31);
    g1.addEdge(0, 1);//kh shomali
    g1.addEdge(0, 4);
    g1.addEdge(0, 5);
    g1.addEdge(1, 2);//kh razavi
    g1.addEdge(1, 5);
    g1.addEdge(1, 6);
    g1.addEdge(2, 6);//kh jonoobi
    g1.addEdge(2, 7);
    g1.addEdge(2, 3);
    g1.addEdge(3, 7);//sistan 
    g1.addEdge(3, 8);
    g1.addEdge(4, 5);//golestan
    g1.addEdge(4, 9);
    g1.addEdge(5, 9);//semnan
    g1.addEdge(5, 10);
    g1.addEdge(5, 17);
    g1.addEdge(5, 11);
    g1.addEdge(5, 6);
    g1.addEdge(6, 7);//yazd
    g1.addEdge(6, 11);
    g1.addEdge(6, 12);
    g1.addEdge(7, 12);//kerman
    g1.addEdge(7, 8);
    g1.addEdge(8, 12);//hormozgan
    g1.addEdge(9, 13);//mazndaran
    g1.addEdge(9, 14);
    g1.addEdge(9, 15);
    g1.addEdge(9, 10);
    g1.addEdge(10, 15);//tehran
    g1.addEdge(10, 16);
    g1.addEdge(10, 17);
    g1.addEdge(11, 16);//esfahan
    g1.addEdge(11, 17);
    g1.addEdge(11, 24);
    g1.addEdge(11, 25);
    g1.addEdge(11, 26);
    g1.addEdge(11, 18);
    g1.addEdge(11, 19);
    g1.addEdge(11, 12);
    g1.addEdge(12, 19);//fars
    g1.addEdge(12, 20);
    g1.addEdge(13, 21);//gilan
    g1.addEdge(13, 22);
    g1.addEdge(13, 14);
    g1.addEdge(14, 22);//qazvin
    g1.addEdge(14, 23);
    g1.addEdge(14, 15);
    g1.addEdge(14, 16);
    g1.addEdge(15, 16);//alborz
    g1.addEdge(16, 23);//markazi
    g1.addEdge(16, 24);
    g1.addEdge(16, 17);//qom
    g1.addEdge(18, 19);//cm&b
    g1.addEdge(18, 25);
    g1.addEdge(19, 25);//k&b-a
    g1.addEdge(19, 20);
    g1.addEdge(20, 25);//busheher
    g1.addEdge(21, 22);//ardabil
    g1.addEdge(21, 26);
    g1.addEdge(22, 26);//zanjan
    g1.addEdge(22, 27);
    g1.addEdge(22, 28);
    g1.addEdge(22, 23);
    g1.addEdge(23, 28);//hamedan
    g1.addEdge(23, 29);
    g1.addEdge(24, 29);//lorestan
    g1.addEdge(24, 30);
    g1.addEdge(25, 30);//khuzstan
    g1.addEdge(26, 27);//azrabaijan sharghi
    g1.addEdge(27, 28);//azarbaijan gharbi
    g1.addEdge(27, 28);
    g1.addEdge(28, 29);//28=kurdestan
    g1.addEdge(29, 30);//29=kermanshah,30=ilam
	cout << "Coloring of Iran map: \n";
    g1.greedyColoring();
    
    return 0;
}

