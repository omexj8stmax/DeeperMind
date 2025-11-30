import argparse
import os
import subprocess
import sys

def run_application():
    """Runs the main poker application."""
    print("Starting the pokerbot...")
    # Assuming python3 is the interpreter to use.
    # The command needs to be run from the root of the project.
    python_executable = sys.executable or "python3"
    try:
        subprocess.run([python_executable, "poker/main.py"], check=True)
    except FileNotFoundError:
        print("Error: Could not find poker/main.py. Make sure you are in the project's root directory.")
    except subprocess.CalledProcessError as e:
        print(f"The application exited with an error: {e}")

def generate_license(user):
    """Generates a license key."""
    print(f"Generating license for {user}...")
    key_content = "VALID_LICENSE"
    file_name = f"license_{user}.key"
    with open(file_name, "w") as f:
        f.write(key_content)
    print(f"Successfully generated license file: {file_name}")
    print("To use this license, rename it to 'license.key' and place it in the application's directory.")

def build_application(platform):
    """Builds the application for the specified platform."""
    print(f"Building for {platform}...")
    if platform not in ["windows", "macos", "linux"]:
        print(f"Error: Invalid platform '{platform}'. Choose from 'windows', 'macos', 'linux'.")
        return

    # This is a simplified version of the build process.
    # In a real-world scenario, you would have more robust build scripts.
    print("1. Installing dependencies...")
    req_file = f"requirements_{platform.replace('windows', 'win').replace('macos', 'mac')}.txt"
    if not os.path.exists(req_file):
        print(f"Error: Requirement file not found: {req_file}")
        # Fallback to a generic requirements file if it exists
        if os.path.exists("requirements.txt"):
            req_file = "requirements.txt"
        else:
            print("No suitable requirements file found.")
            return

    subprocess.run([sys.executable, "-m", "pip", "install", "-r", req_file], check=True)

    print("2. Compiling with Cython...")
    subprocess.run([sys.executable, "setup.py", "build_ext", "--inplace"], check=True)

    print("3. Running PyInstaller...")
    # The spec file is in the poker directory
    # We need to run pyinstaller from within the poker directory
    # or specify the paths correctly.
    # For simplicity, we'll assume running from the root.
    spec_file = os.path.join("poker", "main.spec")
    subprocess.run([sys.executable, "-m", "PyInstaller", spec_file, "--distpath", f"dist/{platform}"], check=True)

    print(f"Build for {platform} completed. Output is in the 'dist/{platform}' directory.")


def main():
    parser = argparse.ArgumentParser(description="A tool to manage the pokerbot application.")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Run command
    run_parser = subparsers.add_parser("run", help="Run the poker application.")

    # License command
    license_parser = subparsers.add_parser("licenses:generate", help="Generate a license key.")
    license_parser.add_argument("--user", type=str, default="user", help="The username for the license.")

    # Build command
    build_parser = subparsers.add_parser("build", help="Build the application.")
    build_parser.add_argument("--platform", type=str, required=True, help="The platform to build for (windows, macos, linux).")


    args = parser.parse_args()

    if args.command == "run":
        run_application()
    elif args.command == "licenses:generate":
        generate_license(args.user)
    elif args.command == "build":
        build_application(args.platform)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
