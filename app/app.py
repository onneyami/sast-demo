 import subprocess

def run_command(cmd):
    subprocess.call(cmd, shell=True)

def get_user_input():
    user_input = input("Enter command: ")
    run_command(user_input)

if __name__ == "__main__":
    get_user_input()