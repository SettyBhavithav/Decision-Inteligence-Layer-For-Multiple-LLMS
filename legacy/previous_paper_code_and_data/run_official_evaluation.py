import os
import sys

# Wrapper script at the root of 'Datasets of previouspaper'
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from runners.run_all import execute_all

if __name__ == "__main__":
    execute_all()
