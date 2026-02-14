@echo off
REM Setup script for Mainagent deployment using AgentCore CLI (Windows)
REM This script configures the agent for deployment to AWS Bedrock AgentCore Runtime
REM
REM Usage: setup_main_agents.bat
REM

setlocal enabledelayedexpansion

echo =========================================
echo   Mainagent Setup for AgentCore Runtime
echo =========================================
echo.

REM Function to validate prerequisites
call :validate_prerequisites
if errorlevel 1 goto :error
echo.

REM Function to install AgentCore CLI
call :install_agentcore_cli
if errorlevel 1 goto :error
echo.

REM Function to configure agent
call :configure_agent
if errorlevel 1 goto :error
echo.

REM Function to output configuration
call :output_configuration
goto :end

:validate_prerequisites
    echo [INFO] Validating prerequisites...
    
    REM Check for AWS CLI
    where aws >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] AWS CLI is not installed
        echo   Install from: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html
        exit /b 1
    ) else (
        echo [OK] AWS CLI is installed
    )
    
    REM Check for uv
    where uv >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] uv package manager is not installed
        echo   Install from: https://docs.astral.sh/uv/getting-started/installation/
        exit /b 1
    ) else (
        echo [OK] uv is installed
    )
    
    REM Check AWS credentials
    aws sts get-caller-identity >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] AWS credentials are not configured or invalid
        echo   Run: aws configure
        exit /b 1
    ) else (
        echo [OK] AWS credentials are configured
    )
    
    echo [OK] All prerequisites validated
    exit /b 0

:install_agentcore_cli
    echo [INFO] Checking AgentCore CLI installation...
    
    REM Check if agentcore command exists via uvx
    uvx --from bedrock-agentcore-starter-toolkit agentcore --help >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] Failed to access AgentCore CLI
        exit /b 1
    ) else (
        echo [OK] AgentCore CLI is accessible
    )
    exit /b 0

:configure_agent
    echo [INFO] Configuring agent with AgentCore CLI...
    
    REM Run agentcore configure with appropriate parameters
    uvx --from bedrock-agentcore-starter-toolkit agentcore configure --entrypoint agents/mainagent/main_agent.py --deployment-type direct_code_deploy --runtime PYTHON_3_13 --non-interactive
    
    if errorlevel 1 (
        echo [ERROR] Agent configuration failed
        exit /b 1
    ) else (
        echo [OK] Agent configured successfully
    )
    exit /b 0

:output_configuration
    echo.
    echo [OK] Configuration complete!
    echo.
    echo [INFO] Next steps:
    echo.
    echo 1. Deploy your agent to AWS:
    echo    uvx --from bedrock-agentcore-starter-toolkit agentcore launch
    echo.
    echo 2. Test your agent locally (optional):
    echo    uvx --from bedrock-agentcore-starter-toolkit agentcore launch --local
    echo.
    echo 3. Invoke your deployed agent:
    echo    uvx --from bedrock-agentcore-starter-toolkit agentcore invoke "{\"message\": \"Hello\"}"
    echo.
    echo 4. Check agent status:
    echo    uvx --from bedrock-agentcore-starter-toolkit agentcore status
    echo.
    echo 5. View agent logs:
    echo    aws logs tail /aws/bedrock/agentcore/mainagent --follow
    echo.
    echo [INFO] For more information, see scripts\README.md
    exit /b 0

:error
    echo.
    echo [ERROR] Setup failed. Please check the error messages above.
    exit /b 1

:end
    endlocal
    exit /b 0
