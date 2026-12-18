@echo off
rem Fixes code review findings for a story; used by the CodeMie workflow.
rem Usage: scripts\run-fix-review.cmd EPMCDMETST-12345
set KEY=%1
if "%KEY%"=="" (echo Usage: run-fix-review.cmd STORY-KEY & exit /b 1)
cd /d "%~dp0.."
set SSL_CERT_FILE=
set SSL_CERT_DIR=
del "%TEMP%\claude-fix-%KEY%.done" 2>nul
call codemie-claude.cmd -p "/fix-review %KEY%" --permission-mode acceptEdits > "%TEMP%\claude-fix-%KEY%.log" 2>&1
echo done > "%TEMP%\claude-fix-%KEY%.done"