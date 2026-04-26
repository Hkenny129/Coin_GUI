import json
from stepper import run_coin_motors
from banknote_motor_output import dispense_banknotes
from coin_counter import CoinCounter 
from kivy.clock import Clock
from Colour_sensor import check_for_bill, latest_bill

from kivy.app import App
from kivy.config import Config
from kivy.properties import NumericProperty
from kivy.storage.jsonstore import JsonStore

Config.set('graphics', 'resizable', True)

# Builder is used when .kv file is to be used in .py file
from kivy.lang import Builder

# The screen manager is a widget to managing multiple screens for the application.
from kivy.uix.screenmanager import ScreenManager, Screen, CardTransition

#This is used for fullscreen
from kivy.core.window import Window
Window.fullscreen = 'auto'

#This is used for change background colour (R, G, B, A)
Window.clearcolor = (0, 0, 0, 0)

Builder.load_string("""
<CancleButton@Button>
    background_color: (0,0,0,0)                    
    canvas.before:
        Color:
            rgba: (0,0,0, 0.5)
        BoxShadow:
            pos: self.pos
            size: self.size
            offset: 25, -25
            spread_radius: 0,0
            border_radius: 48, 48, 48, 48
            blur_radius: 80 if self.state == "normal" else 50
    canvas.after:
        Color:
            rgba: (0, 0, 0, 1)
        Line:
            width: 1.5
            rounded_rectangle: (self.x, self.y, self.width, self.height, 48)
<RoundedButton@Button>
    background_color: (0,0,0,0)                    
    canvas.before:
        Color:
            rgba: (0,0,0, 0.5)
        BoxShadow:
            pos: self.pos
            size: self.size
            offset: 25, -25
            spread_radius: 0,0
            border_radius: 48, 48, 48, 48
            blur_radius: 80 if self.state == "normal" else 50
    canvas.after:
        Color:
            rgba: (0, 0, 0, 1)
        Line:
            width: 1.5
            rounded_rectangle: (self.x, self.y, self.width, self.height, 48)
<PlusminusButton@Button>
    background_color: (0,0,0,0)                    
    canvas.before:
        Color:
            rgba: (0,0,0, 0.5)
        BoxShadow:
            pos: self.pos
            size: self.size
            offset: 25, -25
            spread_radius: 0,0
            border_radius: 24, 24, 24, 24
            blur_radius: 80 if self.state == "normal" else 50
    canvas.after:
        Color:
            rgba: (0, 0, 0, 1)
        Line:
            width: 1
            rounded_rectangle: (self.x, self.y, self.width, self.height, 24)
<ScreenOne>:
    canvas.before:
        Color:
            rgba: 1, 1, 1, 0.5
        Rectangle:
            pos: self.pos
            size: self.size
            source: 'Background_Screen_1.jpeg'
    FloatLayout:
        Label:
            text: 'Coin-Banknote Twowards Conversion Machine'
            font_size: max(sp(40), self.width * 0.2)
            color: "white"
            bold: True
            outline_color: (0, 0, 0, 1) 
            outline_width: 5
            pos_hint: {"x":0.4, "top":0.9}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        RoundedButton:
            text: "Start exchange"
            font_size: max(sp(40), self.width * 0.075)
            color: "black"
            size_hint: 0.3, 0.3
            pos_hint: {"x":0.15, "top":0.6}
            canvas.before:
                Color:
                    rgba: (0.73, 0.86, 0.89, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                root.manager.transition.duration = 0.0001
                root.manager.current = 'screen_two'
                app.update_screen_two_label()
        RoundedButton:
            text: "Current machine storage"
            text_size: self.width, None
            halign: "center"
            valign: "middle"
            font_size: max(sp(40), self.width * 0.075)
            color: "black"
            size_hint: 0.3, 0.3
            pos_hint: {"x":0.55, "top":0.6}
            canvas.before:
                Color:
                    rgba: (0.73, 0.86, 0.89, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                root.manager.transition.duration = 0.0001
                root.manager.current = 'screen_zero'
                app.update_screen_zero_label()
<ScreenZero>:
    canvas.before:
        Color:
            rgba: 1, 1, 1, 0.5
        Rectangle:
            pos: self.pos
            size: self.size
            source: 'Background_Screen_1.jpeg'
    FloatLayout:
        Label:
            text: 'Current money stock'
            font_size: max(sp(60), self.width * 0.2)
            pos_hint: {"x": 0.4, "top": 0.9}
            size_hint: 0.2, 0.2
            outline_color: (0, 0, 0, 1) 
            outline_width: 5
            background_color: 0, 1, 1, 1
        Label:
            id: value_1_coin_label
            text: '$1 coin stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.8}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_2_coin_label
            text: '$2 coin stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.7}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_5_coin_label
            text: '$5 coin stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.6}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_10_coin_label
            text: '$10 coin stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.5}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_10_banknote_label
            text: '$10 banknote stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.4}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_20_banknote_label
            text: '$20 banknote stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.8}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_50_banknote_label
            text: '$50 banknote stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.7}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_100_banknote_label
            text: '$100 banknote stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.6}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_500_banknote_label
            text: '$500 banknote stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.5}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_1000_banknote_label
            text: '$1000 banknote stored: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.4}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        CancleButton:
            id: cancel_button
            text: "Cancel"
            font_size: max(sp(40), self.width * 0.075)
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.005, "top":0.15}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                root.manager.transition.duration = 0.0001
                root.manager.current = 'screen_one'   
                                
<Overlay@FloatLayout>:
    size_hint: 1, 1
    pos_hint: {'x': 0, 'y': 0}
    canvas.before:
        Color:
            rgba: 0, 0, 0, 0
        Rectangle:
            pos: self.pos
            size: self.size

    # centered dialog card
    BoxLayout:
        orientation: 'vertical'
        size_hint: None, None
        size_hint: 0.5, 0.5
        pos_hint: {'center_x': 0.5, 'center_y': 0.5}
        padding: dp(16)
        spacing: dp(12)
        canvas.before:
            Color:
                rgba: 1, 1, 1, 0.95
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [12,]

        Label:
            id: overlay_title
            text: 'Warning'
            size_hint_y: None
            height: self.texture_size[1]
            color: 0, 0, 0, 1
            bold: True
            halign: 'left'
            text_size: self.width, None
            font_size: max(sp(30), self.width * 0.07)
            
        Label:
            id: overlay_message
            text: 'We cannot identify the money you have inputted. Please try again.'
            color: 0, 0, 0, 1
            text_size: self.width, None
            font_size: max(sp(15), self.width * 0.035)

        BoxLayout:
            size_hint_y: None
            height: dp(44)
            spacing: dp(8)
            Button:
                text: 'OK'
                on_release: 
                    root.on_ok() 
                    app.update_screen_two_label()
                    app.update_screen_zero_label()


<ScreenTwo>:
    canvas.before:
        Color:
            rgba: 1, 1, 1, 0.5
        Rectangle:
            pos: self.pos
            size: self.size
            source: 'Background_Screen_1.jpeg'
    FloatLayout:
        Label:
            id:currently_inputted_label
            text: 'You have inputted: $0'
            font_size: max(sp(60), self.width * 0.2)
            pos_hint: {"x":0.4, "top":1.0}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1

        Button:
            text: "Money +20 banknote(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.8}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus20banknote()
        
        Button:
            text: "Money +50 banknote(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.7}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus50banknote()
        
        Button:
            text: "Money +100 banknote(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.6}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus100banknote()
        
        Button:
            text: "Money +500 banknote(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.5}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus500banknote()
        
        Button:
            text: "Money +1000 banknote(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.05, "top":0.4}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus1000banknote()

        Button:
            text: "Money +1 coin(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.8}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus1coin()
                
        Button:
            text: "Money +2 coin(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.7}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus2coin()
                
        Button:
            text: "Money +5 coin(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.6}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus5coin()
                
        Button:
            text: "Money +10 coin(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.5}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus10coin()
                
        Button:
            text: "Money +10 banknote(test only)"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.4}
            background_color : 1, 1, 0, 1
            on_press:
                app.moneyPlus10banknote()
                
        Button:
            text: "Unidentified money inputted"
            font_size: max(sp(15), self.width * 0.035)
            size_hint: 0.4, 0.075
            pos_hint: {"x":0.55, "top":0.3}
            background_color : 1, 1, 0, 1
            on_press: 
                root.show_overlay(no_dim=True)
                confirm_input_button.disabled = True
                cancel_button.disabled = True
                
        RoundedButton:
            id: confirm_input_button
            text: "Next"
            font_size: max(sp(40), self.width * 0.075)
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.7875, "top":0.15}
            canvas.before:
                Color:
                    rgba: (0.73, 0.86, 0.89, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                root.manager.transition.duration = 0.0001
                root.manager.current = 'screen_three'
                app.update_screen_three_label()
                
        CancleButton:
            id: cancel_button
            text: "Cancel"
            font_size: max(sp(40), self.width * 0.075)
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.005, "top":0.15}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                root.manager.transition.duration = 0.0001
                app.output_original_combo()
                app.moneyClear()
                root.manager.current = 'screen_one'

<ScreenThree>:
    canvas.before:
        Color:
            rgba: 1, 1, 1, 0.5
        Rectangle:
            pos: self.pos
            size: self.size
            source: 'Background_Screen_1.jpeg'
    FloatLayout:
        Label:
            id: total_money_label
            text: 'Total Money: $0'
            font_size: max(sp(40), self.width * 0.075)
            outline_color: (0, 0, 0, 1) 
            outline_width: 5
            pos_hint: {"x": 0.4, "top": 0.9}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_1_coin_label
            text: '$1 coin inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.8}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_2_coin_label
            text: '$2 coin inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.7}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_5_coin_label
            text: '$5 coin inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.6}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_10_coin_label
            text: '$10 coin inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.5}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_10_banknote_label
            text: '$10 banknote inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.2, "top": 0.4}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_20_banknote_label
            text: '$20 banknote inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.8}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_50_banknote_label
            text: '$50 banknote inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.7}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_100_banknote_label
            text: '$100 banknote inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.6}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_500_banknote_label
            text: '$500 banknote inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.5}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        Label:
            id: value_1000_banknote_label
            text: '$1000 banknote inputted: 0'
            font_size: max(sp(40), self.width * 0.075)
            pos_hint: {"x": 0.6, "top": 0.4}
            size_hint: 0.2, 0.2
            background_color: 0, 1, 1, 1
        RoundedButton:
            text: "Next"
            font_size: max(sp(40), self.width * 0.075)
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.7875, "top":0.15}
            canvas.before:
                Color:
                    rgba: (0.73, 0.86, 0.89, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                root.manager.transition.duration = 0.0001
                root.manager.current = 'screen_four'
                app.update_screen_four_label()
                app.optimal_money_combo_assignment()

<ScreenFour>:
    canvas.before:
        Color:
            rgba: 1, 1, 1, 0.5
        Rectangle:
            pos: self.pos
            size: self.size
            source: 'Background_Screen_1.jpeg'
    FloatLayout:
        Label:
            id: unassigned_amount_label
            text: 'Unassigned amount: $0'
            font_size: max(sp(20), self.width * 0.05)
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            pos_hint: {"x": 0.2, "top": 1.05}   
            size_hint: 0.6, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Label:
            id: value_1_coin_label
            text: '$1 coin'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.5, "top": 0.5}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
                    
        Image:
            source:'hkd_coin_1.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.5, "top":0.5}
            
        PlusminusButton:
            id: value_1_coin_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.725, "top":0.425}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim1coin()   
            
        PlusminusButton:
            id: value_1_coin_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.875, "top":0.425}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn1coin()   
                
        PlusminusButton:
            id: value_1_times_10_coin_plus_button
            text: "+10"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.65, "top":0.425}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim1times10coin()   
            
        PlusminusButton:
            id: value_1_times_10_coin_minus_button
            text: "-10"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.95, "top":0.425}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn1times10coin() 
            
        Label:
            id: value_1_coin_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.775, "top": 0.425}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_2_coin_label
            text: '$2 coin'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.5, "top": 0.65}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
                    
        Image:
            source:'hkd_coin_2.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.5, "top":0.65}
            keep_ratio: True 
            
        PlusminusButton:
            id: value_2_coin_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.725, "top":0.575}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim2coin()   
            
        PlusminusButton:
            id: value_2_coin_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.875, "top":0.575}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn2coin()   
                
        PlusminusButton:
            id: value_2_times_10_coin_plus_button
            text: "+10"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.65, "top":0.575}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim2times10coin()   
            
        PlusminusButton:
            id: value_2_times_10_coin_minus_button
            text: "-10"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.95, "top":0.575}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn2times10coin() 
            
        Label:
            id: value_2_coin_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.775, "top": 0.575}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_5_coin_label
            text: '$5 coin'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.5, "top": 0.8}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
                    
        Image:
            source:'hkd_coin_5.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.5, "top":0.8}
            keep_ratio: True 
            
        PlusminusButton:
            id: value_5_coin_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.725, "top":0.725}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim5coin()   
            
        PlusminusButton:
            id: value_5_coin_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.875, "top":0.725}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn5coin()   
        PlusminusButton:
            id: value_5_times_10_coin_plus_button
            text: "+10"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.65, "top":0.725}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim5times10coin()   
            
        PlusminusButton:
            id: value_5_times_10_coin_minus_button
            text: "-10"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.95, "top":0.725}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn5times10coin() 
            
        Label:
            id: value_5_coin_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.775, "top": 0.725}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_10_coin_label
            text: '$10 coin'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.5, "top": 0.95}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1  
                    
        Image:
            source:'hkd_coin_10.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.5, "top":0.95}
            keep_ratio: True 
            
        PlusminusButton:
            id: value_10_coin_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.725, "top":0.875}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim10coin()   
            
        PlusminusButton:
            id: value_10_coin_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.875, "top":0.875}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn10coin()
                
        PlusminusButton:
            id: value_10_times_10_coin_plus_button
            text: "+10"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.65, "top":0.875}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim10times10coin()   
            
        PlusminusButton:
            id: value_10_times_10_coin_minus_button
            text: "-10"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.95, "top":0.875}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn10times10coin()   
            
        Label:
            id: value_10_coin_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.775, "top": 0.875}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_10_banknote_label
            text: '$10 banknote'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.05, "top": 0.2}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
            
        Image:
            source:'hkd_note_10.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.05, "top":0.2}
            keep_ratio: True    
        
        PlusminusButton:
            id: value_10_banknote_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.125}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim10banknote()   
            
        PlusminusButton:
            id: value_10_banknote_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.125}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn10banknote()   
            
        Label:
            id: value_10_banknote_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.325, "top": 0.125}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_20_banknote_label
            text: '$20 banknote'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.05, "top": 0.35}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
                    
        Image:
            source:'hkd_note_20.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.05, "top":0.35}
            keep_ratio: True
            
        PlusminusButton:
            id: value_20_banknote_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.275}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim20banknote()   
            
        PlusminusButton:
            id: value_20_banknote_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.275}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn20banknote()   
            
        Label:
            id: value_20_banknote_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.325, "top": 0.275}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_50_banknote_label
            text: '$50 banknote'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.05, "top": 0.5}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 1, 0, 0, 1
                    
        Image:
            source:'hkd_note_50.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.05, "top":0.5}
            keep_ratio: True
            
        PlusminusButton:
            id: value_50_banknote_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.425}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim50banknote()   
            
        PlusminusButton:
            id: value_50_banknote_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.425}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn50banknote()   
            
        Label:
            id: value_50_banknote_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.325, "top": 0.425}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_100_banknote_label
            text: '$100 banknote'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.05, "top": 0.65}
            size_hint: 0.2, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1
                    
        Image:
            source:'hkd_note_100.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.05, "top":0.65}
            keep_ratio: True
            
        PlusminusButton:
            id: value_100_banknote_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.575}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim100banknote()   
            
        PlusminusButton:
            id: value_100_banknote_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.575}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn100banknote()   
            
        Label:
            id: value_100_banknote_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.325, "top": 0.575}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_500_banknote_label
            text: '$500 banknote'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.05, "top": 0.8}
            size_hint: 0.3, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1

        Image:
            source:'hkd_note_500.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.05, "top":0.8}
            keep_ratio: True
            
        PlusminusButton:
            id: value_500_banknote_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.725}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim500banknote()   
            
        PlusminusButton:
            id: value_500_banknote_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.725}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn500banknote()   
            
        Label:
            id: value_500_banknote_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.325, "top": 0.725}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1 
            
        Label:
            id: value_1000_banknote_label
            text: '$1000 banknote'
            font_size: max(sp(15), self.width * 0.035)
            pos_hint: {"x": 0.05, "top": 0.95}
            size_hint: 0.3, 0.2
            text_size: self.size
            halign: "left"
            valign: "middle"
            background_color: 0, 1, 1, 1 
        
        Image:
            source:'hkd_note_1000.png'
            size_hint: 0.2,0.2
            pos_hint: {"x":0.05, "top":0.95}
            keep_ratio: True 
            
        PlusminusButton:
            id: value_1000_banknote_plus_button
            text: "+1"
            font_size: max(sp(20), self.width * 0.5)
            color: "black"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.275, "top":0.875}
            canvas.before:
                Color:
                    rgba: (0.63, 0.90, 0.61, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyClaim1000banknote()   
            
        PlusminusButton:
            id: value_1000_banknote_minus_button
            text: "-1"
            font_size: max(sp(20), self.width * 0.5)
            color: "black"
            size_hint: 0.05, 0.1
            pos_hint: {"x":0.425, "top":0.875}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [24,]
            on_press:
                app.moneyReturn1000banknote()   
            
        Label:
            id: value_1000_banknote_output_label
            text: '0'
            font_size: max(sp(10), self.width * 0.25)
            pos_hint: {"x": 0.325, "top": 0.875}
            size_hint: 0.1, 0.1
            text_size: self.size
            halign: "center"
            valign: "middle"
            background_color: 0, 1, 1, 1     
            
        RoundedButton:
            id: reset_desirable_combo_button
            text: "Clear"
            font_size: max(sp(10), self.width * 0.1)
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.7875, "top":0.30}
            canvas.before:
                Color:
                    rgba: (0.76, 0.27, 0.27, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                app.reset_money_combo_assignment()
                    
        RoundedButton:
            id: output_desirable_combo_button
            text: "Confirm"
            font_size: max(sp(10), self.width * 0.1)
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.7875, "top":0.15}
            canvas.before:
                Color:
                    rgba: (0.73, 0.86, 0.89, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                root.manager.transition.duration = 0.0001
                root.manager.current = 'screen_five'
                app.output_desired_combo()
                
        RoundedButton:
            id: auto_set_desirable_combo_button
            text: "Banknote first"
            font_size: max(sp(10), self.width * 0.1)
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.5375, "top":0.15}
            canvas.before:
                Color:
                    rgba: (1, 0.93, 0.56, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                app.default_money_combo_assignment()

        RoundedButton:
            id: auto_set_coin_first_combo_button
            text: "Coin first"
            outline_color: (0, 0, 0, 1) 
            outline_width: 2
            font_size: max(sp(10), self.width * 0.1)
            size_hint: 0.2, 0.1
            pos_hint: {"x":0.5375, "top":0.30}
            canvas.before:
                Color:
                    rgba: (1, 0.62, 0.18, 1)
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [48,]
            on_press:
                app.coin_first_money_combo_assignment()             

<ScreenFive>:
    canvas.before:
        Rectangle: 
            pos: self.pos
            size: self.size
            source: 'Background_Screen_1.jpeg'
    BoxLayout:
        Button:
            text: "Thank you for using our service!"
            color: "black"
            font_size: max(sp(30), self.width * 0.07)
            background_normal: 'Background_Screen_1.jpeg'
            on_press:
                root.manager.transition.duration = 0
                root.manager.current = 'screen_one'
                app.moneyClear()


""")

class ScreenZero(Screen):
    pass

class ScreenOne(Screen):
    pass

class ScreenTwo(Screen):
    def show_overlay(self, no_dim=False):
        overlay = Builder.template('Overlay') if False else None
        from kivy.factory import Factory
        Overlay = Factory.Overlay
        overlay = Overlay()
        if no_dim:
                overlay.canvas.before.children[0].rgba = (0, 0, 0, 0)  # Color instruction is first in canvas.before
        def on_ok(*args):
            if overlay.parent:
                self.remove_widget(overlay)
            # example: navigate to another screen
            if self.manager:
                self.manager.current = 'screen_two'
                self.ids.confirm_input_button.disabled = False
                self.ids.cancel_button.disabled = False
        overlay.on_ok = on_ok
        self.add_widget(overlay)



class ScreenThree(Screen):
    pass


class ScreenFour(Screen):
    pass


class ScreenFive(Screen):
    pass


# The ScreenManager controls moving between screens
screen_manager = ScreenManager()
screen_manager.transition = CardTransition()

# Add the screens to the manager and then supply a name that is used to switch screens
screen_manager.add_widget(ScreenOne(name="screen_one"))
screen_manager.add_widget(ScreenZero(name="screen_zero"))
screen_manager.add_widget(ScreenTwo(name="screen_two"))
screen_manager.add_widget(ScreenThree(name="screen_three"))
screen_manager.add_widget(ScreenFour(name="screen_four"))
screen_manager.add_widget(ScreenFive(name="screen_five"))

class MyApp(App):
    #Variable used in the application
    value_inputted = NumericProperty(0)
    value_stored = NumericProperty(0)
    value_1_coin_inputted = NumericProperty(0)
    value_1_coin_outputted = NumericProperty(0)
    value_1_coin_stored = NumericProperty(0)
    value_2_coin_inputted = NumericProperty(0)
    value_2_coin_outputted = NumericProperty(0)
    value_2_coin_stored = NumericProperty(0)
    value_5_coin_inputted = NumericProperty(0)
    value_5_coin_outputted = NumericProperty(0)
    value_5_coin_stored = NumericProperty(0)
    value_10_coin_inputted = NumericProperty(0)
    value_10_coin_outputted = NumericProperty(0)
    value_10_coin_stored = NumericProperty(0)
    value_10_banknote_inputted = NumericProperty(0)
    value_10_banknote_outputted = NumericProperty(0)
    value_10_banknote_stored = NumericProperty(0)
    value_20_banknote_inputted = NumericProperty(0)
    value_20_banknote_outputted = NumericProperty(0)
    value_20_banknote_stored = NumericProperty(0)
    value_50_banknote_inputted = NumericProperty(0)
    value_50_banknote_outputted = NumericProperty(0)
    value_50_banknote_stored = NumericProperty(0)
    value_100_banknote_inputted = NumericProperty(0)
    value_100_banknote_outputted = NumericProperty(0)
    value_100_banknote_stored = NumericProperty(0)
    value_500_banknote_inputted = NumericProperty(0)
    value_500_banknote_outputted = NumericProperty(0)
    value_500_banknote_stored = NumericProperty(0)
    value_1000_banknote_inputted = NumericProperty(0)
    value_1000_banknote_outputted = NumericProperty(0)
    value_1000_banknote_stored = NumericProperty(0)
    coin_counter = None

    def on_start(self): 
        #Start sensors when app launches
        self.coin_counter = CoinCounter() 
        self.coin_counter.start() 
        Clock.schedule_interval(self.update_screen_two_by_sensor, 0.1)

    def on_stop(self): 
        #Clean up sensors when app closes
        if self.coin_counter: 
            self.coin_counter.stop()

    def update_screen_two_by_sensor(self, dt): 
        #Live update ScreenTwo with sensor counts
        if not self.coin_counter: 
            return 
             
        counts = self.coin_counter.get_counts() 

        # Update coins parts
        if self.value_1_coin_inputted < counts.get('coins_1', 0):
            self.moneyPlus1coin()
        if self.value_2_coin_inputted < counts.get('coins_2', 0):
            self.moneyPlus2coin()
        if self.value_5_coin_inputted < counts.get('coins_5', 0):
            self.moneyPlus5coin()
        if self.value_10_coin_inputted < counts.get('coins_10', 0): 
            self.moneyPlus10coin()
        check_for_bill()
        detected_bill =  latest_bill()
            # Update banknote parts
        if detected_bill == "10":
            self.moneyPlus10banknote()
        if detected_bill == "20":
            self.moneyPlus20banknote()
        if detected_bill == "50":
            self.moneyPlus50banknote()
        if detected_bill == "100":
            self.moneyPlus100banknote()
        if detected_bill == "200":
            self.moneyPlus200banknote()
        if detected_bill == "500":
            self.moneyPlus500banknote()
        if detected_bill == "1000":
            self.moneyPlus1000banknote()
         
        # Trigger label updates 
        self.update_screen_two_label() 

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

    # Sub-program for user have decided claiming $10 in unassigned amount as 10 $1 coin
    def moneyClaim1times10coin(self):
        self.value_inputted -= 10
        self.update_screen_four_label()
        self.value_1_coin_outputted += 10
        self.update_plus_minus_button_status()

    # Sub-program for user have decided returning 10 $1 coin in order to have extra $10 in unassigned amount
    def moneyReturn1times10coin(self):
        self.value_inputted += 10
        self.update_screen_four_label()
        self.value_1_coin_outputted -= 10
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

    def moneyClaim2times10coin(self):
        self.value_inputted -= 20
        self.update_screen_four_label()
        self.value_2_coin_outputted += 10
        self.update_plus_minus_button_status()

    def moneyReturn2times10coin(self):
        self.value_inputted += 20
        self.update_screen_four_label()
        self.value_2_coin_outputted -= 10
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

    def moneyClaim5times10coin(self):
        self.value_inputted -= 50
        self.update_screen_four_label()
        self.value_5_coin_outputted += 10
        self.update_plus_minus_button_status()

    def moneyReturn5times10coin(self):
        self.value_inputted += 50
        self.update_screen_four_label()
        self.value_5_coin_outputted -= 10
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

    def moneyClaim10times10coin(self):
        self.value_inputted -= 100
        self.update_screen_four_label()
        self.value_10_coin_outputted += 10
        self.update_plus_minus_button_status()

    def moneyReturn10times10coin(self):
        self.value_inputted += 100
        self.update_screen_four_label()
        self.value_10_coin_outputted -= 10
        self.update_plus_minus_button_status()

    def moneyPlus10banknote(self):
        self.value_stored >= (self.value_inputted + 1)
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
        self.value_stored >= (self.value_inputted + 20)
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
        self.value_stored >= (self.value_inputted + 50)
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
        self.value_stored >= (self.value_inputted + 100)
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
        self.value_stored >= (self.value_inputted + 500)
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
        self.value_stored >= (self.value_inputted + 1000)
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
                if (self.value_inputted >= 1000) and (self.value_1000_banknote_stored > self.value_1000_banknote_outputted):
                    screen.ids.value_1000_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_1000_banknote_plus_button.disabled = True
                if (self.value_1000_banknote_outputted > 0):
                    screen.ids.value_1000_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_1000_banknote_minus_button.disabled = True

                screen.ids.value_500_banknote_output_label.text = f'{self.value_500_banknote_outputted}'
                if (self.value_inputted >= 500) and (self.value_500_banknote_stored > self.value_500_banknote_outputted):
                    screen.ids.value_500_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_500_banknote_plus_button.disabled = True
                if (self.value_500_banknote_outputted > 0):
                    screen.ids.value_500_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_500_banknote_minus_button.disabled = True

                screen.ids.value_100_banknote_output_label.text = f'{self.value_100_banknote_outputted}'
                if (self.value_inputted >= 100) and (self.value_100_banknote_stored > self.value_100_banknote_outputted):
                    screen.ids.value_100_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_100_banknote_plus_button.disabled = True
                if (self.value_100_banknote_outputted > 0):
                    screen.ids.value_100_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_100_banknote_minus_button.disabled = True

                screen.ids.value_50_banknote_output_label.text = f'{self.value_50_banknote_outputted}'
                if (self.value_inputted >= 50) and (self.value_50_banknote_stored > self.value_50_banknote_outputted):
                    screen.ids.value_50_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_50_banknote_plus_button.disabled = True
                if (self.value_50_banknote_outputted > 0):
                    screen.ids.value_50_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_50_banknote_minus_button.disabled = True

                screen.ids.value_20_banknote_output_label.text = f'{self.value_20_banknote_outputted}'
                if (self.value_inputted >= 20) and (self.value_20_banknote_stored > self.value_20_banknote_outputted):
                    screen.ids.value_20_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_20_banknote_plus_button.disabled = True
                if (self.value_20_banknote_outputted > 0):
                    screen.ids.value_20_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_20_banknote_minus_button.disabled = True

                screen.ids.value_10_banknote_output_label.text = f'{self.value_10_banknote_outputted}'
                if (self.value_inputted >= 10) and (self.value_10_banknote_stored > self.value_10_banknote_outputted):
                    screen.ids.value_10_banknote_plus_button.disabled = False
                else:
                    screen.ids.value_10_banknote_plus_button.disabled = True
                if (self.value_10_banknote_outputted > 0):
                    screen.ids.value_10_banknote_minus_button.disabled = False
                else:
                    screen.ids.value_10_banknote_minus_button.disabled = True

                screen.ids.value_10_coin_output_label.text = f'{self.value_10_coin_outputted}'
                if (self.value_inputted >= 10) and (self.value_10_coin_stored > self.value_10_coin_outputted):
                    screen.ids.value_10_coin_plus_button.disabled = False
                else:
                    screen.ids.value_10_coin_plus_button.disabled = True
                if (self.value_10_coin_outputted > 0):
                    screen.ids.value_10_coin_minus_button.disabled = False
                else:
                    screen.ids.value_10_coin_minus_button.disabled = True
                if (self.value_inputted >= 100) and (self.value_10_coin_stored > (self.value_10_coin_outputted + 9)):
                    screen.ids.value_10_times_10_coin_plus_button.disabled = False
                else:
                    screen.ids.value_10_times_10_coin_plus_button.disabled = True
                if (self.value_10_coin_outputted >= 10):
                    screen.ids.value_10_times_10_coin_minus_button.disabled = False
                else:
                    screen.ids.value_10_times_10_coin_minus_button.disabled = True

                screen.ids.value_5_coin_output_label.text = f'{self.value_5_coin_outputted}'
                if (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                    screen.ids.value_5_coin_plus_button.disabled = False
                else:
                    screen.ids.value_5_coin_plus_button.disabled = True
                if (self.value_5_coin_outputted > 0):
                    screen.ids.value_5_coin_minus_button.disabled = False
                else:
                    screen.ids.value_5_coin_minus_button.disabled = True
                if (self.value_inputted >= 50) and (self.value_5_coin_stored > (self.value_5_coin_outputted + 9)):
                    screen.ids.value_5_times_10_coin_plus_button.disabled = False
                else:
                    screen.ids.value_5_times_10_coin_plus_button.disabled = True
                if (self.value_5_coin_outputted >= 10):
                    screen.ids.value_5_times_10_coin_minus_button.disabled = False
                else:
                    screen.ids.value_5_times_10_coin_minus_button.disabled = True
                screen.ids.value_2_coin_output_label.text = f'{self.value_2_coin_outputted}'
                if (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                    screen.ids.value_2_coin_plus_button.disabled = False
                else:
                    screen.ids.value_2_coin_plus_button.disabled = True
                if (self.value_2_coin_outputted > 0):
                    screen.ids.value_2_coin_minus_button.disabled = False
                else:
                    screen.ids.value_2_coin_minus_button.disabled = True
                if (self.value_inputted >= 20) and (self.value_2_coin_stored > (self.value_2_coin_outputted + 9)):
                    screen.ids.value_2_times_10_coin_plus_button.disabled = False
                else:
                    screen.ids.value_2_times_10_coin_plus_button.disabled = True
                if (self.value_2_coin_outputted >= 10):
                    screen.ids.value_2_times_10_coin_minus_button.disabled = False
                else:
                    screen.ids.value_2_times_10_coin_minus_button.disabled = True

                screen.ids.value_1_coin_output_label.text = f'{self.value_1_coin_outputted}'
                if (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                    screen.ids.value_1_coin_plus_button.disabled = False
                else:
                    screen.ids.value_1_coin_plus_button.disabled = True
                if (self.value_1_coin_outputted > 0):
                    screen.ids.value_1_coin_minus_button.disabled = False
                else:
                    screen.ids.value_1_coin_minus_button.disabled = True
                if (self.value_inputted >= 10) and (self.value_1_coin_stored > (self.value_1_coin_outputted + 9)):
                    screen.ids.value_1_times_10_coin_plus_button.disabled = False
                else:
                    screen.ids.value_1_times_10_coin_plus_button.disabled = True
                if (self.value_1_coin_outputted >= 10):
                    screen.ids.value_1_times_10_coin_minus_button.disabled = False
                else:
                    screen.ids.value_1_times_10_coin_minus_button.disabled = True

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
        self.coin_counter.reset()

    #sub-program for output the desired combo of money
    #Await for further hardware integration
    def output_desired_combo(self):
        dispense_banknotes(self.value_10_banknote_outputted,self.value_20_banknote_outputted,self.value_50_banknote_outputted,self.value_100_banknote_outputted,self.value_500_banknote_outputted,self.value_1000_banknote_outputted)
        run_coin_motors(self.value_10_coin_outputted, self.value_1_coin_outputted,self.value_5_coin_outputted,self.value_2_coin_outputted)
        with open('money_storage.json', 'r') as json_file:
            data = json.load(json_file)
        self.value_1_coin_stored = self.value_1_coin_stored - self.value_1_coin_outputted
        self.value_2_coin_stored = self.value_2_coin_stored - self.value_2_coin_outputted
        self.value_5_coin_stored = self.value_5_coin_stored - self.value_5_coin_outputted
        self.value_10_coin_stored = self.value_10_coin_stored - self.value_10_coin_outputted
        self.value_10_banknote_stored = self.value_10_banknote_stored - self.value_10_banknote_outputted
        self.value_20_banknote_stored = self.value_20_banknote_stored - self.value_20_banknote_outputted
        self.value_50_banknote_stored = self.value_50_banknote_stored - self.value_50_banknote_outputted
        self.value_100_banknote_stored = self.value_100_banknote_stored - self.value_100_banknote_outputted
        self.value_500_banknote_stored = self.value_500_banknote_stored - self.value_500_banknote_outputted
        self.value_1000_banknote_stored = self.value_1000_banknote_stored - self.value_1000_banknote_outputted
        data['coins_1'] = self.value_1_coin_stored
        data['coins_2'] = self.value_2_coin_stored
        data['coins_5'] = self.value_5_coin_stored
        data['coins_10'] = self.value_10_coin_stored
        data['notes_10'] = self.value_10_banknote_stored
        data['notes_20'] = self.value_20_banknote_stored
        data['notes_50'] = self.value_50_banknote_stored
        data['notes_100'] = self.value_100_banknote_stored
        data['notes_500'] = self.value_500_banknote_stored
        data['notes_1000'] = self.value_1000_banknote_stored
        with open('money_storage.json', 'w') as json_file:
            json.dump(data, json_file, indent=4)
    

    # sub-program for output the original combo of money inputted
    # Await for further hardware integration
    def output_original_combo(self):
        dispense_banknotes(self.value_10_banknote_inputted,self.value_20_banknote_inputted,self.value_50_banknote_inputted,self.value_100_banknote_inputted,self.value_500_banknote_inputted,self.value_1000_banknote_inputted)
        run_coin_motors(self.value_10_coin_inputted, self.value_1_coin_inputted,self.value_5_coin_inputted,self.value_2_coin_inputted)

    # Update all widgets in screen zero
    def update_screen_zero_label(self):
        storage = JsonStore('money_storage.json')
        self.value_1_coin_stored = storage.get('coins_1')
        self.value_2_coin_stored = storage.get('coins_2')
        self.value_5_coin_stored = storage.get('coins_5')
        self.value_10_coin_stored = storage.get('coins_10')
        self.value_10_banknote_stored = storage.get('notes_10')
        self.value_20_banknote_stored = storage.get('notes_20')
        self.value_50_banknote_stored = storage.get('notes_50')
        self.value_100_banknote_stored = storage.get('notes_100')
        self.value_500_banknote_stored = storage.get('notes_500')
        self.value_1000_banknote_stored = storage.get("notes_1000")
        for screen in self.root.children:
            if isinstance(screen, ScreenZero):
                screen.ids.value_1_coin_label.text = f'$1 coin stored: {self.value_1_coin_stored}'
                screen.ids.value_2_coin_label.text = f'$2 coin stored: {self.value_2_coin_stored}'
                screen.ids.value_5_coin_label.text = f'$5 coin stored: {self.value_5_coin_stored}'
                screen.ids.value_10_coin_label.text = f'$10 coin stored: {self.value_10_coin_stored}'
                screen.ids.value_10_banknote_label.text = f'$10 banknote stored: {self.value_10_banknote_stored}'
                screen.ids.value_20_banknote_label.text = f'$20 banknote stored: {self.value_20_banknote_stored}'
                screen.ids.value_50_banknote_label.text = f'$50 banknote stored: {self.value_50_banknote_stored}'
                screen.ids.value_100_banknote_label.text = f'$100 banknote stored: {self.value_100_banknote_stored}'
                screen.ids.value_500_banknote_label.text = f'$500 banknote stored: {self.value_500_banknote_stored}'
                screen.ids.value_1000_banknote_label.text = f'$1000 banknote stored: {self.value_1000_banknote_stored}'
                break

    # Update all widgets in screen two
    def update_screen_two_label(self):
        self.value_stored = self.value_1_coin_stored + self.value_2_coin_stored * 2 + self.value_5_coin_stored * 5 + (self.value_10_coin_stored + self.value_10_banknote_stored) * 10 + self.value_20_banknote_stored * 20 + self.value_50_banknote_stored * 50 + self.value_100_banknote_stored * 100 + self.value_500_banknote_stored * 500 + self.value_1000_banknote_stored * 1000
        for screen in self.root.children:
            if isinstance(screen, ScreenTwo):
                screen.ids.currently_inputted_label.text = f'You have inputted: ${self.value_inputted}'
                if (self.value_inputted > 0):
                    screen.ids.confirm_input_button.disabled = False
                else:
                    screen.ids.confirm_input_button.disabled = True
                break

    # Update all widgets in screen three
    def update_screen_three_label(self):
        print(self.value_10_banknote_stored)
        self.value_1_coin_stored = self.value_1_coin_stored + self.value_1_coin_inputted
        self.value_2_coin_stored = self.value_2_coin_stored + self.value_2_coin_inputted
        self.value_5_coin_stored = self.value_5_coin_stored + self.value_5_coin_inputted
        self.value_10_coin_stored = self.value_10_coin_stored + self.value_10_coin_inputted
        self.value_10_banknote_stored = self.value_10_banknote_stored + self.value_10_banknote_inputted
        print(self.value_10_banknote_stored)
        self.value_20_banknote_stored = self.value_20_banknote_stored + self.value_20_banknote_inputted
        self.value_50_banknote_stored = self.value_50_banknote_stored + self.value_50_banknote_inputted
        self.value_100_banknote_stored = self.value_100_banknote_stored + self.value_100_banknote_inputted
        self.value_500_banknote_stored = self.value_500_banknote_stored + self.value_500_banknote_inputted
        self.value_1000_banknote_stored = self.value_1000_banknote_stored + self.value_1000_banknote_inputted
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
                self.reset_money_combo_assignment()
                while (self.value_inputted >= 1000) and (self.value_1000_banknote_stored > self.value_1000_banknote_outputted):
                    self.moneyClaim1000banknote()
                while (self.value_inputted >= 500) and (self.value_500_banknote_stored > self.value_500_banknote_outputted):
                    self.moneyClaim500banknote()
                while (self.value_inputted >= 100) and (self.value_100_banknote_stored > self.value_100_banknote_outputted):
                    self.moneyClaim100banknote()
                while (self.value_inputted >= 50) and (self.value_50_banknote_stored > self.value_50_banknote_outputted):
                    self.moneyClaim50banknote()
                while (self.value_inputted >= 20) and (self.value_20_banknote_stored > self.value_20_banknote_outputted):
                    self.moneyClaim20banknote()
                while (self.value_inputted >= 10) and (self.value_10_banknote_stored > self.value_10_banknote_outputted):
                    self.moneyClaim10banknote()
                while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                    self.moneyClaim5coin()
                while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                    self.moneyClaim2coin()
                while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                    self.moneyClaim1coin()
                break
    
    #avoid output exact same output
    def optimal_money_combo_assignment(self):
        for screen in self.root.children:
            if isinstance(screen, ScreenFour):
                self.reset_money_combo_assignment()
                if (self.value_1000_banknote_inputted != 0):
                    while (self.value_inputted >= 500) and (self.value_500_banknote_stored > self.value_500_banknote_outputted):
                        self.moneyClaim500banknote()
                    while (self.value_inputted >= 100) and (self.value_100_banknote_stored > self.value_100_banknote_outputted):
                        self.moneyClaim100banknote()
                    while (self.value_inputted >= 50) and (self.value_50_banknote_stored > self.value_50_banknote_outputted):
                        self.moneyClaim50banknote()
                    while (self.value_inputted >= 20) and (self.value_20_banknote_stored > self.value_20_banknote_outputted):
                        self.moneyClaim20banknote()
                    while (self.value_inputted >= 10) and (self.value_10_banknote_stored > self.value_10_banknote_outputted):
                        self.moneyClaim10banknote()
                    while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                        self.moneyClaim5coin()
                    while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                        self.moneyClaim2coin()
                    while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                        self.moneyClaim1coin()
                elif (self.value_500_banknote_inputted != 0):
                    while (self.value_inputted >= 1000) and (self.value_1000_banknote_stored > self.value_1000_banknote_outputted):
                        self.moneyClaim1000banknote()
                    while (self.value_inputted >= 100) and (self.value_100_banknote_stored > self.value_100_banknote_outputted):
                        self.moneyClaim100banknote()
                    while (self.value_inputted >= 50) and (self.value_50_banknote_stored > self.value_50_banknote_outputted):
                        self.moneyClaim50banknote()
                    while (self.value_inputted >= 20) and (self.value_20_banknote_stored > self.value_20_banknote_outputted):
                        self.moneyClaim20banknote()
                    while (self.value_inputted >= 10) and (self.value_10_banknote_stored > self.value_10_banknote_outputted):
                        self.moneyClaim10banknote()
                    while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                        self.moneyClaim5coin()
                    while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                        self.moneyClaim2coin()
                    while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                        self.moneyClaim1coin()
                elif (self.value_100_banknote_inputted != 0):
                    while (self.value_inputted >= 1000) and (self.value_1000_banknote_stored > self.value_1000_banknote_outputted):
                        self.moneyClaim1000banknote()
                    while (self.value_inputted >= 500) and (self.value_500_banknote_stored > self.value_500_banknote_outputted):
                        self.moneyClaim500banknote()
                    while (self.value_inputted >= 50) and (self.value_50_banknote_stored > self.value_50_banknote_outputted):
                        self.moneyClaim50banknote()
                    while (self.value_inputted >= 20) and (self.value_20_banknote_stored > self.value_20_banknote_outputted):
                        self.moneyClaim20banknote()
                    while (self.value_inputted >= 10) and (self.value_10_banknote_stored > self.value_10_banknote_outputted):
                        self.moneyClaim10banknote()
                    while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                        self.moneyClaim5coin()
                    while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                        self.moneyClaim2coin()
                    while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                        self.moneyClaim1coin()
                elif (self.value_50_banknote_inputted != 0):
                    while (self.value_inputted >= 1000) and (self.value_1000_banknote_stored > self.value_1000_banknote_outputted):
                        self.moneyClaim1000banknote()
                    while (self.value_inputted >= 500) and (self.value_500_banknote_stored > self.value_500_banknote_outputted):
                        self.moneyClaim500banknote()
                    while (self.value_inputted >= 100) and (self.value_100_banknote_stored > self.value_100_banknote_outputted):
                        self.moneyClaim100banknote()
                    while (self.value_inputted >= 20) and (self.value_20_banknote_stored > self.value_20_banknote_outputted):
                        self.moneyClaim20banknote()
                    while (self.value_inputted >= 10) and (self.value_10_banknote_stored > self.value_10_banknote_outputted):
                        self.moneyClaim10banknote()
                    while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                        self.moneyClaim5coin()
                    while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                        self.moneyClaim2coin()
                    while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                        self.moneyClaim1coin()
                elif (self.value_20_banknote_inputted != 0):
                    while (self.value_inputted >= 1000) and (self.value_1000_banknote_stored > self.value_1000_banknote_outputted):
                        self.moneyClaim1000banknote()
                    while (self.value_inputted >= 500) and (self.value_500_banknote_stored > self.value_500_banknote_outputted):
                        self.moneyClaim500banknote()
                    while (self.value_inputted >= 100) and (self.value_100_banknote_stored > self.value_100_banknote_outputted):
                        self.moneyClaim100banknote()
                    while (self.value_inputted >= 50) and (self.value_50_banknote_stored > self.value_50_banknote_outputted):
                        self.moneyClaim50banknote()
                    while (self.value_inputted >= 10) and (self.value_10_banknote_stored > self.value_10_banknote_outputted):
                        self.moneyClaim10banknote()
                    while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                        self.moneyClaim5coin()
                    while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                        self.moneyClaim2coin()
                    while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                        self.moneyClaim1coin()
                elif (self.value_10_banknote_inputted != 0):
                    while (self.value_inputted >= 1000) and (self.value_1000_banknote_stored > self.value_1000_banknote_outputted):
                        self.moneyClaim1000banknote()
                    while (self.value_inputted >= 500) and (self.value_500_banknote_stored > self.value_500_banknote_outputted):
                        self.moneyClaim500banknote()
                    while (self.value_inputted >= 100) and (self.value_100_banknote_stored > self.value_100_banknote_outputted):
                        self.moneyClaim100banknote()
                    while (self.value_inputted >= 50) and (self.value_50_banknote_stored > self.value_50_banknote_outputted):
                        self.moneyClaim50banknote()
                    while (self.value_inputted >= 20) and (self.value_20_banknote_stored > self.value_20_banknote_outputted):
                        self.moneyClaim20banknote()
                    while (self.value_inputted >= 10) and (self.value_10_coin_stored > self.value_10_coin_outputted):
                        self.moneyClaim10coin()
                    while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                        self.moneyClaim5coin()
                    while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                        self.moneyClaim2coin()
                    while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                        self.moneyClaim1coin()
                else:
                    while (self.value_inputted >= 10) and (self.value_10_banknote_stored > self.value_10_banknote_outputted):
                        self.moneyClaim10banknote()
                    while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                        self.moneyClaim5coin()
                    while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                        self.moneyClaim2coin()
                    while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                        self.moneyClaim1coin()
                break
                
    #coin first output
    def coin_first_money_combo_assignment(self):
        for screen in self.root.children:
            if isinstance(screen, ScreenFour):
                self.reset_money_combo_assignment()
                while (self.value_inputted >= 10) and (self.value_10_coin_stored > self.value_10_coin_outputted):
                    self.moneyClaim10coin()
                while (self.value_inputted >= 5) and (self.value_5_coin_stored > self.value_5_coin_outputted):
                    self.moneyClaim5coin()
                while (self.value_inputted >= 2) and (self.value_2_coin_stored > self.value_2_coin_outputted):
                    self.moneyClaim2coin()
                while (self.value_inputted >= 1) and (self.value_1_coin_stored > self.value_1_coin_outputted):
                    self.moneyClaim1coin()
                break
    
    #clear all output selection
    def reset_money_combo_assignment(self):
        for screen in self.root.children:
            if isinstance(screen, ScreenFour):
                while (self.value_1000_banknote_outputted > 0):
                    self.moneyReturn1000banknote()
                while (self.value_500_banknote_outputted > 0):
                    self.moneyReturn500banknote()
                while (self.value_100_banknote_outputted > 0):
                    self.moneyReturn100banknote()
                while (self.value_50_banknote_outputted > 0):
                    self.moneyReturn50banknote()
                while (self.value_20_banknote_outputted > 0):
                    self.moneyReturn20banknote()
                while (self.value_10_banknote_outputted > 0):
                    self.moneyReturn10banknote()
                while (self.value_10_coin_outputted > 0):
                    self.moneyReturn10coin()
                while (self.value_2_coin_outputted > 0):
                    self.moneyReturn2coin()
                while (self.value_5_coin_outputted > 0):
                    self.moneyReturn5coin()
                while (self.value_1_coin_outputted > 0):
                    self.moneyReturn1coin()
                break

# run the App
if __name__ == "__main__":
    MyApp().run()
