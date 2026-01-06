
import os
import random
import subprocess
from datetime import datetime, timedelta

def get_random_date(start_date, end_date):
    delta = end_date - start_date
    random_days = random.randrange(delta.days)
    random_seconds = random.randrange(86400) # seconds in a day
    return start_date + timedelta(days=random_days, seconds=random_seconds)

def run_command(command):
    try:
        subprocess.run(command, check=True, shell=True, text=True, capture_output=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running command '{command}': {e.stderr}")
        return False

def main():
    start_date = datetime(2025, 12, 19)
    end_date = datetime.now()
    
    # Get all untracked and modified files respecting .gitignore
    # We use 'git status --porcelain' to get a list of files
    try:
        # First ensure we have a git repo (we do, based on previous steps)
        # Get list of all files that are untracked or modified
        result = subprocess.run("git status --porcelain", shell=True, text=True, capture_output=True, check=True)
        lines = result.stdout.strip().split('\n')
        
        files_to_commit = []
        for line in lines:
            if not line:
                continue
            # status code is first 2 chars, usually '??' for untracked, ' M' for modified, etc.
            # file path starts from char 3
            file_path = line[3:].strip()
            # Handle quoted paths if any (git status sometimes quotes paths with spaces)
            if file_path.startswith('"') and file_path.endswith('"'):
                file_path = file_path[1:-1]
            
            # If it's a directory (untracked dir), we need to find files inside
            if os.path.isdir(file_path):
                for root, _, files in os.walk(file_path):
                    for file in files:
                        full_path = os.path.join(root, file)
                        # Make path relative to cwd for git add
                        rel_path = os.path.relpath(full_path, os.getcwd())
                        files_to_commit.append(rel_path)
            else:
                files_to_commit.append(file_path)
                
    except subprocess.CalledProcessError as e:
        print(f"Error getting file list: {e.stderr}")
        return

    print(f"Found {len(files_to_commit)} files to commit.")

    for file_path in files_to_commit:
        commit_date = get_random_date(start_date, end_date)
        formatted_date = commit_date.strftime("%Y-%m-%dT%H:%M:%S")
        
        print(f"Committing {file_path} on {formatted_date}...")
        
        # Git Add
        if not run_command(f'git add "{file_path}"'):
            continue
            
        # Git Commit
        # Determine a message based on file action would be complex, generic is fine as per request
        msg = f"Add {os.path.basename(file_path)}"
        
        # GIT_AUTHOR_DATE and GIT_COMMITTER_DATE environment variables are robust ways to set date
        env = os.environ.copy()
        env['GIT_AUTHOR_DATE'] = formatted_date
        env['GIT_COMMITTER_DATE'] = formatted_date
        
        try:
            subprocess.run(f'git commit -m "{msg}"', shell=True, check=True, env=env, text=True, capture_output=True)
        except subprocess.CalledProcessError as e:
             print(f"Error committing {file_path}: {e.stderr}")

if __name__ == "__main__":
    main()
