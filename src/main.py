import flet as ft


def main(page: ft.Page):
    page.title = 'verycoolapp'
    page.scroll=ft.ScrollMode.AUTO
    page.window.min_width = 600
    page.window.min_height = 600

    games = ['Password Game','Solitare','Snake','Minesweeper','Wordle','Suika','Battleship','Ultimate Tic-Tac-Toe',"I'm not a Robot"]

    def openGame(e:ft.Event[ft.Container]):
        pass
   
    cards = [
        ft.Container(
            content=ft.Button(
                ft.Column(
                    controls=[ft.Image(src="icon.svg")],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,

                ),
            ),
        col={"xs": 12, "sm": 6, "md": 4, "lg": 3},
        on_click=openGame,
        
        )
        for game in games
    ]

    layout = ft.Container(
        content=ft.Column(
            controls=[
            ft.ResponsiveRow(controls=cards, spacing=15
            ),
        ],
        spacing=2,
        expand=True,
        ),
    )
    
    page.add(layout)

if __name__ == "__main__":
    ft.run(main)
