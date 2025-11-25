# multiple commands
# import paramiko


# # Set the SSH parameters
# hostname = '192.168.4.182'
# port = 22  # default SSH port
# username = 'root'
# password = 'mm001'

# # Create an SSH client
# ssh = paramiko.SSHClient()

# # Automatically add the server's host key (this is insecure, see the warning below)
# ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# # Connect to the remote host
# ssh.connect(hostname, port, username, password)

# # Execute a command on the remote host
# # command = 'cd purging-script/'
# # stdin, stdout, stderr = ssh.exec_command(command)

# change_directory_command = "cd purging-script && ls -l"
# stdin, stdout, stderr = ssh.exec_command(change_directory_command)


# # Print the output of the command
# print(stdout.read().decode())
# print(type((stdout.read().decode())))

# # Close the SSH connection
# # ssh.close()



# terminal exp
# import paramiko


# # Set the SSH parameters
# hostname = '192.168.4.182'
# port = 22  # default SSH port
# username = 'root'
# password = 'mm001'

# # Create an SSH client
# ssh = paramiko.SSHClient()

# # Automatically add the server's host key (this is insecure, see the warning below)
# ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# # Connect to the remote host
# ssh.connect(hostname, port, username, password)

# # Execute a command on the remote host
# # command = 'cd purging-script/'
# # stdin, stdout, stderr = ssh.exec_command(command)

# while True:
#     change_directory_command = input("Enter command: ")
#     stdin, stdout, stderr = ssh.exec_command(change_directory_command)


#     # Print the output of the command
#     print(stdout.read().decode())
#     print(type((stdout.read().decode())))

# Close the SSH connection
# ssh.close()



# cd output
import paramiko

# Set the SSH parameters
hostname = '192.168.4.182'
port = 22  # default SSH port
username = 'root'
password = 'mm001'


# Create an SSH client
ssh = paramiko.SSHClient()

# Automatically add the server's host key (this is insecure, see the warning below)
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# Connect to the remote host using key-based authentication
ssh.connect(hostname, port, username, password)

# Command to list contents of the directory
command = f'cd purging-script && ls'
previous_command = command.split('&&')
previous_command = previous_command[0].strip()
print("p: ",previous_command)

# Execute the command on the remote host
stdin, stdout, stderr = ssh.exec_command(command)

# Parse the output to get the directory name
print("Command 1 Output Start: ")
output = stdout.read().decode()
print(output)
print("Command 1 Output End: ")

# Extract the directory name from the output
directory_name = None
for line in output.split('\n'):
    if line.strip().endswith('testing'):
        directory_name = line.split()[-1]

# Change into the found directory
if directory_name:
    print("Dir: ", directory_name)
    print(True)
    cd_command = f"{previous_command}/{directory_name} && ls"
    print(cd_command)
    print("Command 2 Output Start: ")
    stdin, stdout, stderr = ssh.exec_command(cd_command)
    output2 = stdout.read().decode().strip()
    print("Output 2: ",output2)
    print("Command 2 Output End: ")
    # if output2=="test.txt":
    #     print("File reading!!!")
    #     with open("test.txt", "r+") as file1:
    #         # Reading from a file
    #         print(file1.read())
    # print(stderr)

# Close the SSH connection
ssh.close()



# pilot code
# import paramiko


# # Set the SSH parameters
# hostname = '192.168.4.182'
# port = 22  # default SSH port
# username = 'root'
# password = 'mm001'

# # Create an SSH client
# ssh = paramiko.SSHClient()

# # Automatically add the server's host key (this is insecure, see the warning below)
# ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# # Connect to the remote host
# ssh.connect(hostname, port, username, password)

# # Execute a command on the remote host
# # command = 'cd purging-script/'
# # stdin, stdout, stderr = ssh.exec_command(command)

# change_directory_command = "cd purging-script/testing && pwd && ls -l"
# stdin, stdout, stderr = ssh.exec_command(change_directory_command)
# print(stdout.read().decode())
