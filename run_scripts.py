import subprocess

def run_script(script_name):
    try:
        subprocess.run(["python", script_name], check = True)
    except subprocess.CalledProcessError as e:
        print(f"Failed to run {script_name}: {e}")

def main():

    scripts = [
        "create_table.py",
        "generate_insert_statements.py",
        "execute_scripts.py"
    ]

    for script in scripts:
        
        run_script(script)

if __name__ == "__main__":
    main()