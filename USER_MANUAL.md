# Agent MarryMe v1.0 - User Manual

## Table of Contents
- [Quick Start Guide](#quick-start-guide)
- [Installation](#installation)
- [Basic Usage](#basic-usage)
- [Advanced Features](#advanced-features)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)

## Quick Start Guide

### What is Agent MarryMe?
Agent MarryMe is an intelligent file processing agent that automatically detects CSV/Excel files in your OneDrive folder and helps you merge data between them using VLOOKUP-style operations. Think of it as an interactive, intelligent version of Excel's VLOOKUP function.

### 30-Second Start
1. Drop 2 CSV/Excel files in your OneDrive `_maryMe` folder
2. Run `python agent_mm.py`
3. Follow the prompts to select matching columns
4. Let the agent populate blank fields
5. Files are automatically backed up and moved to `processed/`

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