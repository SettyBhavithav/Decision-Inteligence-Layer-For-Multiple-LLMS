@echo off
REM Runs the full DILS v2 collection until every call has succeeded (at most 6 passes),
REM then rebuilds the tables. Finished calls are cached, so each pass only redoes what is missing.
REM Each pass starts fresh Python, so code fixes made between passes are picked up.
cd /d "%~dp0"
for /L %%i in (1,1,6) do (
  echo ===== pass %%i started %date% %time% >> full_log.txt
  ..\.venv\Scripts\python.exe src\collect.py >> full_log.txt 2>&1
  if not errorlevel 1 goto done
  echo ===== pass %%i ended with failed calls or a crash, waiting 2 minutes >> full_log.txt
  timeout /t 120 /nobreak > nul
)
echo ===== stopped after 6 passes, some calls still failing >> full_log.txt
:done
..\.venv\Scripts\python.exe analysis\build_tables.py >> full_log.txt 2>&1
echo ===== ALL FINISHED %date% %time% >> full_log.txt
