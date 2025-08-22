import subprocess
import sys
import os

# Define a custom class to write to both a file and the console
class Tee(object):
    def __init__(self, filename, mode='w'):
        self.file = open(filename, mode)
        self.stdout = sys.stdout

    def write(self, data):
        self.file.write(data)
        self.stdout.write(data)

    def flush(self):
        self.file.flush()
        self.stdout.flush()

def get_command_output(command):
    """Executes a command and returns its output, or raises an error if not found."""
    try:
        output = subprocess.check_output(command, shell=True, text=True, stderr=subprocess.STDOUT)
        return output.strip()
    except subprocess.CalledProcessError as e:
        if "command not found" in e.output.lower() or "is not recognized" in e.output.lower():
            raise FileNotFoundError(f"Command '{command}' not found.")
        else:
            return e.output.strip()
    except FileNotFoundError:
        raise

def print_section_header(title):
    print(f"\n{'='*20}\n{title}\n{'='*20}")

def main():
    # Redirect all subsequent 'print' statements to both the console and a file
    # The output will be saved to 'developer_tools.txt' in the same directory.
    # The original 'sys.stdout' is restored when the script exits.
    output_filename = 'developer_tools.txt'
    sys.stdout = Tee(output_filename)

    print("Gathering a list of installed developer tools and runtimes...\n")

    # Node.js and npm
    print_section_header("Node.js and npm")
    try:
        print("Node.js version:", get_command_output("node --version"))
        print("npm version:", get_command_output("npm --version"))
    except FileNotFoundError as e:
        print(f"Error: {e}")

    # Angular CLI
    print_section_header("Angular CLI")
    try:
        print(get_command_output("ng version"))
    except FileNotFoundError as e:
        print(f"Error: {e}")

    # Python and packages
    print_section_header("Python and Pip Packages")
    try:
        print("Python version:", get_command_output("python --version"))
        print("\nInstalled packages:")
        print(get_command_output("pip freeze"))
    except FileNotFoundError as e:
        print(f"Error: {e}")

    # Microsoft Runtimes (.NET, etc.)
    print_section_header("Microsoft Runtimes (.NET)")
    try:
        print(get_command_output("dotnet --info"))
    except FileNotFoundError as e:
        print(f"Error: {e}")

    # Other common tools
    print_section_header("Other Common Tools")
    tools = ["git", "docker", "docker-compose"]
    for tool in tools:
        try:
            print(f"{tool} version: {get_command_output(f'{tool} --version')}")
        except FileNotFoundError:
            print(f"{tool} not found.")

    input("Output written to developer_tools.txt in this directory.\r\nPress Enter to exit...")

    # The original sys.stdout is automatically restored when the script finishes.

if __name__ == "__main__":
    main()