import copy

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph=None
        self._nodes=[]

    # 1)
        self._graph1=None
        self._MapMoviesId= {}
        for m in DAO.getAllMovies():
            self._MapMoviesId[m.id]=m

        self._cammino_lungh_max_movie1=[]
        self._peso_tot_max1=0

    # 2)
        self._graph2=None
        self._MapDirectorsId={}
        for d in DAO.getAllDirectors():
            self._MapDirectorsId[d.name_id]=d


    #costruisco una mappa con tutti i nomi
        self._allNames=DAO.getAllNames()
        self._MapIdNames={}
        for n in self._allNames:
            self._MapIdNames[n.id]=n

    #percorso più lungo tra gli attori
        self._longestPathActors=[]

    # percorso più lungo tra gli attori con età DESC
        self._longestPathActorsEtaDESC = []

    def fillDDRatings(self):
        ratings= DAO.getAllDDRatings()
        return ratings

    #costruisco il grafo: nodi = attori che hanno recitato almeno in un film nei rating indicati
    #archi = attori che hanno recitato almeno in uno stesso film, peso dato dagli incassi totali
    def buildGraph(self, rate1, rate2):
        self._graph=nx.Graph()
        nodi= DAO.getActorsWithRangeOfRatings(rate1, rate2)
        self._graph.add_nodes_from(nodi)

        archi = DAO.getActorsHannoRecitatoAssiemeWithRatings(rate1, rate2)
        for a in archi:
            u=self._MapIdNames[a[0]]
            v=self._MapIdNames[a[1]]
            weight= a[2]
            if u in self._graph and v in self._graph:
                self._graph.add_edge(u, v, weight=weight)

    #5 archi di peso amggiore
    def top5ArchiPesoMaggiore (self):
        archi_ord = sorted(self._graph.edges (data=True), key = lambda x:x[2]["weight"], reverse=True)
        return archi_ord[:5]

    #numero componenti connesse
    def nCompConn (self):
        return nx.number_connected_components(self._graph)

    #componente connessa di dimensione massima
    def maxCompConn (self):
        return max(nx.connected_components(self._graph), key = len)

    def longestPathAttori(self):
        self._longestPathActors=[]
        parziale=[]
        for n in self._graph.nodes:
            parziale.append(n)
            self.ricorsivaLongestPathAttori(parziale)
            parziale.pop()
        return self._longestPathActors

    def ricorsivaLongestPathAttori(self, parziale):
        vicini= nx.neighbors(self._graph, parziale[-1])
        for v in vicini:
            if v not in parziale:
                parziale.append(v)
                if len(parziale)> len(self._longestPathActors):
                    self._longestPathActors=copy.deepcopy(parziale)

                self.ricorsivaLongestPathAttori(parziale)
                parziale.pop()


    def longestPathAttoriEtaDESC(self):
        self._longestPathActorsEtaDESC=[]
        parziale=[]
        for n in self._graph.nodes:
            parziale.append(n)
            self.ricorsivaLongestPathAttoriEtaDESC(parziale)
            parziale.pop()
        return self._longestPathActorsEtaDESC

    def ricorsivaLongestPathAttoriEtaDESC(self, parziale):
        vicini= nx.neighbors(self._graph, parziale[-1])
        for v in vicini:
            if v not in parziale and v.calcolaEta()<parziale[-1].calcolaEta():
                parziale.append(v)
                if len(parziale)> len(self._longestPathActorsEtaDESC):
                    self._longestPathActorsEtaDESC=copy.deepcopy(parziale)

                self.ricorsivaLongestPathAttoriEtaDESC(parziale)
                parziale.pop()


    def getGraphDetails (self):
        n_nodi= len(self._graph.nodes)
        n_archi = len(self._graph.edges)
        return (n_nodi, n_archi)



    # PROVE SIMILI AGLI ESAMI DEGLI ANNI PASSATI

    # 1)

    def getAllGenres(self):
        return DAO.getAllGenres()

    def getAllMoviesYears(self):
        return DAO.getAllMoviesYears()

    def buildGraphGenreYear (self, genre, min_year, max_year):
        self._graph1= nx.DiGraph()
        nodi= DAO.getMoviesGenreYearRange(genre, min_year, max_year)
        self._graph1.add_nodes_from(nodi)
        archi_possibili= DAO.getCoppieFilmConAttoriInComune(genre, min_year, max_year)
        for a in archi_possibili:
            if a[2]>0:
                u=self._MapMoviesId[a[0]]
                v = self._MapMoviesId[a[1]]

                avgr_u= DAO.getRatingDelMovie(a[0])[0]
                avgr_v = DAO.getRatingDelMovie(a[1])[0]
                tot_votes = DAO.getRatingDelMovie(a[0])[1] + DAO.getRatingDelMovie(a[1])[1]
                weight= a[2]*tot_votes

                if avgr_u > avgr_v:
                    self._graph1.add_edge(u, v, weight=weight)
                elif avgr_v > avgr_u:
                    self._graph1.add_edge(v, u, weight=weight)
                else:
                    self._graph1.add_edge(v, u, weight=weight)
                    self._graph1.add_edge(u, v, weight=weight)


    def Top5ArchiPesoMaggiore (self):
        lista_archi_ord = list(sorted(self._graph1.edges(data=True), key=lambda x: x[2]["weight"], reverse=True))
        return lista_archi_ord[:5]

    def NodoGradoUscenteMax(self):
        lista_nodi=[]
        for n in self._graph1.nodes:
            grado_out = self._graph1.out_degree(n, weight="weight")
            lista_nodi.append((n, grado_out))

        lista_ord_1 = list(sorted(lista_nodi, key=lambda x: x[1], reverse=True))

        return lista_ord_1[0]

    def componenteConnMaggioreConsiderandoNonOrientato (self):
        comp_conn_max = max(nx.weakly_connected_components(self._graph1), key=len)
        comp_con_ord_rating= sorted(comp_conn_max,
                                    key=lambda x: DAO.getRatingDelMovie(x.id) or 0,
                                    reverse=True)
        return comp_con_ord_rating


    def camminoDimMassima (self):
        nodi= self._graph1.nodes
        parziale=[]
        for n in nodi:
            parziale.append(n)
            somma_pesi=0
            self.ricorsivaMovie1(parziale, somma_pesi)
            parziale.pop()

        return self._cammino_lungh_max_movie1, self._peso_tot_max1

    def ricorsivaMovie1(self, parziale, somma_pesi):
        if len(parziale)> len(self._cammino_lungh_max_movie1):
            self._cammino_lungh_max_movie1= copy.deepcopy(parziale)
            self._peso_tot_max1= somma_pesi

        if len(parziale) == len(self._cammino_lungh_max_movie1):
            if somma_pesi>self._peso_tot_max1:
                self._peso_tot_max1= somma_pesi
                self._cammino_lungh_max_movie1 = copy.deepcopy(parziale)

        successori = self._graph1.successors(parziale[-1])
        for s in successori:
            if self.movieIsAccettabile(s, parziale) and s not in parziale:
                parziale.append(s)
                new_somma_pesi = somma_pesi+self._graph1[parziale[-2]][parziale[-1]]["weight"]
                self.ricorsivaMovie1(parziale, new_somma_pesi)
                parziale.pop()



    def movieIsAccettabile (self, s, parziale):
        ris=False
        durata_s= DAO.getMovieDuration(s.id)
        durata_prec=DAO.getMovieDuration(parziale[-1].id)
        if durata_s > durata_prec:
            ris=True

        return ris


    def getGraph1Details (self):
        n_nodi= len(self._graph1.nodes)
        n_archi = len(self._graph1.edges)
        return n_nodi, n_archi



    # 2)

    def getAllMoviesCountries(self):
        return DAO.getAllMoviesCountries()

    def builidGraphRegisti2(self, country, vMin):
        self._graph2=nx.Graph()
        nodi= DAO.getDirectorsWithMovieCountryAndTotalVotes(country, vMin)
        self._graph2.add_nodes_from(nodi)
        archi=DAO.getCoppieDirectorsSameGenre(country, vMin)
        for a in archi:
            u= self._MapDirectorsId[a[0]]
            v= self._MapDirectorsId[a[1]]
            weight= a[2]
            self._graph2.add_edge(u, v, weight=weight)

    def top5nodiGradoMaggiore(self):
        nodi= self._graph2.nodes
        nodi_ord_grado = sorted(nodi, key=lambda x: self._graph2.degree[x], reverse=True)
        return nodi_ord_grado[:5]

    def num_comp_conn(self):
        return nx.number_connected_components(self._graph2)

    def max_conn_comp2(self):
        return max(nx.connected_components(self._graph2), key=len)




    def getGraph2Details (self):
        n_nodi= len(self._graph2.nodes)
        n_archi = len(self._graph2.edges)
        return n_nodi, n_archi