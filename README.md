# 🤖 Agent MarryMe v1.1

**Interactive file matching and VLOOKUP population agent** that automatically processes CSV/Excel files with intelligent data merging, backup protection, and advanced workflow features.

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.1-green.svg)](https://github.com/your-username/agent-marryMe)

> *Because sometimes your data files need to get married! 💒📊*

## 🚀 Quick Start

### One-Time Processing
1. **Drop 2 files** in your monitored folder
2. **Run the agent**: `python agent_mm.py`
3. **Follow prompts** to select matching columns
4. **Let it work** - automatic backup, processing, and cleanup

### Continuous Monitoring (NEW! 🔥)
1. **Start monitoring**: `python agent_mm.py --monitor`
2. **Drop files anytime** - agent detects uploads automatically
3. **Follow prompts** when 2+ files are detected
4. **Keep running** - processes multiple batches continuously

```bash
git clone https://github.com/your-username/agent-marryMe.git
cd agent-marryMe
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# One-time processing
python agent_mm.py

# Continuous monitoring
python agent_mm.py --monitor
```

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🔍 **Smart Monitoring** | Automatically detects CSV/Excel files in your designated folder |
| 👀 **Continuous Monitoring** | NEW! Real-time file upload detection with `--monitor` mode |
| 💾 **Backup Protection** | Creates timestamped backups before any processing |
| 🎯 **Source/Target Logic** | Clearly identifies which file provides data vs which gets updated |
| ⭐ **Favorites System** | Save and reuse mapping configurations for repeated workflows |
| 🛡️ **Blank Field Validation** | Only updates empty fields, preserves existing data |
| 📝 **Comprehensive Logging** | Detailed operation logs with skip reasons and statistics |
| 🔗 **Interactive Workflow** | Intuitive prompts guide you through column selection |
| 📊 **Smart Statistics** | Shows exactly what was updated vs skipped with counts |
| 📂 **Auto File Management** | Moves processed files to organized folders |
| 🔄 **Mistake Recovery** | Go back/restart from any point without losing progress |

## Enhanced Workflow Example

```
🤖 Agent MarryMe starting...
📁 Found 2 files: Missing_BatchIDs.csv & BatchDataExport.csv

💾 Creating backup...
✅ Backup created: backup/backup_20250910_214324.zip

🎯 File Direction Setup:
Which file is your SOURCE (has the data you want to pull)? (1-2): 2
✅ Confirm 'Missing_BatchIDs.csv' is your TARGET (to be updated)? (y/n): y

⭐ Available Favorites:
   [1] BatchID_Mapping
       Match: ID2 ↔ rc_id
       Mappings: 2 fields
   [2] Create new mapping

Select option (1-2): 1
✅ Applied favorite 'BatchID_Mapping'

🔗 Final Population Rules:
   TARGET[remote_batch_id] ← SOURCE[BatchID]
   TARGET[remote_batch_date] ← SOURCE[BatchCloseDate]

💡 Note: Only BLANK fields in target will be updated, existing data will be skipped

🚀 Proceed with matching and population? (y/n): y

📊 Performing VLOOKUP...
   🔄 Populating remote_batch_id from BatchID...
      ✅ Updated 15 rows
      ⏭️  Skipped 3 rows (already had data)
   🔄 Populating remote_batch_date from BatchCloseDate...
      ✅ Updated 15 rows
      ⏭️  Skipped 3 rows (already had data)

📊 Final Summary:
   ✅ Total fields updated: 30
   ⏭️  Total fields skipped: 6
   📝 Check log file for detailed skip reasons

💾 Results saved: output/populated_20250910_214324.csv

🎉 Matching and population completed successfully!

⭐ Save this mapping as a favorite? (y/n): n

📂 Moving processed files to processed folder...
📂 Moved: Multiple-20250910-194444-BatchDataExport.csv → processed/Multiple-20250910-194444-BatchDataExport_20250910_223009.csv
📂 Moved: Missing_BatchIDs_0829_0909_CID50.csv → processed/Missing_BatchIDs_0829_0909_CID50_20250910_223009.csv

✅ Agent MarryMe v1.0 completed successfully!
📁 Original files backed up and moved to processed/
🔄 Ready for next batch of files!
```

## 🔥 New in v1.1: Continuous Monitoring

### Monitor Mode Features
- **Real-time detection**: Watches directory for new file uploads using advanced file system events
- **Automatic workflow**: Triggers processing when 2+ compatible files are detected  
- **Multi-batch processing**: Handles multiple upload sessions without restart
- **Graceful shutdown**: Stop anytime with Ctrl+C
- **Thread-safe**: Prevents concurrent processing conflicts

### Command Line Options
```bash
python agent_mm.py           # One-time processing mode
python agent_mm.py --monitor # Continuous monitoring mode
python agent_mm.py --version # Show version
python agent_mm.py --help    # Show help
```

### Monitor Mode Workflow
```
🤖 Agent MarryMe v1.1 - Monitor Mode
👀 Started monitoring: /path/to/monitored/folder
📁 Supported file types: .csv, .xlsx, .xls
⏳ Waiting for file uploads... (Press Ctrl+C to stop)

[User drops files]

🚨 Activity detected! Found 2 files
📄 Processing 2 files!
[Interactive workflow begins...]
✅ Workflow completed successfully!
👀 Continuing to monitor for new files...
```

## v1.0 Go Back/Restart Features

At any point during the interactive process, you can:
- **Type `0`, `back`, or `restart`** in any selection menu
- **Choose `[0] 🔄 Go back/restart`** option
- **Type `restart`** at confirmation prompts

This lets you correct mistakes without starting completely over!

## 📁 Project Structure

```
agent-marryMe/
├── agent_mm.py           # 🤖 Main application
├── USER_MANUAL.md        # 📖 Complete user guide
├── requirements.txt      # 📦 Python dependencies
├── favorites.json        # ⭐ Saved mapping configurations
├── backup/              # 💾 Automatic file backups
├── output/              # 📊 Processing results
├── logs/                # 📝 Operation logs
└── venv/                # 🐍 Python virtual environment
```

## 🔧 Requirements

- **Python:** 3.9 or higher
- **Dependencies:** pandas, openpyxl, xlrd
- **Storage:** Local file system access
- **Memory:** Scales with file size (tested up to 10K rows)

## 🛡️ Safety & Security

| Safety Feature | Description |
|----------------|-------------|
| **Backup First** | Creates ZIP backup before any processing |
| **Non-Destructive** | Never modifies original files |
| **Local Processing** | No cloud services, all data stays on your machine |
| **Validation** | Interactive confirmation before any changes |
| **Audit Trail** | Complete logs of all operations |
| **Rollback** | Easy restoration from backup files |

## 📚 Documentation

- **[USER_MANUAL.md](USER_MANUAL.md)** - Complete installation and usage guide
- **[CHANGELOG.md](CHANGELOG.md)** - Version history and updates
- **In-App Help** - Interactive prompts guide you through each step

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋 Support

- **Issues:** Report bugs and request features via GitHub Issues
- **Documentation:** Check the [User Manual](USER_MANUAL.md) first
- **Logs:** Check `logs/` directory for detailed error information

---

**Made with ❤️ for data professionals who need their files to work together seamlessly**