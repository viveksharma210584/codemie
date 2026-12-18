@echo off
rem Runs /implement for a story; used by the CodeMie workflow.
rem Usage: scripts\run-implement.cmd EPMCDMETST-12345
set KEY=%1
if "%KEY%"=="" (echo Usage: run-implement.cmd STORY-KEY & exit /b 1)
cd /d "%~dp0.."
del "%TEMP%\claude-%KEY%.done" 2>nul
call codemie-claude.cmd -p "/implement %KEY%" --permission-mode acceptEdits > "%TEMP%\claude-%KEY%.log" 2>&1
echo done > "%TEMP%\claude-%KEY%.done"