import random
import pynput
from pynput import keyboard
import requests
import time
import threading
from pynput import mouse

serverurl = "http://localhost:5050/"
stop = False

current_log = []
last_event_time = [time.time()]  

def record_event(event_type, data):
    now = time.time()
    delta = now - last_event_time[0]
    current_log.append([event_type, data, delta])
    last_event_time[0] = now

def on_move(x, y):
    print('Pointer moved to {0}'.format((x, y)))
    x = round(x, 2)
    y = round(y, 2)
    record_event('move', (x, y))
    if stop:
        return False

def on_click(x, y, button, pressed):
    print('{0} at {1}'.format('Pressed' if pressed else 'Released', (x, y)))
    x = round(x, 2)
    y = round(y, 2)
    record_event('click', ((x, y), 'Pressed' if pressed else 'Released'))

def on_press(key):    
    global stop
    print(f'Key pressed: {key}')
    if hasattr(key, 'char'):
        char = key.char
        if char is not None:
            record_event('press', char)
    else:
        record_event('press', str(key))

    if isinstance(key, keyboard.KeyCode) and key.char == '|':
        stop = True
        print("Stopping the recorder...")

        current_log.pop()
        for i in current_log:
            print(i)

        requests.post(serverurl + 'record', json={'recording': current_log})

        return False

def on_release(key):
    if not hasattr(key, 'char'):
        print(f'Special key released: {key}')
        record_event('release', str(key))

def recorder():
    global stop
    while not stop:
        time.sleep(1)

recorder_thread = threading.Thread(target=recorder)
recorder_thread.start()

mouse_listener = mouse.Listener(on_move=on_move, on_click=on_click)
keyboard_listener = keyboard.Listener(on_press=on_press, on_release=on_release)

mouse_listener.start()
keyboard_listener.start()

keyboard_listener.join()
mouse_listener.join()
recorder_thread.join()

