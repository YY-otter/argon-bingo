import tkinter as tk
from tkinter import ttk
import random
import configparser
import sys
import os

def get_config():
    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    setting_path = os.path.join(base_path, 'settings.ini')
    config_ini = configparser.ConfigParser()

    try:
        config_ini.read(setting_path, encoding='utf-8')
    except FileNotFoundError:
        print(f"Error: {setting_path} not found")
    
    return config_ini

def shape_number_display(num, length):
    return str(num).rjust(length, ' ')

class BingoApp:
    # const numbers
    PREPARED_NUMBERS = list(dict.fromkeys([1, 8, 9, 14, 23, 28, 33, 34, 35, 43, 50, 62, 64, 72])) # remove duplicates

    def __init__(self):
        # load config
        self.config_ini = get_config()

        self._create_window()

        self.remaining_numbers = []
        self.queued_numbers = []
        self.BINGO_MAX_NUMBER = self.config_ini.getint('Lottery', 'LotteryNum')
        self.HISTORY_COLS = self.config_ini.getint('History', 'HistoryCol')
        self.clicked_count = 0
        self.DELAY = self.config_ini.getint('Lottery', 'DelayMs')
        self.is_stopped = False
        self.after_id = None

        self.reset()

        # set queued_numbers
        if self.BINGO_MAX_NUMBER == 72:
            random.seed(0)
            self.queued_numbers = self.PREPARED_NUMBERS
            random.shuffle(self.queued_numbers)

    def _create_window(self):
        # setup main window
        self.root = tk.Tk()
        self.root.title('Bingo Machine')
        self.root.attributes('-fullscreen', self.config_ini.getboolean('Screen', 'Fullscreen'))
        self.root.geometry(f"{self.config_ini['Screen']['Width']}x{self.config_ini['Screen']['Height']}")

        # set style
        ttk.Style().configure('TButton', font=('Meiryo', 40))
        ttk.Style().configure('TLabel', font=('Consolas', 60))

        # higher frame
        self.frame_lot = ttk.Frame(self.root)
        self.frame_lot.pack(pady=20)

        # lower frame
        self.frame_history = ttk.Frame(self.root)
        self.frame_history.pack(pady=20)

        # lottery number
        self.number_label = ttk.Label(self.frame_lot, font=('Consolas', 160), width=3, anchor='center')
        self.number_label.pack(side=tk.LEFT, padx=20)

        # button frame
        self.frame_button = ttk.Frame(self.frame_lot)
        self.frame_button.pack(side=tk.LEFT, padx=20, anchor='center')

        # roll button
        self.lot_button = ttk.Button(self.frame_button, command=self.start_lottery)
        self.lot_button.pack(pady=10)

        # timer
        self.timer_label = ttk.Label(self.frame_button, font=('Consolas', 30), width=5, anchor='center')
        self.timer_label.pack()

        # reset button
        self.reset_button = ttk.Button(self.frame_button, command=self.reset)
        self.reset_button.pack(pady=10)

        # history numbers
        self.history_label = ttk.Label(self.frame_history, justify='left')
        self.history_label.pack()
    
    def reset(self):
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        
        self.remaining_numbers = list(range(1, self.BINGO_MAX_NUMBER + 1))
        self.is_stopped = False
        self.clicked_count = 0

        # reset UI
        self.number_label['text'] = ''

        self.lot_button['text'] = '回す'
        self.lot_button['command'] = self.start_lottery
        # self.lot_button.config(state=tk.NORMAL)

        self.timer_label['text'] = '00:00'

        self.reset_button['text'] = 'リセット'
        
        self.history_label['text'] = ''

    def start_lottery(self):
        self.is_stopped = False
        self.lot_button['text'] = '止める'
        self.lot_button['command'] = self.stop_lottery
        self.run_lottery_animation()

    def stop_lottery(self):
        self.is_stopped = True

    def run_lottery_animation(self):
        if self.is_stopped:
            # stop lottery
            final_number = 0
            if len(self.queued_numbers) > 0:
                final_number = self.queued_numbers.pop(0)
            else:
                """
                if not self.remaining_numbers:
                    self.number_label['text'] = "END"
                    self.lot_button.config(state=tk.DISABLED)
                    return
                """
                final_number = random.choice(self.remaining_numbers)
                
            self.remaining_numbers.remove(final_number)
            self.number_label['text'] = shape_number_display(final_number, 2)
            
            history_text = self.history_label['text']
            if self.clicked_count == 0:
                pass
            elif self.clicked_count % self.HISTORY_COLS == 0:
                history_text += '\n'
            else:
                history_text += ' '
            history_text += shape_number_display(final_number, 2)
            self.history_label['text'] = history_text

            self.clicked_count += 1

            self.lot_button['text'] = '回す'
            self.lot_button['command'] = self.start_lottery
            self.is_stopped = False

        else:
            """
            if not self.remaining_numbers:
                self.number_label['text'] = "END"
                self.lot_button.config(state=tk.DISABLED)
                return
            """
            random_num = random.choice(self.remaining_numbers)
            self.number_label['text'] = shape_number_display(random_num, 2)
            self.after_id = self.root.after(self.DELAY, self.run_lottery_animation)

    def run(self):
        self.root.mainloop()

if __name__ == '__main__':
    app = BingoApp()
    app.run()