#!/bin/bash
#
# Setup script for Mainagent deployment using AgentCore CLI
# This script configures the agent for deployment to AWS Bedrock AgentCore Runtime
#
# Usage: ./setup_main_agents.sh
#

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored messages
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to validate prerequisites
validate_prerequisites() {
    print_info "Validating prerequisites..."
    
    local all_valid=true
    
    # Check for AWS CLI
    if ! command_exists aws; then
        print_error "AWS CLI is not installed"
        echo "  Install from: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html"
        all_valid=false
    else
        print_success "AWS CLI is installed"
    fi
    
    # Check for uv
    if ! command_exists uv; then
        print_error "uv package manager is not installed"
        echo "  Install from: https://docs.astral.sh/uv/getting-started/installation/"
        all_valid=false
    else
        print_success "uv is installed"
    fi
    
    # Check AWS credentials
    if ! aws sts get-caller-identity >/dev/null 2>&1; then
        print_error "AWS credentials are not configured or invalid"
        echo "  Run: aws configure"
        all_valid=false
    else
        print_success "AWS credentials are configured"
    fi
    
    if [ "$all_valid" = false ]; then
        print_error "Prerequisites validation failed. Please install missing components."
        exit 1
    fi
    
    print_success "All prerequisites validated"
}

# Function to install AgentCore CLI
install_agentcore_cli() {
    print_info "Checking AgentCore CLI installation..."
    
    if ! command_exists agentcore; then
        print_info "Installing AgentCore CLI..."
        uvx bedrock-agentcore-starter-toolkit --help >/dev/null 2>&1
        
        if [ $? -eq 0 ]; then
            print_success "AgentCore CLI installed successfully"
        else
            print_error "Failed to install AgentCore CLI"
            exit 1
        fi
    else
        print_success "AgentCore CLI is already installed"
    fi
}

# Function to configure agent
configure_agent() {
    print_info "Configuring agent with AgentCore CLI..."
    
    # Run agentcore configure with appropriate parameters
    uvx bedrock-agentcore-starter-toolkit configure \
        --entrypoint agents/mainagent/main_agent.py \
        --deployment-type direct_code_deploy \
        --runtime PYTHON_3_13 \
        --non-interactive
    
    if [ $? -eq 0 ]; then
        print_success "Agent configured successfully"
    else
        print_error "Agent configuration failed"
        exit 1
    fi
}

# Function to output configuration
output_configuration() {
    echo ""
    print_success "Configuration complete!"
    echo ""
    print_info "Next steps:"
    echo ""
    echo "1. Deploy your agent to AWS:"
    echo "   uvx bedrock-agentcore-starter-toolkit launch"
    echo ""
    echo "2. Test your agent locally (optional):"
    echo "   uvx bedrock-agentcore-starter-toolkit launch --local"
    echo ""
    echo "3. Invoke your deployed agent:"
    echo "   uvx bedrock-agentcore-starter-toolkit invoke '{\"message\": \"Hello\"}'"
    echo ""
    echo "4. Check agent status:"
    echo "   uvx bedrock-agentcore-starter-toolkit status"
    echo ""
    echo "5. View agent logs:"
    echo "   aws logs tail /aws/bedrock/agentcore/mainagent --follow"
    echo ""
    print_info "For more information, see scripts/README.md"
}

# Main execution
main() {
    echo "========================================="
    echo "  Mainagent Setup for AgentCore Runtime"
    echo "========================================="
    echo ""
    
    validate_prerequisites
    echo ""
    
    install_agentcore_cli
    echo ""
    
    configure_agent
    echo ""
    
    output_configuration
}

# Run main function
main
