import os
import subprocess
import sys

src = r"c:\Users\setty\OneDrive\Desktop\Final Year Project"
dst = r"c:\Users\setty\OneDrive\Desktop\DILS_Structured_Project"

def copy_with_robocopy(folder_name):
    src_folder = os.path.join(src, folder_name)
    dst_folder = os.path.join(dst, folder_name)
    if not os.path.exists(src_folder):
        print(f"Source folder not found: {src_folder}")
        return
    print(f"Starting copy of {folder_name} (using multi-threaded robocopy)...")
    cmd = ["robocopy", src_folder, dst_folder, "/E", "/MT:16", "/R:1", "/W:1", "/NFL", "/NDL", "/NJH", "/NJS"]
    result = subprocess.run(cmd, shell=True)
    # Robocopy exit codes 0-7 indicate success
    if result.returncode <= 7:
        print(f"Successfully copied {folder_name} (exit code: {result.returncode})")
    else:
        print(f"Robocopy error on {folder_name} (exit code: {result.returncode})")

if __name__ == "__main__":
    print("=== COPYING .git, .venv, AND .pytest_cache ===")
    copy_with_robocopy(".git")
    copy_with_robocopy(".pytest_cache")
    copy_with_robocopy(".venv")
    print("=== FINISHED COPYING ALL ENVIRONMENT AND SYSTEM FOLDERS ===")
