from RPA.Windows import Windows
from RPA.Desktop import Desktop

import time

library = Windows()

def test_do_some_calculations():
    library.windows_run("calc.exe")
    try:
        library.control_window("name:Calculator")
        library.click("id:clearButton")
        res=library.get_attribute("id:clearButton", "Name")
        print(f"Res {res}")
        library.send_keys(keys="96+4=")
        result = library.get_attribute("id:CalculatorResults", "Name")
        print(result)
        buttons = library.get_elements(
            'type:Group and name:"Number pad" > type:Button'
        )
        for button in buttons:
            print(button)
    finally:
        library.close_current_window()


def automate_notepad():
    # open notepad
    library.windows_run("notepad.exe")

    # set window
    library.control_window("class:Notepad")

    # Input text
    library.send_keys(keys="This is a testing demo.")

    # save the file
    library.click("name:Close")
    library.click("name:Save")
    time.sleep(2)
    library.send_keys(keys="D:\\my_file.txt")
    library.click("name:Save")

    # close notepad
    library.close_current_window()

# test_do_some_calculations()
automate_notepad()