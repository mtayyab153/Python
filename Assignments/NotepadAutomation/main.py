from RPA.Windows import Windows
from RPA.Desktop import Desktop

import time



library = Windows()



def automate_notepad():
    # open notepad
    library.windows_run("notepad.exe")

    # set window
    library.control_window("class:Notepad")

    # Input text
    library.send_keys(keys="This is a testing demo.")

    # save the file and close notepad
    library.click("name:Close")
    library.click("name:Save")
    time.sleep(2)
    library.send_keys(keys="D:\\my_file.txt")
    library.click("name:Save")

# test_do_some_calculations()
automate_notepad()