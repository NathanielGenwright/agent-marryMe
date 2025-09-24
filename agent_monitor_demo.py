#!/usr/bin/env python3
"""
Agent MarryMe - Monitor Mode Demo
Shows the enhanced monitoring capabilities
"""

from agent_mm import AgentMarryMe
import time
import sys

def main():
    print("🤖 Agent MarryMe v1.1 - Monitor Mode Demo")
    print("=" * 50)
    
    print("\n📋 Monitor Mode Features:")
    print("• 👀 Continuous directory monitoring")
    print("• 🚨 Automatic workflow triggering")
    print("• 📁 Supports .csv, .xlsx, .xls files")
    print("• ⚡ Real-time file upload detection")
    print("• 🔄 Handles multiple file processing sessions")
    
    print("\n💡 Usage Examples:")
    print("• One-time processing: python agent_mm.py")
    print("• Continuous monitoring: python agent_mm.py --monitor")
    print("• Show version: python agent_mm.py --version")
    
    print("\n🎯 Monitor Mode Benefits:")
    print("• No need to manually run the script after each file upload")
    print("• Automatic detection when 2+ files are available")
    print("• Continues running after processing (ready for next batch)")
    print("• Graceful shutdown with Ctrl+C")
    
    # Ask if user wants to demo
    demo = input("\n🚀 Start monitor mode demo? (y/n): ").strip().lower()
    
    if demo in ['y', 'yes']:
        print("\n⚡ Starting Agent MarryMe in monitor mode...")
        print("📂 Drop 2 CSV/Excel files in the monitored directory to see it in action!")
        print("🛑 Press Ctrl+C when done")
        
        # Create agent in monitor mode
        agent = AgentMarryMe(monitor_mode=True)
        agent.run()
    else:
        print("\n👋 Demo cancelled. Run 'python agent_mm.py --monitor' when ready!")

if __name__ == "__main__":
    main()