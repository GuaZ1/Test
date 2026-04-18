@echo off
cls
echo ========================================
echo Apple Maturity Detection System
echo ========================================
echo.
echo 1. Start Main System
echo 2. Start Annotator Tool
echo 3. Train Model
echo 4. Install Dependencies
echo 5. Exit
echo.
set /p choice=Please select (1-5): 

if "%choice%"=="1" goto main
if "%choice%"=="2" goto annotator
if "%choice%"=="3" goto train
if "%choice%"=="4" goto install
if "%choice%"=="5" goto end

:main
echo Starting main system...
python main.py
pause
goto end

:annotator
echo Starting annotator tool...
python annotator.py
pause
goto end

:train
set /p annotation=Enter annotation file path: 
echo Training model...
python model_trainer.py --annotation %annotation%
pause
goto end

:install
echo Installing dependencies...
pip install -r requirements.txt
echo Installation complete!
pause
goto end

:end
