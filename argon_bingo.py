import tkinter  as tk
from tkinter import ttk
import random

PREPARED_NUMBER = [1, 8, 9, 14, 23, 28, 33, 34, 35, 43, 50, 62, 64, 72]
random.seed(0)
random.shuffle(PREPARED_NUMBER)
DELAY = 20
rest = list(range(1, 76))

click_count = 0
is_clicked = False
results_list = []
root = tk.Tk()
root.title('Bingo Machine')
ttk.Style().configure('TButton', font=('Meiryo', 40))
ttk.Style().configure('TLabel', font=('Consolas', 60))

frame_lot = ttk.Frame(root)
frame_lot.pack()

frame_history = ttk.Frame(root)
frame_history.pack()

def start_lot():
    shuffle()
    button_lot['text'] = '止める'
    button_lot['command'] = stop_lot

def stop_lot():
    global is_clicked
    is_clicked = True

shaping = lambda x: ' ' * (len(str(x)) == 1) + str(x)

def shuffle():
    global is_clicked, click_count, id
    if is_clicked == False:
        id = root.after(DELAY, shuffle)
        number['text'] = shaping(rest[random.randint(0, len(rest) - 1)])
    else:
        if click_count < len(PREPARED_NUMBER):
            r = PREPARED_NUMBER[click_count]
            number['text'] = shaping(r)
            rest.remove(r)
        else:
            r = rest[random.randint(0, len(rest) - 1)]
            number['text'] = shaping(r)
            rest.remove(r)
        click_count += 1
        history['text'] += '\n' * (click_count > 1 and click_count % 6 == 1) + number['text'] + ' ' * (click_count % 6 != 0)
        button_lot['text'] = '回す'
        button_lot['command'] = start_lot
        is_clicked = False

def reset():
    global rest, is_clicked, click_count
    root.after_cancel(id)
    rest = list(range(1, 76))
    number['text'] = '  '
    history['text'] = ''
    button_lot['text'] = '回す'
    button_lot['command'] = start_lot
    is_clicked = False
    click_count = 0

number = ttk.Label(frame_lot, text='  ', font=('Consolas', 160))
number.pack(side=tk.LEFT)

frame_button = ttk.Frame(frame_lot)
frame_button.pack(side=tk.LEFT)

button_lot = ttk.Button(frame_button, text='回す', command=start_lot)
button_lot.pack()

button_close = ttk.Button(frame_button, text='リセット', command=reset)
button_close.pack()

horizontal_line = ttk.Separator(orient='horizontal')
horizontal_line.pack()

history = ttk.Label(frame_history, text='')
history.pack()

root.mainloop()