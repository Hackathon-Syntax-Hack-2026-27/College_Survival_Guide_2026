# Code Created By: attpoojani
# Started developing 20/12/2026
# Note to Self: remove long comments that aren't abstraction once complete 

# Import statements
import math
import flet as ft

'''Main code taken from the following site:
  https://flet.dev/docs/getting-started/create-flet-app#container
  Took the clicker site and used it as a base by commenting the code
  Then used the container code as a template to create containers holding text, images, and buttons        
'''
def main(page: ft.Page):
    '''This is found using the following two sites:
      https://flet.dev/docs/controls/dismissible/
      https://flet.dev/docs/cookbook/colors/
      The first site explains how to change background colors in the Dismissible ListTiles example
      The second site explains that changing the background can be done using the provided colors from flet 
          (as seen in the Dismissible ListTiles example) or using hex values.'''  
    page.bgcolor = "#ecacff"
    '''ft.Container(
         alignment=ft.Alignment.CENTER,
         width=150,
         height=150,
         border_radius=ft.BorderRadius.all(5),
         gradient=ft.LinearGradient(
           begin=ft.Alignment.TOP_LEFT,
           end=ft.Alignment(0.8, 1),
           tile_mode=ft.GradientTileMode.MIRROR,
           rotation=math.pi / 3,
           colors=[
               "0xff1f005c",
               "0xff5b0060",
               "0xff870160",
               "0xffac255e",
               "0xffca485c",
               "0xffe16b5c",
               "0xfff39060",
               "0xffffb56b",
           ],
         ),
    ) '''  
    '''page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                    ft.Container(
                        alignment=ft.Alignment.CENTER,
                        width=150,
                        height=150,
                        border_radius=ft.BorderRadius.all(5),
                        gradient=ft.LinearGradient(
                            begin=ft.Alignment.TOP_LEFT,
                            end=ft.Alignment(0.8, 1),
                            tile_mode=ft.GradientTileMode.MIRROR,
                            rotation=math.pi / 3,
                            colors=[
                                "0xff1f005c",
                                "0xff5b0060",
                                "0xff870160",
                                "0xffac255e",
                                "0xffca485c",
                                "0xffe16b5c",
                                "0xfff39060",
                                "0xffffb56b",
                            ],
                        ),
                    )
                ],
            ),
        )
    )           
    counter = ft.Text("0", size=50, data=0)

    def increment_click(e):
        counter.data += 1
        counter.value = str(counter.data)

    page.floating_action_button = ft.FloatingActionButton(
        icon=ft.Icons.ADD, on_click=increment_click
    )
    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Container(
                content=counter,
                alignment=ft.Alignment.CENTER,
            ),              
        )          
    )    
    https://flet.dev/docs/controls/text/#flet.Text.color
    used to control text options   
  '''
    page.add(
        ft.Container(
           content=ft.Text("Welcome Back"),
           bgcolor= "#00000000",
           padding=12,
           border_radius=8,
            )  
         )        



if __name__ == "__main__":
    ft.run(main)
