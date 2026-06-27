import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._chosenGenre=None
        self._chosenArtist=None

        # 1)
        self._chosenCountry=None

        # 2)
        self._duration_milliseconds = 0
        self._chosenPlaylist=None

        # 3)
        self._chosenYearBilling= None




    def fillDDGenre(self):
        genres= self._model.getAllGenres()
        for i in genres:
            self._view._ddGenre.options.append(ft.dropdown.Option(data=i,
                                                                  key=i.Name,
                                                                  on_click=self.chosenGenre
                                                                  ))

        self._view.update_page()

    #recupero i generi dal model e per ogni genere appendo il nome nella dd.
    #Richiamo self.chosenGenre che mi permette di salvare in una variabile il genere scelto
    #e di stamparlo in console

    def fillDDArtist (self):
        artisti= self._model._graph.nodes
        for a in artisti:
            self._view._ddArtist.options.append(ft.dropdown.Option(data=a,
                                                                  key=a.Name,
                                                                  on_click=self.chosenArtist
                                                                  ))



    def handleCreaGrafo(self, e):
        self._view.txt_result.controls.clear()
        # condizione per verificare se il genere sia stato selezionato
        if self._chosenGenre is None:
            self._view.create_alert(f"Selezionare un genere musicale per proseguire")
            return

        self._model.buildGraph(self._chosenGenre.GenreId)
        self._view.txt_result.controls.append(ft.Text(f"Grafo correttamente creato:"))
        n_nodi, n_archi = self._model.getGraphDetails()
        self._view.txt_result.controls.append(ft.Text(f"Numero nodi: {n_nodi}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero archi: {n_archi}"))

        # artista più influente calcolato nel model
        artista, influenza = self._model.calcolaArtistaPiuInfluente()
        self._view.txt_result.controls.append(ft.Text(f"Artista più influente: {artista}, con influenza {influenza}"))

        # top 5 archi con peso decrescente calcolati nel model
        self._view.txt_result.controls.append(ft.Text(f"Top 5 archi:"))
        archi=self._model.getEdgesDesc()
        for a in archi:
            self._view.txt_result.controls.append(ft.Text(f"{a[0]} -> {a[1]}: {a[2]["weight"]}"))

        self.fillDDArtist()
        self._view.update_page()




    def handleCammino(self,e):
        #controllo che sia stato selezionato un artista
        if self._chosenArtist is None:
            self._view.create_alert(f"Selezionare un artista musicale per proseguire nella ricerca")
            return


        self._view.txt_result.controls.append(ft.Text(f"="*60))

        longest_path=self._model.longestPathArtisti(self._chosenArtist)
        for l in longest_path:
            self._view.txt_result.controls.append(ft.Text(f"{l.Name}"))

        self._view.txt_result.controls.append(ft.Text(f"="*60))

        max_path_ASC=self._model.maxPathArtistiPesoASC(self._chosenArtist)
        for m in max_path_ASC:
            self._view.txt_result.controls.append(ft.Text(f"{m.Name}"))


        self._view.update_page()



    def chosenGenre(self, e):
        self._chosenGenre=e.control.data
        print(self._chosenGenre)

    def chosenArtist(self, e):
        self._chosenArtist = e.control.data
        print(self._chosenArtist)


    # 1) PROVE SIMILI A QUELLE DEGLI ANNI SCORSI

    def fillDDCountries(self):
        countries= self._model.getAllCountries()
        for c in countries:
            self._view._ddConuntries.options.append(ft.dropdown.Option(data=c,
                                                                   key=c,
                                                                   on_click=self.chosenCountry
                                                                   ))
    def handleCreaGrafoCountries(self, e):
        self._view.txt_result.controls.clear()
        # condizione per verificare se il Country sia stato selezionato
        if self._chosenCountry is None:
            self._view.create_alert(f"Selezionare un Paese per proseguire")
            return
        # condizione per verificare se il genere sia stato selezionato
        if self._chosenGenre is None:
            self._view.create_alert(f"Selezionare un genere musicale per proseguire")
            return

        self._model.buildGraphCustomersCountryGenre(self._chosenCountry, self._chosenGenre.GenreId)
        self._view.txt_result.controls.append(ft.Text(f"Grafo correttamente creato:"))
        n_nodi, n_archi = self._model.getGraph1Details()
        self._view.txt_result.controls.append(ft.Text(f"Numero nodi: {n_nodi}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero archi: {n_archi}"))

        self._view.txt_result.controls.append(ft.Text(f"I 5 archi di peso maggiore sono:"))
        top5_archi_peso_maggiore= self._model.getEdgesDesc1()
        for t in top5_archi_peso_maggiore:
            self._view.txt_result.controls.append(ft.Text(f"{t[0]} -> {t[1]}: {t[2]["weight"]}"))

        n_comp_conn=self._model.nCompConn1()
        self._view.txt_result.controls.append(ft.Text(f"Il grafo possiede {(n_comp_conn)} componenti connesse:"))
        max_comp_conn_ord= self._model.maxCompConnOrdDegree()
        for m in max_comp_conn_ord:
            self._view.txt_result.controls.append(ft.Text(f"{m} -- {self._model._graph1.degree[m]}"))

        self._view._btnEffettuaAnalisiCountriesKclienti.disabled=False

        self._view.update_page()



    def handleEffettuaAnalisiCountriesKclienti(self, e):
        if self._chosenGenre or self._view._txt_k_clienti_countries.value is None:
            self._view.create_alert(f"Selezionare un genere musicale per proseguire")
            return

        if self._view._txt_k_clienti_countries.value is None:
            self._view.create_alert(f"Selezionare un valore k proseguire")
            return
        try:
            k_clienti=int(self._view._txt_k_clienti_countries.value)

        except ValueError:
            self._view.create_alert("Inserire un numero intero nell'apposito campo per proseguire!")
            return


        dim_comp_conn= len(self._model.maxCompConnOrdDegree())
        if k_clienti>dim_comp_conn:
            self._view.create_alert(f"Inserire un numero minore della dimensione della componente connessa massima ({dim_comp_conn})")
            return

        self._view.txt_result.controls.append(ft.Text(f"="*60))

        if self._model.gruppoKClienti(k_clienti, self._chosenGenre.GenreId) is None:
            self._view.txt_result.controls.append(ft.Text(f"Non è stato possibile creare un gruppo con {k_clienti} clienti. Provare un numero più piccolo"))
            return

        kClienti_result= self._model.gruppoKClienti(k_clienti, self._chosenGenre.GenreId)[0]
        for k in kClienti_result:
            self._view.txt_result.controls.append(ft.Text(k))

        kspesaTot=self._model.gruppoKClienti(k_clienti, self._chosenGenre.GenreId)[1]
        self._view.txt_result.controls.append(ft.Text(f"Spesa totale: {kspesaTot}"))

        self._view.update_page()





    def chosenCountry(self, e):
        self._chosenCountry = e.control.data
        print(self._chosenCountry)


    # 2)
    def handleCreagrafoPlaylist(self, e):
        if self._chosenGenre is None:
            self._view.create_alert(f"Selezionare un genere  musicale per proseguire")
            return

        if self._view._txt_duration_seconds.value is None:
            self._view.create_alert(f"Selezionare una durata per proseguire")
            return
        try:
            duration_seconds=int(self._view._txt_duration_seconds.value)

        except ValueError:
            self._view.create_alert("Inserire un numero intero nell'apposito campo dei secondi per proseguire!")
            return

        self._duration_milliseconds= 1000* duration_seconds
        self._view.txt_result.controls.clear()

        self._model.buildGraphPlaylist(self._chosenGenre.GenreId, self._duration_milliseconds)
        self._view.txt_result.controls.append(ft.Text(f"Grafo correttamente creato:"))
        n_nodi, n_archi = self._model.getGraph2Details()
        self._view.txt_result.controls.append(ft.Text(f"Numero nodi: {n_nodi}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero archi: {n_archi}"))

        self._view.txt_result.controls.append(ft.Text(f"Le 5 playlist più rilevanti sono:"))
        top5_playlist_piu_rilevanti = self._model.getListaPlaylistOrdineRilevanza()
        for t in top5_playlist_piu_rilevanti:
            self._view.txt_result.controls.append(ft.Text(f"{t[0]}, rilevanza: {t[1]}"))

        self.fillDDPlaylist()
        self._view._btnEffettuaAnalisiPlaylist. disabled=False
        self._view.update_page()


    def handleEffettuaAnalisiPlaylist(self, e):
        if self._chosenPlaylist is None:
            self._view.create_alert(f"Selezionare una Playlist per proseguire")
            return

        self._view.txt_result.controls.append(ft.Text(f"="*60))

        percorso_playlist,  peso_complessivo = self._model.percorsoPlaylist(self._chosenPlaylist)
        for p in percorso_playlist:
            self._view.txt_result.controls.append(ft.Text(p))

        self._view.txt_result.controls.append(ft.Text(f"Peso complessivo: {peso_complessivo}"))

        self._view.update_page()




    def fillDDPlaylist(self):
        playslists= self._model._graph2.nodes
        for i in playslists:
            self._view._ddPlaylists.options.append(ft.dropdown.Option(data=i,
                                                                  key=i.Name,
                                                                  on_click=self.chosenPlaylist
                                                                  ))

    def chosenPlaylist(self, e):
        self._chosenPlaylist = e.control.data
        print(self._chosenPlaylist)


    # 3)
    def handleCreaGrafoBillingCountries (self, e):
        if self._chosenYearBilling is None:
            self._view.create_alert(f"Selezionare un Anno per proseguire")
            return

        if self._chosenGenre is None:
            self._view.create_alert(f"Selezionare un genere  musicale per proseguire")
            return

        self._model.buildGraphBillingCountries(self._chosenGenre.GenreId, self._chosenYearBilling)
        self._view.txt_result.controls.append(ft.Text(f"Grafo correttamente creato:"))
        n_nodi, n_archi = self._model.getGraph3Details()
        self._view.txt_result.controls.append(ft.Text(f"Numero nodi: {n_nodi}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero archi: {n_archi}"))

        self._view.txt_result.controls.append(ft.Text(f"Top 5 archi di peso maggiore:"))
        archi_p_maggiore= self._model.getArchiPesoMaggiore()
        for a in archi_p_maggiore:
            self._view.txt_result.controls.append(ft.Text(f"{a[0]} -> {a[1]}: {a[2]["weight"]}"))


        nodo_grado_max= self._model.getNodoGradoMassimo()
        self._view.txt_result.controls.append(ft.Text(f"Paese con grado massimo: {nodo_grado_max}"))

        self._view.txt_result.controls.append(ft.Text(f"Componente connessa di dimesnione maggiore ordinando in senso decrescente:"))
        comp_c_max_billing= self._model.maxCompConnOrdDESSpesaTotaleNelGenere(self._chosenGenre.GenreId, self._chosenYearBilling)
        for c in comp_c_max_billing:
            self._view.txt_result.controls.append(ft.Text(c))

        self._view._btnEffettuaAnalisiBillingCountries.disabled=False




        self._view.update_page()





    def handleEffettuaAnalisiBillingCountries (self, e):
        pass

    def fillDDYearBilling(self):
        years = self._model.getAllYearsInvoice()
        for i in years:
            self._view._ddYearBilling.options.append(ft.dropdown.Option(data=int(i),
                                                                      key=i,
                                                                      on_click=self.chosenYearBilling
                                                                      ))

    def chosenYearBilling(self, e):
        self._chosenYearBilling = e.control.data
        print(self._chosenYearBilling)