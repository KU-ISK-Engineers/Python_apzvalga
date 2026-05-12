from nicegui import ui

def pasveikinti():
    ui.notify('Mygtukas paspaustas!', type='positive')

ui.button('Spustelk mane', on_click=pasveikinti)
ui.icon('thumb_up', color='primary').classes('text-3xl')

ui.run()