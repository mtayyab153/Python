# import subprocess
# import sys

# HOST="192.168.4.182"
# # Ports are handled in ~/.ssh/config since we use OpenSSH
# COMMAND="uname -a"

# ssh = subprocess.Popen(["ssh", "%s" % HOST, COMMAND],
#                        shell=False,
#                        stdout=subprocess.PIPE,
#                        stderr=subprocess.PIPE)
# result = ssh.stdout.readlines()
# if result == []:
#     error = ssh.stderr.readlines()
#     print(sys.stderr, "ERROR: %s" % error)
# else:
#     print(result)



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

try:
    # Connect to the remote host using password authentication
    ssh.connect(hostname, port, username, password)

    # Command to list contents of the directory
    list_command = 'cd purging-script && ls'

    # Execute the list command on the remote host
    stdin, stdout, stderr = ssh.exec_command(list_command)

    # Print the output of the list command
    print("List Output:")
    print(stdout.read().decode())

    # Extract the directory name from the output
    directory_name = None
    for line in stdout.read().decode().split('\n'):
        if line.strip().endswith('testing'):
            directory_name = line.split()[-1]

    # Change into the found directory
    if directory_name:
        print("Found Directory:", directory_name)
        cd_command = f'cd purging-script/{directory_name} && pwd && ls -l'
        stdin, stdout, stderr = ssh.exec_command(cd_command)

        # Print the output of the cd command
        print("Change Directory Output:")
        print(stdout.read().decode())
        print("Errors (if any):")
        print(stderr.read().decode())

finally:
    # Close the SSH connection
    ssh.close()
