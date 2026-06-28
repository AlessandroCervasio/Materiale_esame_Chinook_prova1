import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Lab12-Simulazione esame"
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
        self._title = ft.Text("TdP-Simulazione esame imdb", color="blue", size=24)
        self._page.controls.append(self._title)


        self._ddrating1 = ft.Dropdown(label="Voto", hint_text="Rating")
        self._ddrating2 = ft.Dropdown(label="Voto", hint_text="Rating")
        self._controller.fillDDRatings()
        self._btnCreaGrafo = ft.ElevatedButton(text="Crea Grafo", on_click=self._controller.handleCreaGrafo)

        row1 = ft.Row([self._ddrating1,self._ddrating2, self._btnCreaGrafo], alignment=ft.MainAxisAlignment.CENTER,
                      vertical_alignment=ft.CrossAxisAlignment.END)

        self._page.controls.append(row1)

        self._btnCammino = ft.ElevatedButton(text="Trova Cammino", on_click=self._controller.handleCammino, disabled=True)

        row2 = ft.Row([self._btnCammino],
                      alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row2)

        # 1)

        self._ddGenre = ft.Dropdown(label="Genre", hint_text="Genre")
        self._ddYear1 = ft.Dropdown(label="Min-Year", hint_text="Year")
        self._ddYear2 = ft.Dropdown(label="Max-Year", hint_text="Year")
        self._controller.fillDDGenre()
        self._controller.fillDDYears()
        self._btnCreaGrafo1 = ft.ElevatedButton(text="Crea Grafo 1", on_click=self._controller.handleCreaGrafo1)
        self._btnCammino1 = ft.ElevatedButton(text="Trova Cammino 1", on_click=self._controller.handleCammino1,
                                             disabled=True)

        row3 = ft.Row([self._ddGenre, self._ddYear1, self._ddYear2, self._btnCreaGrafo1, self._btnCammino1], alignment=ft.MainAxisAlignment.CENTER,
                      vertical_alignment=ft.CrossAxisAlignment.END)

        self._page.controls.append(row3)

        # 2)
        self._ddCountryMovie = ft.Dropdown(label="Country_movie", hint_text="Country")
        self._controller.fillDDCountriesMovie()
        self._txt_vMin= ft.TextField(label="Numero minimo di voti", hint_text="Vmin")
        self._btnCreaGrafo2 = ft.ElevatedButton(text="Crea Grafo 2", on_click=self._controller.handleCreaGrafo2)
        self._txt_k2 = ft.TextField(label="Valore k2", hint_text="k2")
        self._btnCammino2 = ft.ElevatedButton(text="Trova Cammino 2", on_click=self._controller.handleCammino2,
                                              disabled=True)

        row4 = ft.Row([self._ddCountryMovie, self._txt_vMin, self._btnCreaGrafo2, self._txt_k2, self._btnCammino2],
                      alignment=ft.MainAxisAlignment.CENTER,
                      vertical_alignment=ft.CrossAxisAlignment.END)

        self._page.controls.append(row4)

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
