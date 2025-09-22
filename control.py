import random
import pynput
from pynput import keyboard
import requests
import time
import pyautogui

serverurl = "http://localhost:5050/"

keyboard_controller = pynput.keyboard.Controller()

while True:
    
    recording = requests.get(serverurl + 'getrecording').json()
    if recording['recording']:
        print("Starting playback of recorded events...")
        for event in recording['recording']:
            type_event, data, timey = event
            time.sleep(timey)
            
            if type_event == 'move':
                x, y = data
                pyautogui.moveTo(x, y)
                print(f"Mouse moved to {x}, {y} after {timey} seconds")
                
            elif type_event == 'click':
                position, action = data
                pyautogui.click(position)
            elif type_event == 'press':
                print(f"Key pressed: {data} after {timey} seconds")

                key_to_press = data
                if isinstance(data, str) and data.startswith('Key.'):
                    key_name = data.split('.', 1)[1]
                    try:
                        key_to_press = getattr(pynput.keyboard.Key, key_name)
                    except AttributeError:
                        # Special handling for 'cmd' key on macOS
                        if key_name in ('cmd', 'command'):
                            key_to_press = pynput.keyboard.Key.cmd
                        else:
                            key_to_press = data 
                elif hasattr(data, 'char'):
                    key_to_press = data.char
                keyboard_controller.press(key_to_press)
                print(f"Key pressed: {key_to_press} after {timey} seconds")

            elif type_event == 'release':
                
                key_to_release = data
                if isinstance(data, str) and data.startswith('Key.'):
                    key_name = data.split('.', 1)[1]
                    try:
                        key_to_release = getattr(pynput.keyboard.Key, key_name)
                    except AttributeError:
                        if key_name in ('cmd', 'command'):
                            key_to_release = pynput.keyboard.Key.cmd
                        else:
                            key_to_release = data
                elif hasattr(data, 'char'):
                    key_to_release = data.char
                keyboard_controller.release(key_to_release)
                print(f"Key released: {key_to_release} after {timey} seconds")
                pynput.keyboard.Controller().release(key_to_release)
                print(f"Key released: {key_to_release} after {timey} seconds")
                
        requests.post(serverurl + 'record', json={'text': '', 'time': ''})
    
    typing = requests.get(serverurl + 'type').json()
    if typing['text']:
        text = typing['text']
        times = typing['time']
        
        if times:
            time.sleep(float(times))
            
        if text:
            print(f"Typing: {text} at {times}")
            pynput.keyboard.Controller().type(text)
    
        requests.post(serverurl + 'forcetype', json={'text': '', 'time': ''})
    
    time.sleep(1)