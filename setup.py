#!/usr/bin/env python3
"""
Setup script for Gatekeeper AI Assistant
Handles initial system setup and configuration
"""

import os
import sys
import shutil
from pathlib import Path


def create_directory_structure():
    """Create necessary directories"""
    directories = [
        'user_profiles',
        'data/knowledge_base',
        'logs',
        'backups',
        'cache',
        'resources',
        'config'
    ]
    
    print("📁 Creating directory structure...")
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"   ✓ {directory}")


def copy_example_files():
    """Copy example configuration files"""
    print("\n📋 Setting up configuration files...")
    
    # Copy .env.example to .env if it doesn't exist
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            shutil.copy('.env.example', '.env')
            print("   ✓ Created .env from .env.example")
        else:
            print("   ⚠️  .env.example not found")
    else:
        print("   ✓ .env already exists")


def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    
    if sys.version_info < (3, 8):
        print("   ❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    else:
        print(f"   ✓ Python {sys.version.split()[0]} is compatible")
        return True


def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    try:
        import subprocess
        result = subprocess.run([
            sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("   ✓ Dependencies installed successfully")
            return True
        else:
            print(f"   ❌ Failed to install dependencies: {result.stderr}")
            return False
    except Exception as e:
        print(f"   ❌ Error installing dependencies: {e}")
        return False


def create_initial_knowledge_base():
    """Create initial knowledge base entries"""
    print("\n🧠 Initializing knowledge base...")
    
    try:
        # Import here to avoid circular imports during setup
        sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
        from src.knowledge_base.knowledge_manager import KnowledgeBase
        
        kb = KnowledgeBase()
        # Knowledge base will auto-populate on first initialization
        print("   ✓ Knowledge base initialized with core content")
        return True
    except Exception as e:
        print(f"   ❌ Error initializing knowledge base: {e}")
        return False


def create_sample_user_profile():
    """Create a sample user profile"""
    print("\n👤 Creating sample user profile...")
    
    try:
        sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
        from src.user_management.user_profile import UserProfile
        
        # Create sample profile
        profile = UserProfile("sample_user")
        profile.personal_info['name'] = "Sample User"
        profile.personal_info['learning_style'] = "visual"
        
        # Add sample goals
        profile.add_goal(
            "Learn Python Programming",
            "Master Python for web development and automation",
            "coding",
            priority=1
        )
        
        profile.save_profile("user_profiles/sample_user_profile.json")
        print("   ✓ Sample user profile created")
        return True
    except Exception as e:
        print(f"   ❌ Error creating sample profile: {e}")
        return False


def run_initial_test():
    """Run a basic test to ensure system works"""
    print("\n🧪 Running initial system test...")
    
    try:
        # Test imports
        sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
        
        from src.agents.gatekeeper import GatekeeperAgent
        from src.subagents.coding_mentor import CodingMentorAgent
        from src.core.communication_protocol import CommunicationHub
        
        # Create test instances
        gatekeeper = GatekeeperAgent()
        coding_mentor = CodingMentorAgent()
        hub = CommunicationHub()
        
        print("   ✓ All core components imported successfully")
        return True
    except Exception as e:
        print(f"   ❌ System test failed: {e}")
        return False


def display_next_steps():
    """Display instructions for getting started"""
    print("\n" + "="*60)
    print("🎉 SETUP COMPLETE!")
    print("="*60)
    print("\n🚀 Getting Started:")
    print("   1. Run the assistant: python main.py")
    print("   2. Follow the interactive setup if needed")
    print("   3. Start by asking: 'Help me create a learning plan'")
    
    print("\n📚 Key Features:")
    print("   • Personal AI mentor and advisor")
    print("   • Specialized sub-agents for different expertise areas")
    print("   • Personalized learning roadmaps")
    print("   • Progress tracking and adaptation")
    print("   • Knowledge base with expert insights")
    
    print("\n🔧 Configuration:")
    print("   • Edit .env file for environment settings")
    print("   • Modify config/config.py for advanced options")
    
    print("\n📖 Documentation:")
    print("   • Check README.md for detailed information")
    print("   • View src/ directory for component details")
    
    print("\n💡 Tips:")
    print("   • Be specific with your goals and questions")
    print("   • Use 'help' command to see available options")
    print("   • Regular interaction improves personalization")
    
    print("\n" + "="*60)


def main():
    """Main setup function"""
    print("🤖 GATEKEEPER AI ASSISTANT SETUP")
    print("="*40)
    
    # Check requirements
    if not check_python_version():
        sys.exit(1)
    
    # Setup steps
    steps = [
        ("Creating directories", create_directory_structure),
        ("Setting up configuration", copy_example_files),
        ("Installing dependencies", install_dependencies),
        ("Initializing knowledge base", create_initial_knowledge_base),
        ("Creating sample profile", create_sample_user_profile),
        ("Running system test", run_initial_test)
    ]
    
    failed_steps = []
    
    for step_name, step_func in steps:
        try:
            if not step_func():
                failed_steps.append(step_name)
        except Exception as e:
            print(f"   ❌ {step_name} failed: {e}")
            failed_steps.append(step_name)
    
    # Summary
    print(f"\n📊 Setup Summary:")
    print(f"   ✓ Completed: {len(steps) - len(failed_steps)}/{len(steps)} steps")
    
    if failed_steps:
        print(f"   ❌ Failed steps: {', '.join(failed_steps)}")
        print("\n⚠️  Some setup steps failed. You may need to:")
        print("   • Check your internet connection")
        print("   • Ensure you have write permissions")
        print("   • Install dependencies manually")
    else:
        print("   🎉 All steps completed successfully!")
    
    display_next_steps()


if __name__ == "__main__":
    main()