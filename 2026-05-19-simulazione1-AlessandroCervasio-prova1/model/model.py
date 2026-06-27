import copy

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph=None
        self._graph1=None    #country customers
        self._graph2=None   #playlist
        self._graph3 =None  #billing country



        self._MapArtistsId ={}
        self.allArtists= DAO.getAllArtists()
        for i in self.allArtists:
            self._MapArtistsId[i.ArtistId]=i

    #percorso di lunghezza massima
        self._longestPathArtisti=[]

    #percorso di lunghezza massima con archi di peso crescente
        self._maxPathPesoASC=[]

    # 1)
        self._MapCustomersId={}
        customers= DAO.getAllCustomers()
        for c in customers:
            self._MapCustomersId[c.CustomerId]=c

        self._graph1=None
        self._nodes1=[]

        self._kclienti_max_spesa=[]
        self._kspesa_massima=0

    # 2)
        self._MapPlaylist={}
        playlists= DAO.getAllPlaylists()
        for p in playlists:
            self._MapPlaylist[p.PlaylistId]=p


        self._precorso_playlist=[]
        self._max_peso_percorso_playlist=0

    # 3)
        self._cammino_billing_year=[]
        self._somma_pesi_c=0



    # metodo per ottenere tutti i generi dal database
    def getAllGenres (self):
        genres = DAO.getAllGenres()
        return genres




    #metodo per ottenere tutti gli artisti con almeno una canzone del genere selezionato
    def getAllArtistsWithGenre (self, genreId):
        lista_artisti= DAO.getAllArtistsWithGenre(genreId)
        return lista_artisti

    def buildGraph(self, genreId):
        #DiGraph per costruire un grafico pesato
        self._graph=nx.DiGraph()

        self._nodes=DAO.getAllArtistsWithGenre(genreId)
        self._graph.add_nodes_from(self._nodes)

        self.tuple_archi= DAO.getCoppieArtistsSameCustomerWithGenre(genreId)
        for t in self.tuple_archi:
            u=self._MapArtistsId[t[0]]
            v=self._MapArtistsId[t[1]]
            popU=self.calcolaPopolarita(t[0], genreId)
            popV=self.calcolaPopolarita(t[1], genreId)
            weight= popU+popV
            if popU > popV:
                self._graph.add_edge(u,v, weight=weight)
            elif popV > popU:
                self._graph.add_edge(v, u, weight=weight)
            else:
                self._graph.add_edge(v, u, weight=weight)
                self._graph.add_edge(u, v, weight=weight)

    def calcolaPopolarita(self, artistId, genreId):
        return DAO.getPopolaritaArtistId(artistId, genreId)

    def calcolaArtistaPiuInfluente(self):
        influenza_max=0
        artista_max_inf=None
        for artista in self._graph.nodes():
            peso_in = self._graph.in_degree(artista, weight="weight")
            peso_out = self._graph.out_degree(artista, weight="weight")
            influenza= peso_out-peso_in
            if influenza> influenza_max:
                influenza_max=influenza
                artista_max_inf=artista

        return (artista_max_inf, influenza_max)

    # calcola i primi 5 archi con peso maggiore in ordine decrescente
    def getEdgesDesc(self):
        lista_archi_ord= list(sorted(self._graph.edges(data=True), key=lambda x: x[2]["weight"], reverse=True))
        return lista_archi_ord[:5]

    # cerco il percorso più lungo con una ricorsiva
    def longestPathArtisti(self, source):
        self._longestPathArtisti=[source]
        parziale=[source]
        self.ricorsivaLongestPathArtisti(parziale)
        return self._longestPathArtisti

    def ricorsivaLongestPathArtisti(self, parziale:list):
        if len(parziale) > len(self._longestPathArtisti):
            self._longestPathArtisti = copy.deepcopy(parziale)
        successori= list(self._graph.successors(parziale[-1]))
        for s in successori:
            if s not in parziale:
                parziale.append(s)
                self.ricorsivaLongestPathArtisti(parziale)
                parziale.pop()

    #trovo un cammmino semplice di lunghezza max tale he ogni arco successivo abbia peso strettamente crescente
    def maxPathArtistiPesoASC(self, source):
        self._maxPathPesoASC = [source]
        parziale = [source]
        self.ricorsivaMaxPathArtistiPesoASC(parziale)
        return self._maxPathPesoASC

    def ricorsivaMaxPathArtistiPesoASC(self, parziale):
        successori=list(self._graph.successors(parziale[-1]))
        for s in successori:
            if s not in parziale:
                if len(parziale)<=1:
                    peso_prec=0
                else:
                    peso_prec=self._graph[parziale[-2]][parziale[-1]]["weight"]

                peso_new=self._graph[parziale[-1]][s]["weight"]
                if peso_prec<peso_new:
                    parziale.append(s)

                    if len(self._maxPathPesoASC)< len(parziale):
                        self._maxPathPesoASC=copy.deepcopy(parziale)

                    self.ricorsivaMaxPathArtistiPesoASC(parziale)
                    parziale.pop()


    def getGraphDetails (self):
        n_nodi= len(self._graph.nodes)
        n_archi = len(self._graph.edges)
        return (n_nodi, n_archi)


    # 1) PROVE SIMILI A TRACCE PASSATE

    def getAllCountries(self):
        return DAO.getAllCountries()

    def buildGraphCustomersCountryGenre(self, country, genreId):
        self._graph1= nx.Graph()
        customers= DAO.getCustomerOnCountryAndGenre(country, genreId)
        for c in customers:
            self._graph1.add_node(self._MapCustomersId[c])
        archi = DAO.getCoppieCustomerCounrySameArtistGnere(country, genreId)
        for a in archi:
            u=self._MapCustomersId[a[0]]
            v=self._MapCustomersId[a[1]]
            weight= a[2]
            if u in self._graph1 and v in self._graph1:
                self._graph1.add_edge(u, v, weight=weight)


    def getEdgesDesc1(self):
        lista_archi_ord= list(sorted(self._graph1.edges(data=True), key=lambda x: x[2]["weight"], reverse=True))
        return lista_archi_ord[:5]

    # numero componenti connesse
    def nCompConn1(self):
        return nx.number_connected_components(self._graph1)

    # componente connessa di dimensione massima con nodi ordinati in base al grado
    def maxCompConnOrdDegree(self):
        comp_conn_max= max(nx.connected_components(self._graph1), key=len)
        comp_con_ord_grado= sorted(comp_conn_max, key= lambda x: self._graph1.degree[x], reverse =True)
        return comp_con_ord_grado

    # identificare un gruppo di kclienti distinti per cui tutti appartengono alla comp conn di dimensione maggiore
    #nessuna coppia di cienti è collegata da un arco e la somma totale spesa dai clienti è massima

    def gruppoKClienti(self, k, genreId):
        self._kclienti_max_spesa = []
        self._kspesa_massima = 0
        clienti= self.maxCompConnOrdDegree()
        for c in clienti:
            parziale=[c]
            self.ricorsivaKClienti (parziale, k, genreId)
            parziale.pop()

        if len(self._kclienti_max_spesa)<k:
            return None

        return (self._kclienti_max_spesa, self._kspesa_massima)

    def ricorsivaKClienti(self, parziale, k, genreId):
        if len(parziale) == k:
            somma=0
            for i in parziale:
                somma+=DAO.getTotalSpesaForCustomerAndGenre(genreId, i.CustomerId)
            if somma> self._kspesa_massima:
                self._kclienti_max_spesa= copy.deepcopy(parziale)
                self._kspesa_massima= somma
            return

        clienti= self.maxCompConnOrdDegree()
        for c in clienti:
            if self.candidabileKClienti(c, parziale) and c not in parziale:
                parziale.append(c)
                self.ricorsivaKClienti(parziale, k, genreId)
                parziale.pop()

    def candidabileKClienti (self, cliente, parziale):
        candidabile=True
        for p in parziale:
            if cliente in nx.neighbors(self._graph1, p):
                candidabile = False
        return candidabile

    def getGraph1Details (self):
        n_nodi= len(self._graph1.nodes)
        n_archi = len(self._graph1.edges)
        return (n_nodi, n_archi)





    # 2)

    # nodi costutiti da playlist che contengono almeno un brano del genere selezionato con durata maggiore o uguale
    # a quella specificata

    # archi: playlist che condividono almeno un brano valido. Arco uscente dal nodo con rilevanza maggiore. Peso: numero brani condivisi

    def buildGraphPlaylist(self, genreId, durationMilliseconds):
        self._graph2= nx.DiGraph()
        nodi= DAO.getPlaylistGenreDuration(genreId, durationMilliseconds)
        self._graph2.add_nodes_from(nodi)
        archi = DAO.getCoppiePlaylistConAlmenoUnoStessoBranoValido(genreId, durationMilliseconds)
        for a in archi:
            u= self._MapPlaylist[a[0]]
            v= self._MapPlaylist[a[1]]
            weight= a[2]

            n_brani_u=DAO.getNumeroBraniPlaylist(a[0])
            n_brani_v = DAO.getNumeroBraniPlaylist(a[1])

            if n_brani_u > n_brani_v:
                self._graph2.add_edge(u, v, weight=weight)
            elif n_brani_v > n_brani_u:
                self._graph2.add_edge(v, u, weight=weight)
            else:
                self._graph2.add_edge(u, v, weight=weight)
                self._graph2.add_edge(v, u, weight=weight)


    # top5 archi per ordine di rilevanza. Rilevanza = peso_entranti - peso_uscenti

    def getListaPlaylistOrdineRilevanza(self):
        lista_tuple_play_rilevanza=[]
        for playlist in self._graph2.nodes:
            peso_in = self._graph2.in_degree(playlist, weight="weight")
            peso_out = self._graph2.out_degree(playlist, weight="weight")
            rilevanza = peso_out-peso_in
            lista_tuple_play_rilevanza.append((playlist, rilevanza))
            lista_ord_2= list(sorted(lista_tuple_play_rilevanza, key=lambda x: x[1], reverse=True))

        return lista_ord_2[:5]


    # cammino semplice che parte da source, rispetta verso degli archi, non attraversa due archi consecutivi con lo stesso peso
    # max somma pesi degli archi

    def percorsoPlaylist(self, source):
        parziale=[source]
        successori= self._graph2.successors(source)
        for s in successori:
            parziale.append(s)
            peso= self._graph2[source][s]["weight"]
            self.ricorsivaPlaylist(parziale, peso)
            parziale.pop()

        return self._precorso_playlist, self._max_peso_percorso_playlist

    def ricorsivaPlaylist(self, parziale, somma_pesi):
        if somma_pesi > self._max_peso_percorso_playlist:
            self._precorso_playlist=copy.deepcopy(parziale)
            self._max_peso_percorso_playlist=somma_pesi

        successori = self._graph2.successors(parziale[-1])
        for s in successori:
            if s not in parziale and self._graph2[parziale[-2]][parziale[-1]]["weight"] != self._graph2[parziale[-1]][s]["weight"]:
                somma_pesi += self._graph2[parziale[-1]][s]["weight"]
                parziale.append(s)
                self.ricorsivaPlaylist(parziale, somma_pesi)
                parziale.pop()

    def getGraph2Details (self):
        n_nodi= len(self._graph2.nodes)
        n_archi = len(self._graph2.edges)
        return (n_nodi, n_archi)


# 3)

    def getAllYearsInvoice (self):
        return DAO.getAllYearsInvoice()

    def buildGraphBillingCountries (self, genreId, year):
        self._graph3=nx.Graph()
        nodi= DAO.getBillingCountryOnGenreAndYear(genreId, year)
        self._graph3.add_nodes_from(nodi)
        archi = DAO.getCoppieBillingCountries(genreId, year)
        for a in archi:
            spesa_u= DAO.getSpesaTotaleInBillingCountry(genreId, year, a[0])
            spesa_v= DAO.getSpesaTotaleInBillingCountry(genreId, year, a[1])
            self._graph3.add_edge(a[0], a[1], weight= spesa_u+spesa_v)

    def getArchiPesoMaggiore(self):
        lista_archi_ord = list(sorted(self._graph3.edges(data=True), key=lambda x: x[2]["weight"], reverse=True))
        return lista_archi_ord[:5]

    def getNodoGradoMassimo(self):
        max_degree_node= max( self._graph3.nodes, key= lambda x:self._graph3.degree[x])
        return max_degree_node

    def maxCompConnOrdDESSpesaTotaleNelGenere(self, genreId, year):
        comp_conn_max= max(nx.connected_components(self._graph3), key=len)
        comp_con_ord_grado= sorted(comp_conn_max, key= lambda x: DAO.getSpesaTotaleInBillingCountry(genreId, year, x) or 0, reverse =True)
        return comp_con_ord_grado

    def getGraph3Details (self):
        n_nodi= len(self._graph3.nodes)
        n_archi = len(self._graph3.edges)
        return (n_nodi, n_archi)


    def camminoBillingYear (self, genreId, year):
        nodi= self._graph3.nodes
        parziale=[]
        for n in nodi:
            parziale.append(n)
            spesa_tot_paese_or= DAO.getSpesaTotaleInBillingCountry(genreId, year, n)
            self.ricorsivaBillingYear(parziale, spesa_tot_paese_or, 0, genreId, year)
            parziale.pop()

        return self._cammino_billing_year

    def ricorsivaBillingYear(self, parziale, spesa_tot_paese_or, somma_pesi_p, genreId, year):

        if len(parziale)> len(self._cammino_billing_year):
            if DAO.getSpesaTotaleInBillingCountry(genreId, year, parziale[-1])>=spesa_tot_paese_or:
                self._cammino_billing_year= copy.deepcopy(parziale)
                self._somma_pesi_c= somma_pesi_p

        elif len(parziale)== len(self._cammino_billing_year):
            if DAO.getSpesaTotaleInBillingCountry(genreId, year, parziale[-1]) >= spesa_tot_paese_or:
                if somma_pesi_p> self._somma_pesi_c:
                    self._cammino_billing_year = copy.deepcopy(parziale)
                    self._somma_pesi_c = somma_pesi_p

        for n in nx.neighbors(self._graph3, parziale[-1]):
            if len(parziale)<=1:
                peso_prec=0
            else:
                peso_prec=self._graph3[parziale[-2]][parziale[-1]]["weight"]
            if n not in parziale and peso_prec <self._graph3[parziale[-1]][n]["weight"]:
                new_somma_pesi_p=somma_pesi_p+self._graph3[parziale[-1]][n]["weight"]
                parziale.append(n)
                self.ricorsivaBillingYear(parziale, spesa_tot_paese_or, new_somma_pesi_p, genreId, year)
                parziale.pop()





