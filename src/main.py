import flet as ft


def main(page: ft.Page):
    page.title = 'verycoolapp'
    page.width= 800
    page.height = 1000
    #page.theme = ft.Theme()
    counter = ft.Text("0", size=50, data=0)

    games = ['Password Game','Solitare','Snake','Minesweeper']

    def openGame(e:ft.Event[ft.Container]):
        pass
    # def increment_click(e: ft.Event[ft.FloatingActionButton]):
    #     counter.data += 1
    #     counter.value = str(counter.data)
    
    cards = [
        ft.Container(
            width=100,
            height=100,
            content=ft.FilledButton(game),
            on_click=openGame,
        )
        for game in games
    ]
    layout = ft.Container(
        width=page.width,
        height=page.height,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[ft.ResponsiveRow(controls=cards, spacing=15)],
            spacing=2
        ),
    )
    # page.floating_action_button = ft.FloatingActionButton(
    #     icon=ft.Icons.ADD, key="increment", on_click=increment_click

    page.add(layout)

if __name__ == "__main__":
    ft.run(main)
