from kivy.app import App
from kivy.uix.label import Label

class Dompetin(App):
    def build(self):
        return Label(text='Dompetin Frontend Running')

if __name__=='__main__':
    Dompetin().run()