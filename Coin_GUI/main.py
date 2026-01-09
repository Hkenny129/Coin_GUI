# Sample Python application demonstrating the
# working of FloatLayout in Kivy

import kivy

# base Class of your App inherits from the App class.
# app:always refers to the instance of your application
from kivy.app import App

# creates the button in kivy
# if not imported shows the error
from kivy.uix.button import Button

# module consist the floatlayout
# to work with FloatLayout first
# you have to import it
from kivy.uix.floatlayout import FloatLayout

from kivy.properties import NumericProperty, ObjectProperty

# To change the kivy default settings
# we use this module config
from kivy.config import Config

# 0 being off 1 being on as in true / false
# you can use 0 or 1 && True or False
Config.set('graphics', 'resizable', True)

# Builder is used when .kv file is
# to be used in .py file
from kivy.lang import Builder

# The screen manager is a widget
# dedicated to managing multiple screens for your application.
from kivy.uix.screenmanager import ScreenManager, Screen

#This is used for fullscreen
from kivy.core.window import Window
Window.fullscreen = 'auto'

#change background colour
Window.clearcolor = (0.1, 0.1, 0.1, 1.0)
# You can create your kv code in the Python file
Builder.load_string("""
<ScreenOne>:
    FloatLayout:
        Label:
            text: 'Coin-Banknote Twowards Conversion Machine'
            font_size: "60sp"
            pos_hint: {"x":0.4, "top":0.9}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Button:
            text: "Start coin exchange"
            font_size: "60sp"
            size_hint: 0.3, 0.5
            pos_hint: {"x":0.35, "top":0.7}
            background_color : 0, 0, 1, 1
            on_press:
                # You can define the duration of the change
                # and the direction of the slide
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.manager.current = 'screen_two'

<ScreenTwo>:
    a2:b2
    FloatLayout:
        Label:
            id:b2
            text: 'You have inputted: $0'
            font_size: "60sp"
            pos_hint: {"x":0.4, "top":0.9}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1

        Button:
            text: "Money +10(test only)"
            font_size: "60sp"
            size_hint: 0.3, 0.4
            pos_hint: {"x":0.1, "top":0.7}
            background_color : 1, 1, 0, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.moneyPlus10()

        Button:
            text: "Money +1(test only)"
            font_size: "60sp"
            size_hint: 0.3, 0.4
            pos_hint: {"x":0.6, "top":0.7}
            background_color : 1, 1, 0, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.moneyPlus1()
                
        Button:
            text: "Next"
            font_size: "60sp"
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.8, "top":0.15}
            background_color : 1, 1, 0, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.manager.current = 'screen_three'
                
        Button:
            text: "Cancel"
            font_size: "60sp"
            size_hint: 0.2, 0.1
            pos_hint: {"x":0, "top":0.15}
            background_color : 1, 1, 0, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.moneyClear()
                root.manager.current = 'screen_one'

<ScreenThree>:
    BoxLayout:
        Button:
            text: "Banknotes to coins test page 1"
            font_size: "60sp"
            background_color : 1, 0, 1, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.manager.current = 'screen_four'

<ScreenFour>:
    BoxLayout:
        Button:
            text: "Coins to Banknotes test page 2"
            font_size: "60sp"
            background_color : 0, 1, 1, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.manager.current = 'screen_five'

<ScreenFive>:
    BoxLayout:
        Button:
            text: "Banknotes to coins test page 3"
            font_size: "60sp"
            background_color : 1, 0, 0, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.current = 'screen_one'


""")


# Create a class for all screens in which you can include
# helpful methods specific to that screen
class ScreenOne(Screen):
    pass

class ScreenTwo(Screen):
    a1 = NumericProperty(0)
    a2 = ObjectProperty()

    def moneyPlus1(self):
        self.a1 += 1

    def moneyPlus10(self):
        self.a1 += 10

    def moneyClear(self):
        self.a1 = 0

    def on_a1(self, instance, value):
            self.a2.text = f'You have inputted: ${value}'


class ScreenThree(Screen):
    pass


class ScreenFour(Screen):
    pass


class ScreenFive(Screen):
    pass


# The ScreenManager controls moving between screens

screen_manager = ScreenManager()

# Add the screens to the manager and then supply a name
# that is used to switch screens
screen_manager.add_widget(ScreenOne(name="screen_one"))
screen_manager.add_widget(ScreenTwo(name="screen_two"))
screen_manager.add_widget(ScreenThree(name="screen_three"))
screen_manager.add_widget(ScreenFour(name="screen_four"))
screen_manager.add_widget(ScreenFive(name="screen_five"))


# creating the App class
class MyApp(App):

    def build(self):

        return screen_manager


# run the App
if __name__ == "__main__":
    MyApp().run()
