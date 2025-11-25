import paramiko

# Create an SSH client
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

try:
    # Connect to the remote server
    ssh.connect('192.168.35.130', 22 , username='root', password='abc123')

    # Command to change the directory and list its contents
    change_directory_command = "cd /home/tayyab/Desktop/js && ls"

    # Execute the command
    stdin, stdout, stderr = ssh.exec_command(change_directory_command)

    # Read the output of the command
    output = stdout.read().decode().strip()

    # Print the output of the command
    print(output)
    print(type(output))

    # Open an SFTP session
    sftp_client = ssh.open_sftp()

    # Specify the path to the remote file you want to open
    remote_file_path = output

    # Open the remote file for reading
    remote_file = sftp_client.open(remote_file_path)

    try:
        # Process each line in the remote file with a try-except block
        for line in remote_file:
            try:
                # Process line (replace this with your logic)
                print(line.decode().strip())
            except Exception as line_error:
                print(f"Error processing a line in the remote file: {line_error}")

    except Exception as file_error:
        print(f"Error reading the remote file: {file_error}")

    finally:
        # Close the remote file
        remote_file.close()

    # Close the SFTP session
    sftp_client.close()

except Exception as ssh_error:
    print(f"Error connecting to the remote server: {ssh_error}")

finally:
    # Close the SSH connection
    ssh.close()
