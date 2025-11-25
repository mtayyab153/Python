import paramiko


# Set the SSH parameters
hostname = '192.168.35.130'
port = 22  # default SSH port
username = 'root'
password = 'abc123'

# Create an SSH client
ssh = paramiko.SSHClient()

# Automatically add the server's host key (this is insecure, see the warning below)
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# Connect to the remote host
ssh.connect(hostname, port, username, password)

change_directory_command = "cd /home/tayyab/Desktop/js && ls"
file_path = change_directory_command.split('&&')
file_path = file_path[0].split()
file_path = file_path[-1]
print(file_path)
stdin, stdout, stderr = ssh.exec_command(change_directory_command)

output = stdout.read().decode().strip()

# Print the output of the command
print(output)
print(type(output))

sftp_client = ssh.open_sftp()
remote_file = sftp_client.open(f"{file_path}/{output}")
# print(remote_file)
try:
    for line in remote_file:
        # process line
        print(line)
except:
    print("Error reading file...")
finally:
    remote_file.close()
# Close the SSH connection
ssh.close()

# =====================================================

# cd output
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

# # Connect to the remote host using key-based authentication
# ssh.connect(hostname, port, username, password)

# # Command to list contents of the directory
# command = f'cd purging-script && ls'
# previous_command = command.split('&&')
# previous_command = previous_command[0].strip()
# print("p: ",previous_command)

# # Execute the command on the remote host
# stdin, stdout, stderr = ssh.exec_command(command)

# # Parse the output to get the directory name
# print("Command 1 Output Start: ")
# output = stdout.read().decode()
# print(output)
# print("Command 1 Output End: ")

# # Extract the directory name from the output
# directory_name = None
# for line in output.split('\n'):
#     if line.strip().endswith('testing'):
#         directory_name = line.split()[-1]

# # Change into the found directory
# if directory_name:
#     print("Dir: ", directory_name)
#     print(True)
#     cd_command = f"{previous_command}/{directory_name} && ls"
#     print(cd_command)
#     print("Command 2 Output Start: ")
#     stdin, stdout, stderr = ssh.exec_command(cd_command)
#     output2 = stdout.read().decode().strip()
#     print("Output 2: ",output2)
#     print("Command 2 Output End: ")
#     # if output2=="test.txt":
#     #     print("File reading!!!")
#     #     with open("test.txt", "r+") as file1:
#     #         # Reading from a file
#     #         print(file1.read())
#     # print(stderr)

# # Close the SSH connection
# ssh.close()
