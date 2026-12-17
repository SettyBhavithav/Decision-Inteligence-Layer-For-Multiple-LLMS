@echo off
REM Heterogeneous extension: a different model reviews each worker model's answers.
REM Safe to run while run_until_done.bat is still running (own lower rate limit; throttled
REM reviewers wait until the main run has finished). Reviews are cached, so it can be restarted.
cd /d "%~dp0"
..\.venv\Scripts\python.exe src\collect_hetero.py >> hetero_log.txt 2>&1
echo ===== HETERO SCRIPT ENDED %date% %time% >> hetero_log.txt
