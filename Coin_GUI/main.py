import kivy
from kivy.app import App
from kivy.properties import NumericProperty
from kivy.config import Config
Config.set('graphics', 'resizable', True)

# Builder is used when .kv file is to be used in .py file
from kivy.lang import Builder

# The screen manager is a widget to managing multiple screens for the application.
from kivy.uix.screenmanager import ScreenManager, Screen

#This is used for fullscreen
from kivy.core.window import Window
Window.fullscreen = 'auto'

#This is used for change background colour (R, G, B, A)
Window.clearcolor = (0.1, 0.1, 0.1, 1.0)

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
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.manager.current = 'screen_two'
                app.update_screen_two_label()

<ScreenTwo>:
    FloatLayout:
        Label:
            id:currently_inputted_label
            text: 'You have inputted: $0'
            font_size: "60sp"
            pos_hint: {"x":0.4, "top":1.0}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1

        Button:
            text: "Money +20 banknote(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.8}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus20banknote()
        
        Button:
            text: "Money +50 banknote(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.7}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus50banknote()
        
        Button:
            text: "Money +100 banknote(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.6}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus100banknote()
        
        Button:
            text: "Money +500 banknote(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.5}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus500banknote()
        
        Button:
            text: "Money +1000 banknote(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.4}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus1000banknote()

        Button:
            text: "Money +1 coin(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.8}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus1coin()
                
        Button:
            text: "Money +2 coin(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.7}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus2coin()
                
        Button:
            text: "Money +5 coin(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.6}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus5coin()
                
        Button:
            text: "Money +10 coin(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.5}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus10coin()
                
        Button:
            text: "Money +10 banknote(test only)"
            font_size: "50sp"
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.4}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus10banknote()
                
        Button:
            text: "Next"
            font_size: "60sp"
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.8, "top":0.15}
            background_color : 0, 1, 1, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.manager.current = 'screen_three'
                app.update_screen_three_label()
                
        Button:
            text: "Cancel"
            font_size: "60sp"
            size_hint: 0.2, 0.1
            pos_hint: {"x":0, "top":0.15}
            background_color : 1, 1, 0, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                app.output_original_combo()
                app.moneyClear()
                root.manager.current = 'screen_one'

<ScreenThree>:
    FloatLayout:
        Label:
            id: total_money_label
            text: 'Total Money: $0'
            font_size: "60sp"
            pos_hint: {"x": 0.4, "top": 0.9}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_1_coin_label
            text: '$1 coin inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.2, "top": 0.8}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_2_coin_label
            text: '$2 coin inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.2, "top": 0.7}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_5_coin_label
            text: '$5 coin inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.2, "top": 0.6}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_10_coin_label
            text: '$10 coin inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.2, "top": 0.5}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_10_banknote_label
            text: '$10 banknote inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.2, "top": 0.4}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_20_banknote_label
            text: '$20 banknote inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.6, "top": 0.8}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_50_banknote_label
            text: '$50 banknote inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.6, "top": 0.7}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_100_banknote_label
            text: '$100 banknote inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.6, "top": 0.6}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_500_banknote_label
            text: '$500 banknote inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.6, "top": 0.5}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_1000_banknote_label
            text: '$1000 banknote inputted: 0'
            font_size: "60sp"
            pos_hint: {"x": 0.6, "top": 0.4}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Button:
            text: "Next"
            font_size: "60sp"
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.8, "top":0.15}
            background_color : 0, 1, 1, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.manager.current = 'screen_four'
                app.update_screen_four_label()
                app.default_money_combo_assignment()

<ScreenFour>:
    FloatLayout:
        Label:
            id: unassigned_amount_label
            text: 'Unassigned amount: $0'
            font_size: "80sp"
            pos_hint: {"x": 0.2, "top": 1.05}
            size_hint: 0.6, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Label:
            id: value_1_coin_label
            text: '$1 coin'
            font_size: "60sp"
            pos_hint: {"x": 0.5, "top": 0.5}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Button:
            id: value_1_coin_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.725, "top":0.425}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim1coin()   
            
        Button:
            id: value_1_coin_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.875, "top":0.425}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn1coin()   
            
        Label:
            id: value_1_coin_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.775, "top": 0.425}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_2_coin_label
            text: '$2 coin'
            font_size: "60sp"
            pos_hint: {"x": 0.5, "top": 0.65}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Button:
            id: value_2_coin_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.725, "top":0.575}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim2coin()   
            
        Button:
            id: value_2_coin_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.875, "top":0.575}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn2coin()   
            
        Label:
            id: value_2_coin_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.775, "top": 0.575}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_5_coin_label
            text: '$5 coin'
            font_size: "60sp"
            pos_hint: {"x": 0.5, "top": 0.8}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Button:
            id: value_5_coin_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.725, "top":0.725}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim5coin()   
            
        Button:
            id: value_5_coin_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.875, "top":0.725}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn5coin()   
            
        Label:
            id: value_5_coin_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.775, "top": 0.725}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_10_coin_label
            text: '$10 coin'
            font_size: "60sp"
            pos_hint: {"x": 0.5, "top": 0.95}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1  
            
        Button:
            id: value_10_coin_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.725, "top":0.875}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim10coin()   
            
        Button:
            id: value_10_coin_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.875, "top":0.875}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn10coin()   
            
        Label:
            id: value_10_coin_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.775, "top": 0.875}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_10_banknote_label
            text: '$10 banknote'
            font_size: "60sp"
            pos_hint: {"x": 0.05, "top": 0.2}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Button:
            id: value_10_banknote_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.125}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim10banknote()   
            
        Button:
            id: value_10_banknote_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.125}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn10banknote()   
            
        Label:
            id: value_10_banknote_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.325, "top": 0.125}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_20_banknote_label
            text: '$20 banknote'
            font_size: "60sp"
            pos_hint: {"x": 0.05, "top": 0.35}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Button:
            id: value_20_banknote_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.275}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim20banknote()   
            
        Button:
            id: value_20_banknote_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.275}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn20banknote()   
            
        Label:
            id: value_20_banknote_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.325, "top": 0.275}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_50_banknote_label
            text: '$50 banknote'
            font_size: "60sp"
            pos_hint: {"x": 0.05, "top": 0.5}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 1, 0, 0, 1
            
        Button:
            id: value_50_banknote_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.425}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim50banknote()   
            
        Button:
            id: value_50_banknote_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.425}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn50banknote()   
            
        Label:
            id: value_50_banknote_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.325, "top": 0.425}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_100_banknote_label
            text: '$100 banknote'
            font_size: "60sp"
            pos_hint: {"x": 0.05, "top": 0.65}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Button:
            id: value_100_banknote_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.575}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim100banknote()   
            
        Button:
            id: value_100_banknote_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.575}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn100banknote()   
            
        Label:
            id: value_100_banknote_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.325, "top": 0.575}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_500_banknote_label
            text: '$500 banknote'
            font_size: "60sp"
            pos_hint: {"x": 0.05, "top": 0.8}
            size_hint: 0.3, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Button:
            id: value_500_banknote_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.725}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim500banknote()   
            
        Button:
            id: value_500_banknote_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.725}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn500banknote()   
            
        Label:
            id: value_500_banknote_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.325, "top": 0.725}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_1000_banknote_label
            text: '$1000 banknote'
            font_size: "60sp"
            pos_hint: {"x": 0.05, "top": 0.95}
            size_hint: 0.3, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Button:
            id: value_1000_banknote_plus_button
            text: "+"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.875}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyClaim1000banknote()   
            
        Button:
            id: value_1000_banknote_minus_button
            text: "-"
            font_size: "40sp"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.875}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyReturn1000banknote()   
            
        Label:
            id: value_1000_banknote_output_label
            text: '0'
            font_size: "60sp"
            pos_hint: {"x": 0.325, "top": 0.875}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1     
            
        Button:
            id: output_desirable_combo_button
            text: "Confirm"
            font_size: "60sp"
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.8, "top":0.15}
            background_color : 0, 1, 1, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.transition.duration = 1
                root.manager.current = 'screen_five'
                app.output_desired_combo()
                

<ScreenFive>:
    BoxLayout:
        Button:
            text: "Thank you for using our service!"
            font_size: "60sp"
            background_color : 1, 0, 0, 1
            on_press:
                root.manager.transition.direction = 'left'
                root.manager.current = 'screen_one'
                app.moneyClear()
                


""")

class ScreenOne(Screen):
    pass

class ScreenTwo(Screen):
    pass

class ScreenThree(Screen):
    pass


class ScreenFour(Screen):
    pass


class ScreenFive(Screen):
    pass


# The ScreenManager controls moving between screens
screen_manager = ScreenManager()

# Add the screens to the manager and then supply a name that is used to switch screens
screen_manager.add_widget(ScreenOne(name="screen_one"))
screen_manager.add_widget(ScreenTwo(name="screen_two"))
screen_manager.add_widget(ScreenThree(name="screen_three"))
screen_manager.add_widget(ScreenFour(name="screen_four"))
screen_manager.add_widget(ScreenFive(name="screen_five"))

class MyApp(App):
    #Variable used in the application
    value_inputted = NumericProperty(0)
    value_1_coin_inputted = NumericProperty(0)
    value_1_coin_outputted = NumericProperty(0)
    value_2_coin_inputted = NumericProperty(0)
    value_2_coin_outputted = NumericProperty(0)
    value_5_coin_inputted = NumericProperty(0)
    value_5_coin_outputted = NumericProperty(0)
    value_10_coin_inputted = NumericProperty(0)
    value_10_coin_outputted = NumericProperty(0)
    value_10_banknote_inputted = NumericProperty(0)
    value_10_banknote_outputted = NumericProperty(0)
    value_20_banknote_inputted = NumericProperty(0)
    value_20_banknote_outputted = NumericProperty(0)
    value_50_banknote_inputted = NumericProperty(0)
    value_50_banknote_outputted = NumericProperty(0)
    value_100_banknote_inputted = NumericProperty(0)
    value_100_banknote_outputted = NumericProperty(0)
    value_500_banknote_inputted = NumericProperty(0)
    value_500_banknote_outputted = NumericProperty(0)
    value_1000_banknote_inputted = NumericProperty(0)
    value_1000_banknote_outputted = NumericProperty(0)

    def build(self):

        return screen_manager

    # Temporary sub-program for demonstrating user have inputted an $1 coin in the machine
    # Await for further hardware integration
    def moneyPlus1coin(self):
        self.value_inputted += 1
        self.value_1_coin_inputted += 1
        self.update_screen_two_label()

    # Sub-program for user have decided claiming $1 in unassigned amount as a $1 coin
    def moneyClaim1coin(self):
        self.value_inputted -= 1
        self.update_screen_four_label()
        self.value_1_coin_outputted += 1
        self.update_plus_minus_button_status()

    # Sub-program for user have decided returning a $1 coin in order to have extra $1 in unassigned amount
    def moneyReturn1coin(self):
        self.value_inputted += 1
        self.update_screen_four_label()
        self.value_1_coin_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus2coin(self):
        self.value_inputted += 2
        self.value_2_coin_inputted += 1
        self.update_screen_two_label()

    def moneyClaim2coin(self):
        self.value_inputted -= 2
        self.update_screen_four_label()
        self.value_2_coin_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn2coin(self):
        self.value_inputted += 2
        self.update_screen_four_label()
        self.value_2_coin_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus5coin(self):
        self.value_inputted += 5
        self.value_5_coin_inputted += 1
        self.update_screen_two_label()

    def moneyClaim5coin(self):
        self.value_inputted -= 5
        self.update_screen_four_label()
        self.value_5_coin_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn5coin(self):
        self.value_inputted += 5
        self.update_screen_four_label()
        self.value_5_coin_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus10coin(self):
        self.value_inputted += 10
        self.value_10_coin_inputted += 1
        self.update_screen_two_label()

    def moneyClaim10coin(self):
        self.value_inputted -= 10
        self.update_screen_four_label()
        self.value_10_coin_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn10coin(self):
        self.value_inputted += 10
        self.update_screen_four_label()
        self.value_10_coin_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus10banknote(self):
        self.value_inputted += 10
        self.value_10_banknote_inputted += 1
        self.update_screen_two_label()

    def moneyClaim10banknote(self):
        self.value_inputted -= 10
        self.update_screen_four_label()
        self.value_10_banknote_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn10banknote(self):
        self.value_inputted += 10
        self.update_screen_four_label()
        self.value_10_banknote_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus20banknote(self):
        self.value_inputted += 20
        self.value_20_banknote_inputted += 1
        self.update_screen_two_label()

    def moneyClaim20banknote(self):
        self.value_inputted -= 20
        self.update_screen_four_label()
        self.value_20_banknote_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn20banknote(self):
        self.value_inputted += 20
        self.update_screen_four_label()
        self.value_20_banknote_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus50banknote(self):
        self.value_inputted += 50
        self.value_50_banknote_inputted += 1
        self.update_screen_two_label()

    def moneyClaim50banknote(self):
        self.value_inputted -= 50
        self.update_screen_four_label()
        self.value_50_banknote_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn50banknote(self):
        self.value_inputted += 50
        self.update_screen_four_label()
        self.value_50_banknote_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus100banknote(self):
        self.value_inputted += 100
        self.value_100_banknote_inputted += 1
        self.update_screen_two_label()

    def moneyClaim100banknote(self):
        self.value_inputted -= 100
        self.update_screen_four_label()
        self.value_100_banknote_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn100banknote(self):
        self.value_inputted += 100
        self.update_screen_four_label()
        self.value_100_banknote_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus500banknote(self):
        self.value_inputted += 500
        self.value_500_banknote_inputted += 1
        self.update_screen_two_label()

    def moneyClaim500banknote(self):
        self.value_inputted -= 500
        self.update_screen_four_label()
        self.value_500_banknote_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn500banknote(self):
        self.value_inputted += 500
        self.update_screen_four_label()
        self.value_500_banknote_outputted -= 1
        self.update_plus_minus_button_status()

    def moneyPlus1000banknote(self):
        self.value_inputted += 1000
        self.value_1000_banknote_inputted += 1
        self.update_screen_two_label()

    def moneyClaim1000banknote(self):
        self.value_inputted -= 1000
        self.update_screen_four_label()
        self.value_1000_banknote_outputted += 1
        self.update_plus_minus_button_status()

    def moneyReturn1000banknote(self):
        self.value_inputted += 1000
        self.update_screen_four_label()
        self.value_1000_banknote_outputted -= 1
        self.update_plus_minus_button_status()

    #Disable or able the plus and minus buttons in screen four
    def update_plus_minus_button_status(self):
        for screen in self.root.children:
            if isinstance(screen, ScreenFour):
                screen.ids.value_1000_banknote_output_label.text = f'{self.value_1000_banknote_outputted}'
                if (self.value_inputted >= 1000):
                    screen.ids.value_1000_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_1000_banknote_plus_button.disabled = True
                if (self.value_1000_banknote_outputted > 0):
                    screen.ids.value_1000_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_1000_banknote_minus_button.disabled = True

                screen.ids.value_500_banknote_output_label.text = f'{self.value_500_banknote_outputted}'
                if (self.value_inputted >= 500):
                    screen.ids.value_500_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_500_banknote_plus_button.disabled = True
                if (self.value_500_banknote_outputted > 0):
                    screen.ids.value_500_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_500_banknote_minus_button.disabled = True

                screen.ids.value_100_banknote_output_label.text = f'{self.value_100_banknote_outputted}'
                if (self.value_inputted >= 100):
                    screen.ids.value_100_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_100_banknote_plus_button.disabled = True
                if (self.value_100_banknote_outputted > 0):
                    screen.ids.value_100_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_100_banknote_minus_button.disabled = True

                screen.ids.value_50_banknote_output_label.text = f'{self.value_50_banknote_outputted}'
                if (self.value_inputted >= 50):
                    screen.ids.value_50_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_50_banknote_plus_button.disabled = True
                if (self.value_50_banknote_outputted > 0):
                    screen.ids.value_50_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_50_banknote_minus_button.disabled = True

                screen.ids.value_20_banknote_output_label.text = f'{self.value_20_banknote_outputted}'
                if (self.value_inputted >= 20):
                    screen.ids.value_20_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_20_banknote_plus_button.disabled = True
                if (self.value_20_banknote_outputted > 0):
                    screen.ids.value_20_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_20_banknote_minus_button.disabled = True

                screen.ids.value_10_banknote_output_label.text = f'{self.value_10_banknote_outputted}'
                if (self.value_inputted >= 10):
                    screen.ids.value_10_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_10_banknote_plus_button.disabled = True
                if (self.value_10_banknote_outputted > 0):
                    screen.ids.value_10_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_10_banknote_minus_button.disabled = True

                screen.ids.value_10_coin_output_label.text = f'{self.value_10_coin_outputted}'
                if (self.value_inputted >= 10):
                    screen.ids.value_10_coin_plus_button.disabled = False
                else:
                    screen.ids.value_10_coin_plus_button.disabled = True
                if (self.value_10_coin_outputted > 0):
                    screen.ids.value_10_coin_minus_button.disabled = False
                else:
                    screen.ids.value_10_coin_minus_button.disabled = True

                screen.ids.value_5_coin_output_label.text = f'{self.value_5_coin_outputted}'
                if (self.value_inputted >= 5):
                    screen.ids.value_5_coin_plus_button.disabled = False
                else:
                    screen.ids.value_5_coin_plus_button.disabled = True
                if (self.value_5_coin_outputted > 0):
                    screen.ids.value_5_coin_minus_button.disabled = False
                else:
                    screen.ids.value_5_coin_minus_button.disabled = True

                screen.ids.value_2_coin_output_label.text = f'{self.value_2_coin_outputted}'
                if (self.value_inputted >= 2):
                    screen.ids.value_2_coin_plus_button.disabled = False
                else:
                    screen.ids.value_2_coin_plus_button.disabled = True
                if (self.value_2_coin_outputted > 0):
                    screen.ids.value_2_coin_minus_button.disabled = False
                else:
                    screen.ids.value_2_coin_minus_button.disabled = True

                screen.ids.value_1_coin_output_label.text = f'{self.value_1_coin_outputted}'
                if (self.value_inputted >= 1):
                    screen.ids.value_1_coin_plus_button.disabled = False
                else:
                    screen.ids.value_1_coin_plus_button.disabled = True
                if (self.value_1_coin_outputted > 0):
                    screen.ids.value_1_coin_minus_button.disabled = False
                else:
                    screen.ids.value_1_coin_minus_button.disabled = True

                if (self.value_inputted > 0):
                    screen.ids.output_desirable_combo_button.disabled = True
                else:
                    screen.ids.output_desirable_combo_button.disabled = False
            break

    #clear all temporary storage
    def moneyClear(self):
        self.value_inputted = 0
        self.value_1_coin_inputted = 0
        self.value_1_coin_outputted = 0
        self.value_2_coin_inputted = 0
        self.value_2_coin_outputted = 0
        self.value_5_coin_inputted = 0
        self.value_5_coin_outputted = 0
        self.value_10_coin_inputted = 0
        self.value_10_coin_outputted = 0
        self.value_10_banknote_inputted = 0
        self.value_10_banknote_outputted = 0
        self.value_20_banknote_inputted = 0
        self.value_20_banknote_outputted = 0
        self.value_50_banknote_inputted = 0
        self.value_50_banknote_outputted = 0
        self.value_100_banknote_inputted = 0
        self.value_100_banknote_outputted = 0
        self.value_500_banknote_inputted = 0
        self.value_500_banknote_outputted = 0
        self.value_1000_banknote_inputted = 0
        self.value_1000_banknote_outputted = 0
        self.update_screen_two_label()
        self.update_screen_three_label()
        self.update_screen_four_label()

    #sub-program for output the desired combo of money
    #Await for further hardware integration
    def output_desired_combo(self):
        pass

    # sub-program for output the original combo of money inputted
    # Await for further hardware integration
    def output_original_combo(self):
        pass

    # Update all widgets in screen two
    def update_screen_two_label(self):
        for screen in self.root.children:
            if isinstance(screen, ScreenTwo):
                screen.ids.currently_inputted_label.text = f'You have inputted: ${self.value_inputted}'
                break

    # Update all widgets in screen three
    def update_screen_three_label(self):
        for screen in self.root.children:
            if isinstance(screen, ScreenThree):
                screen.ids.total_money_label.text = f'Total Money: ${self.value_inputted}'
                screen.ids.value_1_coin_label.text = f'$1 coin inputted: {self.value_1_coin_inputted}'
                screen.ids.value_2_coin_label.text = f'$2 coin inputted: {self.value_2_coin_inputted}'
                screen.ids.value_5_coin_label.text = f'$5 coin inputted: {self.value_5_coin_inputted}'
                screen.ids.value_10_coin_label.text = f'$10 coin inputted: {self.value_10_coin_inputted}'
                screen.ids.value_10_banknote_label.text = f'$10 banknote inputted: {self.value_10_banknote_inputted}'
                screen.ids.value_20_banknote_label.text = f'$20 banknote inputted: {self.value_20_banknote_inputted}'
                screen.ids.value_50_banknote_label.text = f'$50 banknote inputted: {self.value_50_banknote_inputted}'
                screen.ids.value_100_banknote_label.text = f'$100 banknote inputted: {self.value_100_banknote_inputted}'
                screen.ids.value_500_banknote_label.text = f'$500 banknote inputted: {self.value_500_banknote_inputted}'
                screen.ids.value_1000_banknote_label.text = f'$1000 banknote inputted: {self.value_1000_banknote_inputted}'
                break
    #Update all widgets in screen four
    def update_screen_four_label(self):
        for screen in self.root.children:
            if isinstance(screen, ScreenFour):
                screen.ids.unassigned_amount_label.text = f'Unassigned amount: ${self.value_inputted}'
                self.update_plus_minus_button_status()
                break

    #Assign the money inputted based on from largest face value to lowest
    def default_money_combo_assignment(self):
        for screen in self.root.children:
            if isinstance(screen, ScreenFour):
                while (self.value_inputted >= 1000):
                    self.moneyClaim1000banknote()
                while (self.value_inputted >= 500):
                    self.moneyClaim500banknote()
                while (self.value_inputted >= 100):
                    self.moneyClaim100banknote()
                while (self.value_inputted >= 50):
                    self.moneyClaim50banknote()
                while (self.value_inputted >= 20):
                    self.moneyClaim20banknote()
                while (self.value_inputted >= 10):
                    self.moneyClaim10banknote()
                while (self.value_inputted >= 5):
                    self.moneyClaim5coin()
                while (self.value_inputted >= 2):
                    self.moneyClaim2coin()
                while (self.value_inputted >= 1):
                    self.moneyClaim1coin()
                break

# run the App
if __name__ == "__main__":
    MyApp().run()
