import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Lab11-Simulazione esame"
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.LIGHT
        # controller (it is not initialized. Must be initialized in the main, after the controller is created)
        self._controller = None
        # graphical elements
        self._title = None
        self.txt_name = None
        self.btn_hello = None
        self.txt_result = None
        self.txt_container = None

    def load_interface(self):
        # title
        self._title = ft.Text("TdP-Simulazione esame Chinook", color="blue", size=24)
        self._page.controls.append(self._title)


        self._ddGenre = ft.Dropdown(label="Genere", width=250)
        self._controller.fillDDGenre()
        self._btnCreaGrafo = ft.ElevatedButton(text="Crea Grafo",
                                               on_click=self._controller.handleCreaGrafo, width=250)

        row1 = ft.Row([self._ddGenre, self._btnCreaGrafo],
                      alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row1)

        self._ddArtist = ft.Dropdown(label="Artist", width=250)
        self._btnCreaGrafo = ft.ElevatedButton(text="Trova Cammino", on_click=self._controller.handleCammino, width=250)

        row2 = ft.Row([self._ddArtist, self._btnCreaGrafo],
                      alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row2)

        # RICHIESTE SIMILI AD ALTRE PROVE D'ESAME

        # 1) COUNTRY, K CLIENTI
        self._ddConuntries = ft.Dropdown(label="Country", width=250)
        self._controller.fillDDCountries()
        self._btnCreaGrafo1 = ft.ElevatedButton(text="Crea Grafo Countries",on_click=self._controller.handleCreaGrafoCountries, width=250)
        self._txt_k_clienti_countries= ft.TextField(label= "inserisci il k numero di clienti")
        self._btnEffettuaAnalisiCountriesKclienti=ft.ElevatedButton(text="Analisi Countries",on_click=self._controller.handleEffettuaAnalisiCountriesKclienti, width=250, disabled= True)
        row3 = ft.Row([self._ddConuntries, self._btnCreaGrafo1, self._txt_k_clienti_countries, self._btnEffettuaAnalisiCountriesKclienti],
                      alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row3)



    # PLAYLIST
        self._txt_duration_seconds = ft.TextField(label="Inserisci la durata di una traccia in secondi")
        self._btnCreaGrafo2 = ft.ElevatedButton(text="Crea Grafo Playlist",
                                                on_click=self._controller.handleCreagrafoPlaylist, width=250)
        self._ddPlaylists = ft.Dropdown(label="Playlist", width=250)
        self._btnEffettuaAnalisiPlaylist=ft.ElevatedButton(text="Analisi Playlist",on_click=self._controller.handleEffettuaAnalisiPlaylist, width=250, disabled= True)
        row4 = ft.Row([self._txt_duration_seconds, self._btnCreaGrafo2, self._ddPlaylists,
                       self._btnEffettuaAnalisiPlaylist],
                      alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row4)
        self._page.update()

    # BILLING COUNTRIES
        self._ddYearBilling = ft.Dropdown(label="Year Billing Country", width=250)
        self._btnCreaGrafo3 = ft.ElevatedButton(text="Crea Grafo Playlist",
                                                on_click=self._controller.handleCreaGrafoBillingCountries, width=250)
        self._btnEffettuaAnalisiBillingCountries = ft.ElevatedButton(text="Analisi Billing Country",
                                                             on_click=self._controller.handleEffettuaAnalisiBillingCountries,
                                                             width=250, disabled=True)
        row5 = ft.Row([self._ddYearBilling, self._btnCreaGrafo3, self._btnEffettuaAnalisiBillingCountries,
                       ],
                      alignment=ft.MainAxisAlignment.CENTER)
        self._controller.fillDDYearBilling()
        self._page.controls.append(row5)
        self._page.update()










    # List View where the reply is printed
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        self._page.controls.append(self.txt_result)
        self._page.update()
    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def create_alert(self, message):
        dlg = ft.AlertDialog(title=ft.Text(message))
        self._page.dialog = dlg
        dlg.open = True
        self._page.update()

    def update_page(self):
        self._page.update()