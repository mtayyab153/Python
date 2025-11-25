import wmi

def check_computer_status():
    c = wmi.WMI()
    for status in c.Win32_OperatingSystem():
        print(status.Status)
        return status.Status  # Returns the status of the OS (e.g., "Running")

status = check_computer_status()
if status == "OK":
    print("The computer is ON.")
else:
    print("The computer is OFF or in sleep mode.")