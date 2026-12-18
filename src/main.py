import flet as ft


def main(page: ft.Page):
    page.title = 'verycoolapp'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.scroll=ft.ScrollMode.AUTO
    page.window.min_width = 600
    page.window.min_height = 600
    

    games = [{'name': 'Password Game',
             'image': "icon.svg"},
            {'name': 'Solitare', 
             'image': "icon.svg"}, 
            {'name': 'Snake', 
             'image': "icon.svg"}, 
            {'name': 'Minesweeper', 
             'image': "icon.svg"}, 
            {'name': 'Wordle', 
             'image': "icon.svg"}, 
            {'name': 'Suika', 
             'image': "icon.svg"}, 
            {'name': 'Battleship', 
             'image': "icon.svg"}, 
            {'name': 'Ultimate Tic-Tac-Toe', 
             'image': "icon.svg"}, 
            {'name': "I'm not a Robot", 
             'image': "icon.svg"}]

    def openGame(e:ft.Event[ft.Container]):
        pass
   
    cards = [
        
        ft.Container(
            content=ft.Image(
                src=game['image'], height=100,
            
            ),
        col={"xs": 12, "sm": 6, "md": 4, "lg": 3},
        on_click=openGame,
        aspect_ratio=2.2
        )
        for game in games
        
    ]

    layout = ft.Container(
        content=ft.Column(
            controls=[
            ft.Image(src="gameTitle_01 (2000 x 1000 px).png", width=400, height=200),
            ft.ResponsiveRow(controls=cards, spacing=30, run_spacing=30
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=5,
        expand=True,
        ),
    )
    
    page.add(layout)

if __name__ == "__main__":
    ft.run(main)
