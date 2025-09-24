#!/usr/bin/env python3
"""
Agent MarryMe - File Matching & Merging Agent
Monitors directory for file drops and performs VLOOKUP-style operations
"""

import os
import zipfile
import pandas as pd
import json
import logging
from datetime import datetime
from pathlib import Path
import sys
import time
import threading
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class FileUploadHandler(FileSystemEventHandler):
    """Custom file system event handler for monitoring file uploads"""
    
    def __init__(self, agent):
        self.agent = agent
        self.supported_extensions = {'.csv', '.xlsx', '.xls'}
        self.processing_lock = threading.Lock()
        
    def on_created(self, event):
        """Handle file creation events"""
        if event.is_directory:
            return
            
        file_path = Path(event.src_path)
        
        # Check if it's a supported file type
        if file_path.suffix.lower() in self.supported_extensions:
            self.agent.logger.info(f"New file detected: {file_path.name}")
            
            # Wait a moment for file to be fully written
            time.sleep(2)
            
            # Trigger processing if we're not already processing
            with self.processing_lock:
                if not self.agent.is_processing:
                    self.agent.logger.info(f"Triggering workflow for: {file_path.name}")
                    threading.Thread(target=self.agent.check_and_process, daemon=True).start()
    
    def on_moved(self, event):
        """Handle file move events (sometimes files are moved instead of created)"""
        if not event.is_directory:
            file_path = Path(event.dest_path)
            if file_path.suffix.lower() in self.supported_extensions:
                self.agent.logger.info(f"File moved to monitor directory: {file_path.name}")
                
                # Wait a moment for file to be fully written
                time.sleep(2)
                
                # Trigger processing if we're not already processing
                with self.processing_lock:
                    if not self.agent.is_processing:
                        self.agent.logger.info(f"Triggering workflow for moved file: {file_path.name}")
                        threading.Thread(target=self.agent.check_and_process, daemon=True).start()

class AgentMarryMe:
    def __init__(self, monitor_mode=False):
        self.monitor_path = "/Users/munin8/Library/CloudStorage/OneDrive-MuniBilling/_downloads/_maryMe"
        self.processed_path = f"{self.monitor_path}/processed"
        self.backup_dir = Path("backup")
        self.output_dir = Path("output")
        self.logs_dir = Path("logs")
        self.favorites_file = Path("favorites.json")
        
        # Monitoring configuration
        self.monitor_mode = monitor_mode
        self.is_processing = False
        self.observer = None
        self.file_handler = None
        
        # Ensure directories exist
        self.backup_dir.mkdir(exist_ok=True)
        self.output_dir.mkdir(exist_ok=True)
        self.logs_dir.mkdir(exist_ok=True)
        Path(self.processed_path).mkdir(exist_ok=True)
        
        # Setup logging
        self.setup_logging()
        
        # Load favorites
        self.favorites = self.load_favorites()
        
    def setup_logging(self):
        """Setup detailed logging"""
        log_file = self.logs_dir / f"agent_mm_{datetime.now().strftime('%Y%m%d')}.log"
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def load_favorites(self):
        """Load saved mapping favorites"""
        if self.favorites_file.exists():
            try:
                with open(self.favorites_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                self.logger.warning(f"Could not load favorites: {e}")
        return {}
    
    def save_favorites(self):
        """Save mapping favorites"""
        try:
            with open(self.favorites_file, 'w') as f:
                json.dump(self.favorites, f, indent=2)
            self.logger.info(f"Favorites saved to {self.favorites_file}")
        except Exception as e:
            self.logger.error(f"Could not save favorites: {e}")
    
    def get_timestamp(self):
        """Generate timestamp for backup files"""
        return datetime.now().strftime("%Y%m%d_%H%M%S")
    
    def scan_files(self):
        """Scan monitor directory for files"""
        monitor_dir = Path(self.monitor_path)
        if not monitor_dir.exists():
            print(f"❌ Monitor directory not found: {self.monitor_path}")
            return []
        
        # Look for CSV and Excel files
        files = []
        for ext in ['.csv', '.xlsx', '.xls']:
            files.extend(monitor_dir.glob(f"*{ext}"))
        
        # Filter out directories and only return actual files
        files = [f for f in files if f.is_file()]
        return files
    
    def create_backup(self, files):
        """Create zipped backup of files BEFORE processing"""
        if not files:
            print("❌ No files to backup")
            return None
            
        timestamp = self.get_timestamp()
        backup_filename = self.backup_dir / f"backup_{timestamp}.zip"
        
        print(f"💾 Creating backup: {backup_filename}")
        
        try:
            with zipfile.ZipFile(backup_filename, 'w', zipfile.ZIP_DEFLATED) as backup_zip:
                for file_path in files:
                    # Add file to zip with just the filename (not full path)
                    backup_zip.write(file_path, file_path.name)
                    print(f"   📁 Added: {file_path.name}")
            
            print(f"✅ Backup created successfully: {backup_filename}")
            return backup_filename
        except Exception as e:
            print(f"❌ Backup failed: {e}")
            return None
    
    def read_file_headers(self, file_path):
        """Read headers from CSV or Excel file"""
        try:
            if file_path.suffix.lower() == '.csv':
                # Read just the first row to get headers
                df = pd.read_csv(file_path, nrows=0)
            else:
                # Excel file
                df = pd.read_excel(file_path, nrows=0)
            
            return list(df.columns)
        except Exception as e:
            print(f"❌ Error reading {file_path.name}: {e}")
            return []
    
    def display_file_info(self, files):
        """Display information about detected files"""
        print(f"\n🔍 Agent MarryMe found {len(files)} files:")
        for i, file_path in enumerate(files, 1):
            print(f"\n📁 File {i}: {file_path.name}")
            headers = self.read_file_headers(file_path)
            if headers:
                print(f"   Columns ({len(headers)}): {headers}")
            else:
                print(f"   ❌ Could not read headers")
    
    def select_source_target_files(self, files):
        """Ask user to identify source and target files with restart option"""
        print(f"\n🎯 File Direction Setup:")
        print(f"Let's identify which file is your SOURCE (has data to pull) and TARGET (to be updated).")
        
        # Show files
        for i, file_path in enumerate(files, 1):
            print(f"\n📁 [{i}] {file_path.name}")
        print(f"\n📁 [0] 🔄 Restart from beginning")
            
        while True:
            try:
                choice = input(f"\nWhich file is your SOURCE (has the data you want to pull)? (0-{len(files)}): ").strip().lower()
                
                if choice in ['0', 'restart', 'back']:
                    return "RESTART", "RESTART"
                
                source_idx = int(choice) - 1
                if 0 <= source_idx < len(files):
                    source_file = files[source_idx]
                    target_file = files[1 - source_idx] if len(files) == 2 else None
                    break
                else:
                    print(f"❌ Please enter a number between 0 and {len(files)} (0 = restart)")
            except ValueError:
                print("❌ Please enter a valid number or 'restart'")
            except KeyboardInterrupt:
                print("\n👋 User cancelled operation")
                return None, None
        
        # Confirm target
        if target_file:
            confirm = input(f"\n✅ Confirm '{target_file.name}' is your TARGET (to be updated)? (y/n/restart): ").strip().lower()
            if confirm in ['restart', 'back', '0']:
                return "RESTART", "RESTART"
            elif confirm not in ['y', 'yes']:
                print("👋 Operation cancelled")
                return None, None
                
        print(f"\n🎯 Direction confirmed:")
        print(f"   SOURCE: {source_file.name} (pull data from)")
        print(f"   TARGET: {target_file.name} (update this file)")
        
        self.logger.info(f"Source file: {source_file.name}, Target file: {target_file.name}")
        return source_file, target_file
    
    def show_favorites_menu(self):
        """Show available favorites and let user choose with restart option"""
        if not self.favorites:
            return None
            
        print(f"\n⭐ Available Favorites:")
        favorite_names = list(self.favorites.keys())
        for i, name in enumerate(favorite_names, 1):
            fav = self.favorites[name]
            print(f"   [{i}] {name}")
            print(f"       Match: {fav['source_match_col']} ↔ {fav['target_match_col']}")
            print(f"       Mappings: {len(fav['mappings'])} fields")
        
        print(f"   [{len(favorite_names) + 1}] Create new mapping")
        print(f"   [0] 🔄 Go back to file selection")
        
        while True:
            try:
                choice = input(f"\nSelect option (0-{len(favorite_names) + 1}): ").strip().lower()
                
                if choice in ['0', 'back', 'restart']:
                    return "RESTART"
                
                choice_idx = int(choice) - 1
                if choice_idx == len(favorite_names):
                    return None  # New mapping
                elif 0 <= choice_idx < len(favorite_names):
                    return favorite_names[choice_idx]
                else:
                    print(f"❌ Please enter a number between 0 and {len(favorite_names) + 1}")
            except ValueError:
                print("❌ Please enter a valid number")
            except KeyboardInterrupt:
                print("\n👋 User cancelled operation")
                return None
    
    def get_user_column_choice(self, headers, file_name, purpose="matching"):
        """Get user's column choice for matching with go back option"""
        print(f"\n🔗 Which column from {file_name} would you like to use for {purpose}?")
        for i, header in enumerate(headers, 1):
            print(f"   [{i}] {header}")
        print(f"   [0] 🔄 Go back/restart")
        
        while True:
            try:
                choice = input(f"\nSelect column (0-{len(headers)}): ").strip().lower()
                
                # Handle go back options
                if choice in ['0', 'back', 'restart', 'go back']:
                    return "RESTART"
                
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(headers):
                    return headers[choice_idx]
                else:
                    print(f"❌ Please enter a number between 0 and {len(headers)} (0 = go back)")
            except ValueError:
                print("❌ Please enter a valid number or 'back'")
            except KeyboardInterrupt:
                print("\n👋 User cancelled operation")
                return None
    
    def get_population_rules(self, file1_name, headers1, file2_name, headers2):
        """Get user's instructions for what fields to populate"""
        population_rules = []
        
        print(f"\n📝 Now, what information do you want to populate in '{file1_name}'?")
        print(f"I'll ask you field by field. Say 'that's it' when you're done.")
        
        while True:
            try:
                print(f"\n🎯 What field in '{file1_name}' do you want to populate?")
                target_col = self.get_user_column_choice(headers1, file1_name, "populate")
                if not target_col:
                    break
                
                print(f"\n📊 Which column from '{file2_name}' should populate '{target_col}'?")
                source_col = self.get_user_column_choice(headers2, file2_name, f"populate '{target_col}'")
                if not source_col:
                    break
                
                population_rules.append({
                    'target_col': target_col,
                    'source_col': source_col
                })
                
                print(f"✅ Added rule: {target_col} ← {source_col}")
                
                continue_prompt = input("\nAdd another field? (y/n or 'that's it'): ").strip().lower()
                if continue_prompt in ['n', 'no', "that's it", 'done']:
                    break
                    
            except KeyboardInterrupt:
                print("\n👋 User cancelled operation")
                return None
        
        return population_rules
    
    def perform_vlookup_with_population(self, source_path, target_path, source_match_col, target_match_col, population_rules):
        """Perform VLOOKUP and populate specified fields with blank validation"""
        print(f"\n📊 Performing VLOOKUP with field population...")
        print(f"   Matching: {source_path.name}[{source_match_col}] ↔ {target_path.name}[{target_match_col}]")
        
        try:
            # Read both files
            if source_path.suffix.lower() == '.csv':
                source_df = pd.read_csv(source_path)
            else:
                source_df = pd.read_excel(source_path)
                
            if target_path.suffix.lower() == '.csv':
                target_df = pd.read_csv(target_path)
            else:
                target_df = pd.read_excel(target_path)
            
            print(f"   📄 Source: {len(source_df)} rows")
            print(f"   📄 Target: {len(target_df)} rows")
            
            # Create a copy of target for modification
            result_df = target_df.copy()
            
            # Track statistics
            total_updates = 0
            total_skipped = 0
            skip_log = []
            
            # Perform lookup for each population rule
            for rule in population_rules:
                target_col = rule['target_col']
                source_col = rule['source_col']
                
                print(f"   🔄 Populating {target_col} from {source_col}...")
                
                # Create a lookup dictionary from source
                lookup_dict = source_df.set_index(source_match_col)[source_col].to_dict()
                
                # Track updates and skips for this rule
                rule_updates = 0
                rule_skipped = 0
                
                for idx, row in result_df.iterrows():
                    lookup_value = row[target_match_col]
                    
                    if lookup_value in lookup_dict:
                        # Check if target field is blank
                        current_value = row[target_col]
                        if pd.isna(current_value) or current_value == '' or current_value is None:
                            # Field is blank, update it
                            result_df.at[idx, target_col] = lookup_dict[lookup_value]
                            rule_updates += 1
                        else:
                            # Field has data, skip it
                            skip_msg = f"Skipped {target_match_col} {lookup_value}: {target_col} already has value '{current_value}'"
                            skip_log.append(skip_msg)
                            rule_skipped += 1
                
                print(f"      ✅ Updated {rule_updates} rows")
                print(f"      ⏭️  Skipped {rule_skipped} rows (already had data)")
                
                total_updates += rule_updates
                total_skipped += rule_skipped
                
                # Log rule results
                self.logger.info(f"Rule {target_col}←{source_col}: {rule_updates} updates, {rule_skipped} skipped")
            
            # Log all skips
            for skip in skip_log:
                self.logger.info(skip)
            
            print(f"\n📊 Final Summary:")
            print(f"   ✅ Total fields updated: {total_updates}")
            print(f"   ⏭️  Total fields skipped: {total_skipped}")
            print(f"   📝 Check log file for detailed skip reasons")
            
            if total_updates > 0:
                # Save result
                timestamp = self.get_timestamp()
                output_file = self.output_dir / f"populated_{timestamp}.csv"
                result_df.to_csv(output_file, index=False)
                print(f"   💾 Results saved: {output_file}")
                
                # Show preview of changes (only updated fields)
                updated_rows = result_df[result_df[target_match_col].isin(source_df[source_match_col])]
                if len(updated_rows) > 0:
                    print(f"\n📋 Preview of updated data (first 3 rows):")
                    preview_cols = [target_match_col] + [rule['target_col'] for rule in population_rules]
                    print(updated_rows[preview_cols].head(3).to_string(index=False))
                
                # Log final results
                self.logger.info(f"VLOOKUP completed: {total_updates} updates, {total_skipped} skipped, saved to {output_file}")
                
                return output_file
            else:
                print("   ⚠️  No fields were updated (all were blank or no matches found)")
                return None
                
        except Exception as e:
            error_msg = f"Error during VLOOKUP: {e}"
            print(f"❌ {error_msg}")
            self.logger.error(error_msg)
            return None
    
    def save_mapping_as_favorite(self, source_match_col, target_match_col, population_rules):
        """Save the current mapping as a favorite"""
        save_choice = input("\n⭐ Save this mapping as a favorite? (y/n): ").strip().lower()
        if save_choice not in ['y', 'yes']:
            return
            
        name = input("Enter a name for this favorite: ").strip()
        if not name:
            print("❌ No name provided, not saving")
            return
            
        # Check if name already exists
        if name in self.favorites:
            overwrite = input(f"⚠️  Favorite '{name}' already exists. Overwrite? (y/n): ").strip().lower()
            if overwrite not in ['y', 'yes']:
                return
        
        # Save the favorite
        self.favorites[name] = {
            'source_match_col': source_match_col,
            'target_match_col': target_match_col,
            'mappings': population_rules
        }
        
        self.save_favorites()
        print(f"✅ Favorite '{name}' saved!")
        self.logger.info(f"Saved favorite mapping: {name}")
    
    def apply_favorite_mapping(self, favorite_name, source_headers, target_headers):
        """Apply a favorite mapping if columns match"""
        favorite = self.favorites[favorite_name]
        
        # Check if required columns exist
        source_match = favorite['source_match_col']
        target_match = favorite['target_match_col']
        
        if source_match not in source_headers:
            print(f"❌ Source column '{source_match}' not found in file")
            return None, None, None
            
        if target_match not in target_headers:
            print(f"❌ Target column '{target_match}' not found in file")
            return None, None, None
        
        # Check population rules
        valid_rules = []
        for rule in favorite['mappings']:
            source_col = rule['source_col']
            target_col = rule['target_col']
            
            if source_col not in source_headers:
                print(f"⚠️  Skipping rule: source column '{source_col}' not found")
                continue
                
            if target_col not in target_headers:
                print(f"⚠️  Skipping rule: target column '{target_col}' not found")
                continue
                
            valid_rules.append(rule)
        
        if not valid_rules:
            print(f"❌ No valid mapping rules found for favorite '{favorite_name}'")
            return None, None, None
        
        print(f"✅ Applied favorite '{favorite_name}':")
        print(f"   Match: {source_match} ↔ {target_match}")
        print(f"   Rules: {len(valid_rules)} field mappings")
        
        return source_match, target_match, valid_rules
    
    def move_files_to_processed(self, files):
        """Move processed files to the processed folder"""
        moved_files = []
        try:
            for file_path in files:
                timestamp = self.get_timestamp()
                # Add timestamp to avoid conflicts
                new_name = f"{file_path.stem}_{timestamp}{file_path.suffix}"
                dest_path = Path(self.processed_path) / new_name
                
                file_path.rename(dest_path)
                moved_files.append(dest_path)
                print(f"📂 Moved: {file_path.name} → processed/{new_name}")
                self.logger.info(f"Moved processed file: {file_path.name} → {dest_path}")
                
        except Exception as e:
            error_msg = f"Error moving files to processed folder: {e}"
            print(f"⚠️  {error_msg}")
            self.logger.warning(error_msg)
            
        return moved_files

    def start_monitoring(self):
        """Start file system monitoring"""
        try:
            # Ensure monitor directory exists
            monitor_dir = Path(self.monitor_path)
            if not monitor_dir.exists():
                print(f"❌ Monitor directory not found: {self.monitor_path}")
                self.logger.error(f"Monitor directory not found: {self.monitor_path}")
                return False
            
            # Create file handler and observer
            self.file_handler = FileUploadHandler(self)
            self.observer = Observer()
            self.observer.schedule(self.file_handler, self.monitor_path, recursive=False)
            
            # Start monitoring
            self.observer.start()
            self.logger.info(f"Started monitoring directory: {self.monitor_path}")
            print(f"👀 Started monitoring: {self.monitor_path}")
            print("📁 Supported file types: .csv, .xlsx, .xls")
            print("⏳ Waiting for file uploads... (Press Ctrl+C to stop)")
            return True
            
        except Exception as e:
            error_msg = f"Failed to start monitoring: {e}"
            print(f"❌ {error_msg}")
            self.logger.error(error_msg)
            return False
    
    def stop_monitoring(self):
        """Stop file system monitoring"""
        if self.observer and self.observer.is_alive():
            self.observer.stop()
            self.observer.join()
            self.logger.info("Stopped file system monitoring")
            print("🛑 Stopped monitoring")
    
    def check_and_process(self):
        """Check files and trigger workflow if conditions are met"""
        try:
            # Set processing flag
            self.is_processing = True
            
            # Wait a moment to ensure all files are fully uploaded
            time.sleep(3)
            
            # Scan for files
            files = self.scan_files()
            
            if len(files) >= 2:
                print(f"\n🚨 Activity detected! Found {len(files)} files")
                self.logger.info(f"Processing triggered: {len(files)} files found")
                
                # Trigger the workflow
                self.process_files_workflow()
            else:
                self.logger.info(f"Files detected but not enough for processing: {len(files)}")
                if len(files) == 1:
                    print(f"📄 Found 1 file: {files[0].name}")
                    print("⏳ Waiting for second file...")
                    
        except Exception as e:
            error_msg = f"Error during check and process: {e}"
            print(f"❌ {error_msg}")
            self.logger.error(error_msg)
        finally:
            # Reset processing flag
            self.is_processing = False
    
    def process_files_workflow(self):
        """Execute the complete file processing workflow"""
        # This is essentially the existing run() method logic
        # but without the main loop and initial setup
        
        # Scan for files
        files = self.scan_files()
        
        if len(files) < 2:
            print("⏳ Not enough files for processing")
            return
            
        print(f"📄 Processing {len(files)} files!")
        
        # Display file information
        self.display_file_info(files)
        
        # Create backup FIRST (before any processing)
        backup_file = self.create_backup(files)
        if not backup_file:
            print("❌ Cannot proceed without successful backup")
            return
        
        # If we have exactly 2 files, proceed with enhanced workflow
        if len(files) == 2:
            # Use the existing workflow logic
            result = self.run_workflow_for_files(files, backup_file)
            return result
        else:
            print(f"\n⚠️  Found {len(files)} files. Agent works best with exactly 2 files.")
            print("💡 Consider moving extra files or processing in pairs.")
            return False
    
    def run_workflow_for_files(self, files, backup_file):
        """Run the core workflow for a pair of files"""
        # This contains the main workflow logic from the original run() method
        
        while True:  # Restart loop for user corrections
            # Step 1: Identify source and target files
            source_file, target_file = self.select_source_target_files(files)
            if not source_file or not target_file:
                return False
            
            # Handle restart request
            if source_file == "RESTART":
                print("🔄 Restarting from the beginning...")
                continue
            
            # Get headers for both files
            source_headers = self.read_file_headers(source_file)
            target_headers = self.read_file_headers(target_file)
            
            if not source_headers or not target_headers:
                print("❌ Cannot read headers from files")
                return False
            
            # Step 2: Check for favorites or create new mapping
            favorite_name = self.show_favorites_menu()
            
            # Handle restart request
            if favorite_name == "RESTART":
                print("🔄 Going back to file selection...")
                continue
            
            if favorite_name:
                # Apply favorite mapping
                source_match_col, target_match_col, population_rules = self.apply_favorite_mapping(
                    favorite_name, source_headers, target_headers)
                    
                if not source_match_col:
                    print("❌ Favorite mapping failed, falling back to manual selection")
                    favorite_name = None
            
            if not favorite_name:
                # Manual selection workflow
                print("\n🔗 Manual Mapping Setup:")
                
                # Get matching columns
                print(f"Which column from SOURCE file '{source_file.name}' to match on?")
                source_match_col = self.get_user_column_choice(source_headers, source_file.name, "matching")
                if not source_match_col:
                    return False
                if source_match_col == "RESTART":
                    print("🔄 Restarting from file selection...")
                    continue
                    
                print(f"\nWhich column from TARGET file '{target_file.name}' matches '{source_match_col}'?")
                target_match_col = self.get_user_column_choice(target_headers, target_file.name, f"matching with '{source_match_col}'")
                if not target_match_col:
                    return False
                if target_match_col == "RESTART":
                    print("🔄 Restarting from file selection...")
                    continue
                
                print(f"\n✅ Matching strategy:")
                print(f"   SOURCE[{source_match_col}] ↔ TARGET[{target_match_col}]")
                
                # Get population rules
                population_rules = self.get_population_rules(target_file.name, target_headers, source_file.name, source_headers)
                if not population_rules:
                    return False
            
            # Display final mapping
            print(f"\n🔗 Final Population Rules:")
            for rule in population_rules:
                print(f"   TARGET[{rule['target_col']}] ← SOURCE[{rule['source_col']}]")
            
            print(f"\n💡 Note: Only BLANK fields in target will be updated, existing data will be skipped")
            
            # Confirm before proceeding
            confirm = input("\n🚀 Proceed with matching and population? (y/n/restart): ").strip().lower()
            if confirm in ['restart', 'back']:
                print("🔄 Restarting from file selection...")
                continue
            elif confirm in ['y', 'yes']:
                result_file = self.perform_vlookup_with_population(
                    source_file, target_file, source_match_col, target_match_col, population_rules)
                    
                if result_file:
                    print(f"\n🎉 Matching and population completed successfully!")
                    print(f"📁 Backup: {backup_file}")
                    print(f"📊 Results: {result_file}")
                    
                    # Offer to save as favorite (only if manual mapping)
                    if not favorite_name:
                        self.save_mapping_as_favorite(source_match_col, target_match_col, population_rules)
                    
                    # Move processed files to processed folder
                    print(f"\n📂 Moving processed files to processed folder...")
                    moved_files = self.move_files_to_processed([source_file, target_file])
                    
                    print(f"\n✅ Workflow completed successfully!")
                    print(f"📁 Original files backed up and moved to processed/")
                    if self.monitor_mode:
                        print(f"👀 Continuing to monitor for new files...")
                    return True
                        
                else:
                    print(f"⚠️ No updates were made")
                    # Move files anyway since they were processed
                    self.move_files_to_processed([source_file, target_file])
                    return False
            else:
                print("👋 Operation cancelled by user")
                return False

    def perform_vlookup(self, file1_path, file2_path, match_col1, match_col2):
        """Perform VLOOKUP-style matching between files"""
        print(f"\n📊 Performing VLOOKUP...")
        print(f"   Matching: {file1_path.name}[{match_col1}] ↔ {file2_path.name}[{match_col2}]")
        
        try:
            # Read both files
            if file1_path.suffix.lower() == '.csv':
                df1 = pd.read_csv(file1_path)
            else:
                df1 = pd.read_excel(file1_path)
                
            if file2_path.suffix.lower() == '.csv':
                df2 = pd.read_csv(file2_path)
            else:
                df2 = pd.read_excel(file2_path)
            
            print(f"   📄 File 1: {len(df1)} rows")
            print(f"   📄 File 2: {len(df2)} rows")
            
            # Perform the merge/join
            merged_df = df1.merge(df2, left_on=match_col1, right_on=match_col2, how='inner', suffixes=('_file1', '_file2'))
            
            matches_found = len(merged_df)
            print(f"   ✅ Found {matches_found} matches")
            
            if matches_found > 0:
                # Save result
                timestamp = self.get_timestamp()
                output_file = self.output_dir / f"merged_{timestamp}.csv"
                merged_df.to_csv(output_file, index=False)
                print(f"   💾 Results saved: {output_file}")
                
                # Show preview
                print(f"\n📋 Preview of merged data (first 5 rows):")
                print(merged_df.head().to_string())
                
                return output_file
            else:
                print("   ⚠️  No matching records found")
                return None
                
        except Exception as e:
            print(f"❌ Error during VLOOKUP: {e}")
            return None
    
    def run(self):
        """Main agent execution with monitoring and one-time modes"""
        if self.monitor_mode:
            return self.run_monitor_mode()
        else:
            return self.run_one_time_mode()
    
    def run_monitor_mode(self):
        """Run in continuous monitoring mode"""
        print("🤖 Agent MarryMe v1.1 - Monitor Mode")
        print(f"👀 Monitoring: {self.monitor_path}")
        self.logger.info("Agent MarryMe v1.1 started in monitor mode")
        
        # Start file system monitoring
        if not self.start_monitoring():
            return False
        
        try:
            # Keep the process running
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n👋 Shutting down Agent MarryMe...")
            self.stop_monitoring()
            self.logger.info("Agent MarryMe stopped by user")
            return True
        except Exception as e:
            error_msg = f"Monitoring error: {e}"
            print(f"❌ {error_msg}")
            self.logger.error(error_msg)
            self.stop_monitoring()
            return False
    
    def run_one_time_mode(self):
        """Run in one-time processing mode (original behavior)"""
        print("🤖 Agent MarryMe v1.1 - One-Time Mode")
        print(f"👀 Checking: {self.monitor_path}")
        self.logger.info("Agent MarryMe v1.1 started in one-time mode")
        
        while True:  # Main restart loop
            # Scan for files
            files = self.scan_files()
            
            if len(files) == 0:
                print("⏳ No files found. Drop files in the monitored directory and run again.")
                print("💡 Or try: python agent_mm.py --monitor  (for continuous monitoring)")
                return False
            elif len(files) == 1:
                print(f"📄 Found 1 file: {files[0].name}")
                print("⏳ Need 2 files to perform matching. Add another file and run again.")
                print("💡 Or try: python agent_mm.py --monitor  (for continuous monitoring)")
                return False
            else:
                print(f"📄 Found {len(files)} files!")
            
            # Display file information
            self.display_file_info(files)
            
            # Create backup FIRST (before any processing)
            backup_file = self.create_backup(files)
            if not backup_file:
                print("❌ Cannot proceed without successful backup")
                return False
            
            # If we have exactly 2 files, proceed with enhanced workflow
            if len(files) == 2:
                result = self.run_workflow_for_files(files, backup_file)
                if result:
                    print(f"\n✅ Agent MarryMe v1.1 completed successfully!")
                    print(f"🔄 Ready for next batch of files!")
                return result
            else:
                print(f"\n⚠️  Found {len(files)} files. Agent works best with exactly 2 files.")
                print("💡 Consider moving extra files or processing in pairs.")
                return False

if __name__ == "__main__":
    import argparse
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Agent MarryMe - File Matching & Merging Agent')
    parser.add_argument('--monitor', '-m', action='store_true', 
                       help='Run in continuous monitoring mode (watches for file uploads)')
    parser.add_argument('--version', '-v', action='version', version='Agent MarryMe v1.1')
    
    args = parser.parse_args()
    
    # Create and run agent
    agent = AgentMarryMe(monitor_mode=args.monitor)
    agent.run()