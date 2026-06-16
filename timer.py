import PySimpleGUI as sg
import datetime

def get_time_str():
    now = datetime.datetime.now()
    return now.strftime("%H:%M:%S")

layout = [
    [sg.Text(get_time_str(), key="-output-", font=("Helvetica", 80))]
]

window = sg.Window("デジタル時計", layout)

while True:
    event, _ = window.read(timeout=1000)

    if event == sg.WINDOW_CLOSED:
        break

    window["-output-"].update(get_time_str())

window.close()
