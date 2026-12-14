import flet as ft


def main(page: ft.Page):
    page.title = 'verycoolapp'
    page.width= 800
    page.height = 1000
    page.scroll=ft.ScrollMode.AUTO

    games = ['Password Game','Solitare','Snake','Minesweeper','Wordle','Suika','Battleship','Ultimate Tic-Tac-Toe',"I'm not a Robot"]

    def openGame(e:ft.Event[ft.Container]):
        pass
   
    cards = [
        ft.Container(
            width=page.width/5,
            height=page.height/(1+len(games)),
            content=ft.FilledButton(
            game,
        ),
        col={"xs": 12, "sm": 6, "md": 4, "lg": 3, "xl": 2},
        on_click=openGame,
        )
        for game in games
    ]

    layout = ft.Container(
        width=page.width,
        height=page.height,
        content=ft.Column(
            controls=[
            ft.ResponsiveRow(controls=cards, spacing=15
            ),
        ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=2,
            expand=True,
        ),
    )
    
    page.add(layout)

if __name__ == "__main__":
    ft.run(main)
