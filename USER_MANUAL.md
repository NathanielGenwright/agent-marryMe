# Agent MarryMe v1.1 - User Manual

## Table of Contents
- [Quick Start Guide](#quick-start-guide)
- [Installation](#installation)
- [Basic Usage](#basic-usage)
- [Monitor Mode (NEW!)](#monitor-mode-new)
- [Advanced Features](#advanced-features)
- [Command Line Options](#command-line-options)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)

## Quick Start Guide

### What is Agent MarryMe?
Agent MarryMe is an intelligent file processing agent that automatically detects CSV/Excel files in your OneDrive folder and helps you merge data between them using VLOOKUP-style operations. Think of it as an interactive, intelligent version of Excel's VLOOKUP function.

### 30-Second Start - One-Time Mode
1. Drop 2 CSV/Excel files in your OneDrive `_maryMe` folder
2. Run `python agent_mm.py`
3. Follow the prompts to select matching columns
4. Let the agent populate blank fields
5. Files are automatically backed up and moved to `processed/`

### 30-Second Start - Monitor Mode (NEW!)
1. Run `python agent_mm.py --monitor`
2. Drop CSV/Excel files anytime - agent detects automatically
3. Follow the prompts when 2+ files are detected
4. Keep running - processes multiple batches continuously

## Installation

### Prerequisites
- Python 3.9 or higher
- OneDrive folder access

### Setup Steps
```bash
# 1. Navigate to project directory
cd /Users/munin8/_myprojects/agent_marryMe

# 2. Create virtual environment
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Test installation
python agent_mm.py
```

### Folder Structure
```
agent_marryMe/
├── agent_mm.py          # Main application
├── backup/              # Automatic backups
├── output/              # Processing results
├── logs/                # Operation logs
├── favorites.json       # Saved mappings
├── venv/               # Python environment
└── processed/          # Auto-created in OneDrive
```

## Basic Usage

### Step 1: Prepare Your Files
1. Place exactly **2 files** in: `/Users/munin8/Library/CloudStorage/OneDrive-MuniBilling/_downloads/_maryMe/`
2. Supported formats: `.csv`, `.xlsx`, `.xls`
3. Files should have clear column headers

### Step 2: Run the Agent
```bash
source venv/bin/activate
python agent_mm.py
```

### Step 3: Follow the Interactive Workflow

#### File Direction Setup
```
🎯 File Direction Setup:
📁 [1] source_data.csv
📁 [2] target_file.csv
📁 [0] 🔄 Restart from beginning

Which file is your SOURCE (has the data you want to pull)? (0-2): 1
✅ Confirm 'target_file.csv' is your TARGET (to be updated)? (y/n): y
```

#### Column Matching
```
🔗 Which column from source_data.csv would you like to use for matching?
   [1] customer_id
   [2] account_number
   [3] email
   [0] 🔄 Go back/restart

Select column (0-3): 1
```

#### Field Population
```
📝 What field in target_file.csv do you want to populate?
   [1] customer_name
   [2] phone_number
   [3] address
   [0] 🔄 Go back/restart

Select column (0-3): 1

📊 Which column from source_data.csv should populate 'customer_name'?
   [1] full_name
   [2] company_name
   [0] 🔄 Go back/restart

Select column (0-2): 1

Add another field? (y/n or 'that's it'): that's it
```

### Step 4: Review and Confirm
```
🔗 Final Population Rules:
   TARGET[customer_name] ← SOURCE[full_name]

💡 Note: Only BLANK fields in target will be updated, existing data will be skipped

🚀 Proceed with matching and population? (y/n/restart): y
```

### Step 5: Results
```
📊 Final Summary:
   ✅ Total fields updated: 150
   ⏭️  Total fields skipped: 25
   📝 Check log file for detailed skip reasons

💾 Results saved: output/populated_20250910_223009.csv
📂 Files moved to processed/ folder
```

## Monitor Mode (NEW!)

Monitor Mode is a revolutionary feature in v1.1 that enables continuous, real-time file monitoring. Instead of manually running the agent each time you have files to process, Monitor Mode watches your directory and automatically triggers the workflow when files are uploaded.

### How Monitor Mode Works

1. **Real-time Detection**: Uses advanced file system events to detect when CSV/Excel files are uploaded
2. **Automatic Triggering**: Starts the interactive workflow when 2+ compatible files are found
3. **Multi-session Processing**: Handles multiple file upload sessions without restart
4. **Thread-safe**: Prevents conflicts when multiple files are uploaded simultaneously
5. **Graceful Control**: Stop anytime with Ctrl+C

### Starting Monitor Mode

```bash
# Start continuous monitoring
python agent_mm.py --monitor

# Output:
🤖 Agent MarryMe v1.1 - Monitor Mode
👀 Started monitoring: /Users/munin8/Library/CloudStorage/OneDrive-MuniBilling/_downloads/_maryMe
📁 Supported file types: .csv, .xlsx, .xls
⏳ Waiting for file uploads... (Press Ctrl+C to stop)
```

### Monitor Mode Workflow

1. **Upload Detection**: Agent detects when you upload files
```
🚨 Activity detected! Found 2 files
📄 Processing 2 files!
```

2. **Standard Workflow**: The same interactive prompts as one-time mode
3. **Completion**: After processing, continues monitoring
```
✅ Workflow completed successfully!
📁 Original files backed up and moved to processed/
👀 Continuing to monitor for new files...
```

### When to Use Monitor Mode

**✅ Perfect for:**
- Processing multiple batches throughout the day
- Shared folders where files are uploaded periodically  
- Automated workflows where files arrive from external systems
- Long-running data processing sessions

**⚠️ Consider one-time mode for:**
- Single file processing sessions
- Testing and development
- When you prefer manual control over timing

### Monitor Mode Best Practices

1. **Clean Start**: Clear the monitored directory before starting
2. **File Naming**: Use descriptive names to easily identify source vs target
3. **Batch Processing**: Upload related files close together in time
4. **Monitoring**: Check logs regularly for processing status
5. **Shutdown**: Always use Ctrl+C for clean shutdown

### Monitor Mode Troubleshooting

**Files not detected?**
- Check file extensions (.csv, .xlsx, .xls only)
- Ensure files are completely uploaded (not still copying)
- Verify monitor directory path is correct

**Processing not starting?**
- Make sure you have exactly 2+ compatible files
- Check that previous processing completed
- Look in logs for error messages

**Want to stop?**
- Press Ctrl+C for graceful shutdown
- Agent will finish current processing then exit safely

## Advanced Features

### Favorites System
Save frequently used mappings for reuse:

```
⭐ Available Favorites:
   [1] Customer_Data_Merge
       Match: customer_id ↔ cust_id
       Mappings: 3 fields
   [2] Create new mapping
   [0] 🔄 Go back to file selection

Select option (0-2): 1
```

**Benefits:**
- Skip manual column selection
- Ensure consistency across batches
- Speed up repeated workflows

### Blank Field Protection
The agent **only updates blank/empty fields**:
- ✅ `NULL`, `""`, `NaN` values are updated
- ⏭️ Existing data is skipped and logged
- 📝 Detailed skip log shows why fields weren't updated

### Logging System
Comprehensive logging tracks everything:
```
logs/agent_mm_20250910.log
```

**Log Contents:**
- Operation timestamps
- Files processed
- Matching columns used
- Fields updated vs skipped
- Error messages and warnings

### Backup System
**Automatic backups before any processing:**
- Creates timestamped ZIP files
- Includes both original files
- Stored in `backup/` directory
- Never overwrites existing backups

### File Management
**Automatic file organization:**
- Processed files → `processed/` folder
- Timestamped to avoid conflicts
- Clears main folder for next batch
- Maintains complete audit trail

## Command Line Options

Agent MarryMe v1.1 supports several command line options for different use cases:

### Available Commands

```bash
python agent_mm.py           # One-time processing mode (default)
python agent_mm.py --monitor # Continuous monitoring mode  
python agent_mm.py -m        # Short form of --monitor
python agent_mm.py --version # Show version information
python agent_mm.py -v        # Short form of --version
python agent_mm.py --help    # Show help and usage
python agent_mm.py -h        # Short form of --help
```

### Command Details

**One-time Mode (Default)**
```bash
python agent_mm.py
```
- Scans directory once for files
- Processes if 2+ files found, exits otherwise  
- Original behavior from v1.0
- Best for single processing sessions

**Monitor Mode**
```bash
python agent_mm.py --monitor
# or
python agent_mm.py -m
```
- Continuously watches directory for file uploads
- Automatically triggers workflow when files detected
- Handles multiple processing sessions
- Graceful shutdown with Ctrl+C

**Version Information**
```bash
python agent_mm.py --version
# Output: Agent MarryMe v1.1
```

**Help**
```bash
python agent_mm.py --help
# Shows usage instructions and available options
```

### Examples by Use Case

**Single Processing Session**
```bash
# Upload files, then run once
python agent_mm.py
```

**Multiple Processing Sessions**  
```bash
# Start monitoring, upload files anytime
python agent_mm.py --monitor
```

**Scripting and Automation**
```bash
# Check version in scripts
if [[ $(python agent_mm.py --version) == *"v1.1"* ]]; then
  echo "Version check passed"
fi
```

## Troubleshooting

### Common Issues

#### "No files found"
**Problem:** Agent doesn't detect files
**Solutions:**
- Check file location: `OneDrive-MuniBilling/_downloads/_maryMe/`
- Ensure files are `.csv`, `.xlsx`, or `.xls`
- Make sure exactly 2 files are present
- Check file permissions

#### "Cannot read headers"
**Problem:** File headers not detected
**Solutions:**
- Ensure first row contains column names
- Check for special characters in headers
- Verify file isn't corrupted
- Try opening file in Excel first

#### "No matches found"
**Problem:** 0 records matched between files
**Solutions:**
- Verify matching columns contain same data types
- Check for formatting differences (text vs numbers)
- Look for extra spaces or special characters
- Use sample data to test matching logic

#### "ModuleNotFoundError: No module named 'pandas'"
**Problem:** Virtual environment not activated
**Solutions:**
- Run `source venv/bin/activate` first
- Reinstall dependencies: `pip install -r requirements.txt`
- Check Python version compatibility

### Error Recovery

#### Restart from Any Point
If you make a mistake:
- Type `0`, `back`, or `restart` at any prompt
- Choose `[0] 🔄 Go back/restart` option
- No need to restart the entire process

#### Safe Recovery
- Original files are always backed up first
- No destructive operations without confirmation
- Detailed logs help diagnose issues
- Can manually restore from `backup/` folder

### Performance Tips

#### Large Files
- Files with 10,000+ rows may take longer
- Watch memory usage with very large datasets
- Consider splitting extremely large files
- Use favorites for repeated large file processing

#### Speed Optimization
- Keep OneDrive folder clean (only 2 files)
- Use favorites for repeated workflows
- Close other applications for large datasets
- Use SSD storage for better performance

## FAQ

### General Questions

**Q: What file formats are supported?**
A: CSV (.csv), Excel (.xlsx), and legacy Excel (.xls) files.

**Q: How many files can I process at once?**
A: Exactly 2 files. For multiple pairs, process them sequentially.

**Q: Does it modify my original files?**
A: No. Original files are backed up and moved to `processed/`. Results are saved as new files in `output/`.

**Q: Can I undo changes?**
A: Yes. Original files are always backed up in `backup/` folder. Restore them manually if needed.

### Technical Questions

**Q: What happens if columns don't match exactly?**
A: The agent will show 0 matches. Check data formatting, case sensitivity, and data types.

**Q: Can I match on multiple columns?**
A: Currently supports single-column matching. Use concatenated columns if you need composite keys.

**Q: Does it handle duplicate values?**
A: Yes. All matching records are processed. Duplicates in the lookup table use the last match.

**Q: What about data types?**
A: The agent preserves data types during transfer. Dates, numbers, and text are handled automatically.

### Workflow Questions

**Q: Can I save multiple favorites?**
A: Yes. Save as many favorites as needed with descriptive names.

**Q: What if I want to update existing data?**
A: The agent only updates blank fields by design. Manually clear fields first if you want to overwrite.

**Q: Can I process the same files multiple times?**
A: Yes, but you'll need to move them back from `processed/` folder first.

**Q: How do I share favorites with others?**
A: Copy the `favorites.json` file to their agent installation.

### Data Safety

**Q: How secure is my data?**
A: Data never leaves your computer. All processing is local. No cloud services involved.

**Q: What about sensitive information?**
A: All operations are local. Logs contain column names but not actual data values.

**Q: Can I delete the backups?**
A: Yes, but keep them until you're sure the results are correct. They're your safety net.

## Support

### Getting Help
1. Check the logs in `logs/` directory for error details
2. Review this manual for common solutions
3. Verify your setup matches the installation guide
4. Test with simple sample files first

### Best Practices
1. **Always test with sample data first**
2. **Keep backups until results are verified**
3. **Use descriptive names for favorites**
4. **Monitor log files for issues**
5. **Process files in small batches initially**

### Version Information
- **Version:** 1.0
- **Release Date:** September 2025
- **Python:** 3.9+
- **Dependencies:** pandas, openpyxl, xlrd

---

*Agent MarryMe v1.0 - Because sometimes your data files need to get married! 💒📊*