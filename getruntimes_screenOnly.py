import subprocess
import os

def get_command_output(command):
    """Executes a command and returns its output, or raises an error if not found."""
    try:
        # Use shell=True for simple commands; for more complex ones, use a list of arguments.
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
        # The output of "ng --version" is often multi-line, so we'll just print it directly.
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
        # "dotnet --info" is the most comprehensive command.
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

    # The script will pause here until the user presses the 'Enter' key
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()