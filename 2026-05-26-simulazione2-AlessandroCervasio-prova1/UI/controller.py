import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI

        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

        self._chosenRating1=None
        self._chosenRating2=None

        # 1)
        self._chosenGenre=None
        self._chosenYear1= None
        self._chosenYear2= None


        # 2)
        self._chosenCountry2=None

    def fillDDRatings(self):
        ratings= self._model.fillDDRatings()
        for r in ratings:
            self._view._ddrating1.options.append(ft.dropdown.Option(data=r,
                                                                   key=r,
                                                                   on_click=self.chosenRating1
                                                                   ))
            self._view._ddrating2.options.append(ft.dropdown.Option(data=r,
                                                                    key=r,
                                                                    on_click=self.chosenRating2
                                                                    ))

        self._view.update_page()



    def handleCreaGrafo(self, e):
        #controllo che tutti i parametri siano stati inseriti
        if self._chosenRating1 is None or self._chosenRating2 is None:
            self._view.create_alert("Inserire correttamente il range di valutazione")
            return

        self._view.txt_result.controls.clear()
        #costruisco il grafo e ottengo i dettagli
        self._model.buildGraph(self._chosenRating1, self._chosenRating2)
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato correttamente"))
        nodi, archi = self._model.getGraphDetails()
        self._view.txt_result.controls.append(ft.Text(f"Numero nodi: {nodi}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero archi: {archi}"))

        self._view.txt_result.controls.append(ft.Text(f"="*60))

        #top 5 archi con peso maggiore
        top5Archi= self._model.top5ArchiPesoMaggiore()
        for t in top5Archi:
            self._view.txt_result.controls.append(ft.Text(f"{t[0]} -> {t[1]}: {t[2]["weight"]}"))

        #numero di componenti connesse
        num_comp_conn= self._model.nCompConn()
        self._view.txt_result.controls.append(ft.Text(f"Il grafo ha {num_comp_conn} componenti connesse"))

        #componente connessa di dimensione massima
        max_comp_conn =self._model.maxCompConn()
        self._view.txt_result.controls.append(ft.Text(f"La più grande componente connessa è lunga {len(max_comp_conn)}:"))
        for m in max_comp_conn:
            self._view.txt_result.controls.append(
                ft.Text(m))

        self._view._btnCammino.disabled=False

        self._view.update_page()




    def handleCammino(self, e):
        self._view.txt_result.controls.append(ft.Text(f"=" * 60))
        self._view.txt_result.controls.append(ft.Text(f"Percorso più lungo tra gli attori dato il grafico precedentemente costruito:"))

        longestPathAttori= self._model.longestPathAttori()
        for l in longestPathAttori:
            self._view.txt_result.controls.append(ft.Text(l))

        self._view.txt_result.controls.append(ft.Text(f"Percorso più lungo tra gli attori con età decrescente:"))
        longestPathAttoriEtaDESC = self._model.longestPathAttoriEtaDESC()
        for l in longestPathAttoriEtaDESC:
            self._view.txt_result.controls.append(ft.Text(f"{l}: {l.calcolaEta()}"))


        self._view.update_page()


    def chosenRating1(self, e):
        self._chosenRating1 = e.control.data
        print(self._chosenRating1)

    def chosenRating2(self, e):
        self._chosenRating2 = e.control.data
        print(self._chosenRating2)



    # 1)

    def handleCreaGrafo1(self, e):
        if self._chosenGenre is None:
            self._view.create_alert("Inserire genre")
            return
        if self._chosenYear1 is None or self._chosenYear2 is None:
            self._view.create_alert("Inserire entrambi gli anni")
            return
        if self._chosenYear1 > self._chosenYear2:
            self._view.create_alert("L'anno minimo non può essere maggiore dell'anno massimo.")
            return

        self._model.buildGraphGenreYear(self._chosenGenre, self._chosenYear1, self._chosenYear2)
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato correttamente"))
        nodi, archi = self._model.getGraph1Details()
        self._view.txt_result.controls.append(ft.Text(f"Numero nodi: {nodi}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero archi: {archi}"))

        self._view.txt_result.controls.append(ft.Text(f"=" * 60))


        top5Archi = self._model.Top5ArchiPesoMaggiore()
        for t in top5Archi:
            self._view.txt_result.controls.append(ft.Text(f"{t[0]} -> {t[1]}: {t[2]["weight"]}"))

        self._view.txt_result.controls.append(ft.Text(f"Il film con grado uscente massimo è {self._model.NodoGradoUscenteMax()[0]}, con grado {self._model.NodoGradoUscenteMax()[1]} "))

        max_comp_conn = self._model.componenteConnMaggioreConsiderandoNonOrientato()
        self._view.txt_result.controls.append(
            ft.Text(f"La più grande componente connessa, considerando il grafo come non orientato è lunga {len(max_comp_conn)}:"))
        for m in max_comp_conn:
            self._view.txt_result.controls.append(
                ft.Text(m))


        self._view._btnCammino1.disabled=False
        self._view.update_page()


    def handleCammino1 (self, e):
        cammino, peso= self._model.camminoDimMassima()
        self._view.txt_result.controls.append(ft.Text(
            f"Il cammino di dimensione massima contiene {len(cammino)} elementi e ha somma totale dei pesi pari a {peso}:"))

        for c in cammino:
            self._view.txt_result.controls.append(ft.Text(c))



        self._view.update_page()


    def fillDDGenre(self):
        genres = self._model.getAllGenres()
        for i in genres:
            self._view._ddGenre.options.append(ft.dropdown.Option(data=i,
                                                                        key=i,
                                                                        on_click=self.chosenGenre
                                                                        ))
    def chosenGenre(self, e):
        self._chosenGenre = e.control.data
        print(self._chosenGenre)

    def fillDDYears(self):
        years = self._model.getAllMoviesYears()
        for i in years:
            self._view._ddYear1.options.append(ft.dropdown.Option(data=i,
                                                                        key=i,
                                                                        on_click=self.chosenYear1
                                                                        ))
            self._view._ddYear2.options.append(ft.dropdown.Option(data=i,
                                                                  key=i,
                                                                  on_click=self.chosenYear2
                                                                  ))
    def chosenYear1(self, e):
        self._chosenYear1 = e.control.data
        print(self._chosenYear1)

    def chosenYear2(self, e):
        self._chosenYear2 = e.control.data
        print(self._chosenYear2)



    # 2)

    def handleCreaGrafo2(self, e):
        pass


    def handleCammino2 (self, e):
        pass

    def fillDDCountriesMovie(self):
        countries = self._model.getAllMoviesCountries()
        for i in countries:
            self._view._ddCountryMovie.options.append(ft.dropdown.Option(data=i,
                                                                  key=i,
                                                                  on_click=self.chosenCountry2
                                                                  ))

    def chosenCountry2(self, e):
        self._chosenCountry2 = e.control.data
        print(self._chosenCountry2)