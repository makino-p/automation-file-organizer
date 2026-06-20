"""
File Organization and Analysis Automation Tool

This script generates a test directory structure with various file types and analyzes them to detect duplicates,
categorize by type/date, analyze sizes, and generate organization plans and reports.

Features:
- Generates a realistic test directory with 100+ files across multiple categories
- Collects file metadata including MD5 hashes for duplicate detection
- Analyzes file distribution by type, size, and date
- Generates comprehensive CSV reports
- Calculates duplicate file waste and other statistics
"""

import os
import shutil
import hashlib
import random
from datetime import datetime, timedelta
from typing import List, Dict, Tuple, Any, DefaultDict
from collections import defaultdict
import json
import pandas as pd

def generate_test_files(base_dir='test_files'):
    """Generate a test directory structure with various file types."""
    if os.path.exists(base_dir):
        shutil.rmtree(base_dir)
    os.makedirs(base_dir)

    subdirs = ['docs', 'scripts', 'data', 'logs', 'misc']
    for subdir in subdirs:
        os.makedirs(os.path.join(base_dir, subdir), exist_ok=True)

    generate_csv_files(base_dir)
    generate_json_files(base_dir)
    generate_txt_files(base_dir)
    generate_xlsx_files(base_dir)
    generate_log_files(base_dir)
    generate_py_files(base_dir)
    generate_other_files(base_dir)

def generate_csv_files(base_dir):
    samples = [
        pd.DataFrame({'Name': ['Alice', 'Bob'], 'Age': [25, 30]}),
        pd.DataFrame({'Product': ['Apple', 'Banana'], 'Price': [1.99, 0.99]}),
        pd.DataFrame({'Date': ['2023-01-01', '2023-01-02'], 'Sales': [100, 150]}),
        pd.DataFrame({'ID': [1, 2], 'Value': ['A', 'B']}),
        pd.DataFrame({'City': ['New York', 'Los Angeles'], 'Population': [8419000, 3971000]})
    ]
    for i in range(30):
        sample = samples[i % 5]
        filename = f'csv_file_{i:02d}.csv'
        subdir = random.choice(['', 'data', 'docs', 'misc'])
        filepath = os.path.join(base_dir, subdir, filename)
        sample.to_csv(filepath, index=False)

def generate_json_files(base_dir):
    samples = [
        {'name': 'Alice', 'age': 25},
        {'product': 'Apple', 'price': 1.99},
        {'date': '2023-01-01', 'sales': 100},
        {'id': 1, 'value': 'A'},
        {'city': 'New York', 'population': 8419000}
    ]
    for i in range(20):
        sample = samples[i % 5]
        filename = f'json_file_{i:02d}.json'
        subdir = random.choice(['', 'data', 'docs', 'misc'])
        filepath = os.path.join(base_dir, subdir, filename)
        with open(filepath, 'w') as f:
            json.dump(sample, f, indent=2)

def generate_txt_files(base_dir):
    samples = [
        "Lorem ipsum dolor sit amet.",
        "Consectetur adipiscing elit.",
        "Sed do eiusmod tempor incididunt."
    ]
    for i in range(15):
        sample = samples[i % 3]
        filename = f'text_file_{i:02d}.txt'
        subdir = random.choice(['', 'docs', 'misc'])
        filepath = os.path.join(base_dir, subdir, filename)
        with open(filepath, 'w') as f:
            f.write(sample * 5)

def generate_xlsx_files(base_dir):
    from openpyxl import Workbook
    for i in range(10):
        filename = f'excel_file_{i:02d}.xlsx'
        subdir = random.choice(['', 'data', 'docs'])
        filepath = os.path.join(base_dir, subdir, filename)
        wb = Workbook()
        wb.save(filepath)

def generate_log_files(base_dir):
    log_template = "{timestamp} [{level}] {message}\n"
    levels = ['INFO', 'DEBUG', 'WARNING', 'ERROR']
    messages = [
        "User login successful",
        "Connection timeout",
        "Database query executed",
        "Permission denied",
        "System reboot initiated"
    ]
    for i in range(10):
        filename = f'server_log_{i}.log'
        subdir = random.choice(['', 'logs'])
        filepath = os.path.join(base_dir, subdir, filename)
        with open(filepath, 'w') as f:
            for _ in range(50):
                timestamp = datetime.now() - timedelta(seconds=random.randint(0, 86400))
                level = random.choice(levels)
                message = random.choice(messages)
                line = log_template.format(
                    timestamp=timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                    level=level,
                    message=message
                )
                f.write(line)

def generate_py_files(base_dir):
    code_samples = [
        "print('Hello from Python script')\n",
        "def main():\n    print('Main function')\nif __name__ == '__main__':\n    main()\n",
        "import os\nprint('Current directory:', os.getcwd())\n",
        "for i in range(5):\n    print(f'Iteration {i}')\n"
    ]
    for i in range(8):
        filename = f'script_{i}.py'
        subdir = random.choice(['', 'scripts'])
        filepath = os.path.join(base_dir, subdir, filename)
        with open(filepath, 'w') as f:
            f.write(random.choice(code_samples))

def generate_other_files(base_dir):
    other_exts = ['.pdf', '.xml', '.html', '.css', '.js', '.docx', '.jpg']
    xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<root>
    <item id="1">Sample XML</item>
</root>"""
    html_content = "<html><body><h1>Test Page</h1></body></html>"
    css_content = "body { font-family: Arial; }"
    js_content = "console.log('Page loaded');"
    sample_texts = [xml_content, html_content, css_content, js_content]

    for i in range(7):
        ext = other_exts[i % len(other_exts)]
        subdir = random.choice(['', 'docs', 'misc'])
        filename = f'other_file_{i}{ext}'
        filepath = os.path.join(base_dir, subdir, filename)

        if ext == '.pdf':
            with open(filepath, 'wb') as f:
                pass
        elif ext in ['.xml', '.html', '.css', '.js']:
            with open(filepath, 'w') as f:
                f.write(sample_texts[i % len(sample_texts)])
        elif ext == '.docx':
            with open(filepath, 'w') as f:
                pass
        elif ext == '.jpg':
            with open(filepath, 'wb') as f:
                pass
        else:
            with open(filepath, 'w') as f:
                f.write(f"Placeholder content for {ext}")

class FileOrganizer:
    def __init__(self, base_dir):
        self.base_dir = base_dir

    def scan_directory(self) -> List[Dict[str, Any]]:
        files = []
        for root, _, filenames in os.walk(self.base_dir):
            for filename in filenames:
                filepath = os.path.join(root, filename)
                try:
                    metadata = self.get_file_metadata(filepath)
                    files.append(metadata)
                except Exception as e:
                    print(f"Error processing {filepath}: {e}")
        return files

    def get_file_metadata(self, filepath) -> Dict[str, Any]:
        stat = os.stat(filepath)
        md5_hash = self.calculate_md5(filepath)
        return {
            'path': filepath,
            'size': stat.st_size,
            'extension': os.path.splitext(filepath)[1].lower(),
            'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
            'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            'md5_hash': md5_hash
        }

    def calculate_md5(self, filepath: str, chunk_size: int = 8192) -> str:
        hash_md5 = hashlib.md5()
        try:
            with open(filepath, "rb") as f:
                for chunk in iter(lambda: f.read(chunk_size), b""):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except Exception as e:
            print(f"Error reading {filepath} for MD5: {e}")
            return None

    def detect_duplicates(self, files: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        hash_map = defaultdict(list)
        for file in files:
            hash_val = file['md5_hash']
            if hash_val:
                hash_map[hash_val].append(file)
        return {k: v for k, v in hash_map.items() if len(v) > 1}

    def categorize_by_type(self, files: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        type_mapping = {
            '.csv': 'CSV Files',
            '.json': 'JSON Files',
            '.txt': 'Text Files',
            '.xlsx': 'Excel Files',
            '.log': 'Log Files',
            '.py': 'Python Scripts',
            '.pdf': 'PDF Documents',
            '.xml': 'XML Files',
            '.html': 'HTML Files',
            '.css': 'CSS Files',
            '.js': 'JavaScript Files',
            '.docx': 'Word Documents',
            '.jpg': 'Image Files'
        }
        categories = defaultdict(list)
        for file in files:
            ext = file['extension']
            category = type_mapping.get(ext, 'Other Files')
            categories[category].append(file)
        return categories

    def categorize_by_date(self, files: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        categories = defaultdict(list)
        for file in files:
            modified = datetime.fromisoformat(file['modified'])
            year_month = f"{modified.year}-{modified.month:02d}"
            categories[year_month].append(file)
        return categories

    def analyze_sizes(self, files: List[Dict[str, Any]]) -> pd.DataFrame:
        data = []
        for file in files:
            data.append({
                'path': file['path'],
                'size': file['size'],
                'extension': file['extension'],
                'size_category': self._get_size_category(file['size'])
            })
        return pd.DataFrame(data)
    
    def _get_size_category(self, size: int) -> str:
        if size == 0:
            return 'Empty'
        elif size < 1024:
            return '0-1KB'
        elif size < 10 * 1024:
            return '1KB-10KB'
        elif size < 100 * 1024:
            return '10KB-100KB'
        elif size < 1024 * 1024:
            return '100KB-1MB'
        else:
            return '1MB+'

    def organize_plan(self, files: List[Dict[str, Any]], strategy: str = 'by_type') -> List[Tuple[str, str]]:
        plan = []
        if strategy == 'by_type':
            categories = self.categorize_by_type(files)
            for category, file_list in categories.items():
                for file_info in file_list:
                    src = file_info['path']
                    dest_dir = os.path.join('organized_by_type', category)
                    dest = os.path.join(dest_dir, os.path.basename(src))
                    plan.append((src, dest))
        elif strategy == 'by_date':
            date_groups = self.categorize_by_date(files)
            for date, file_list in date_groups.items():
                for file_info in file_list:
                    src = file_info['path']
                    dest_dir = os.path.join('organized_by_date', date)
                    dest = os.path.join(dest_dir, os.path.basename(src))
                    plan.append((src, dest))
        else:
            raise ValueError(f"Unknown strategy: {strategy}")
        return plan

    def generate_report(self, files: List[Dict[str, Any]], duplicates: Dict[str, List[Dict[str, Any]]]) -> None:
        inventory_df = pd.DataFrame(files)
        inventory_df.to_csv('file_inventory.csv', index=False)

        duplicate_records = []
        for hash_key, file_list in duplicates.items():
            for file_info in file_list:
                duplicate_records.append({
                    'hash': hash_key,
                    'path': file_info['path'],
                    'size': file_info['size'],
                    'modified': file_info['modified']
                })
        duplicates_df = pd.DataFrame(duplicate_records)
        duplicates_df.to_csv('duplicates_report.csv', index=False)

        plan = self.organize_plan(files, strategy='by_type')
        plan_df = pd.DataFrame(plan, columns=['source', 'destination'])
        plan_df.to_csv('organization_plan.csv', index=False)

        size_analysis_df = self.analyze_sizes(files)
        size_analysis_df.to_csv('size_analysis.csv', index=False)

def format_size(bytes_size: int) -> str:
    if bytes_size < 0:
        return "0B"
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    unit_index = 0
    while bytes_size >= 1024 and unit_index < len(units) - 1:
        bytes_size /= 1024
        unit_index += 1
    return f"{bytes_size:.1f} {units[unit_index]}"

def calculate_duplicate_waste(duplicates: Dict[str, List[Dict[str, Any]]]) -> int:
    waste = 0
    for hash_key, file_list in duplicates.items():
        if len(file_list) > 1:
            waste += sum(f['size'] for f in file_list[1:])
    return waste

def main():
    print("── FILE ORGANIZATION TOOL ──")
    print("Generating test directory structure...")
    generate_test_files()
    print("Test directory generated successfully.")

    print("\nScanning directory and collecting metadata...")
    organizer = FileOrganizer('test_files')
    files = organizer.scan_directory()
    print(f"Found {len(files)} files.")

    print("\nDetecting duplicate files...")
    duplicates = organizer.detect_duplicates(files)
    duplicate_count = sum(len(file_list) for file_list in duplicates.values())
    print(f"Found {duplicate_count} duplicate files across {len(duplicates)} groups.")

    print("\nGenerating reports...")
    organizer.generate_report(files, duplicates)
    print("Reports generated successfully.")

    print("\n── SUMMARY ──")
    total_files = len(files)
    total_size = sum(f['size'] for f in files)
    formatted_size = format_size(total_size)
    duplicate_waste = calculate_duplicate_waste(duplicates)
    formatted_waste = format_size(duplicate_waste)

    print(f"Total files processed: {total_files}")
    print(f"Total directory size: {formatted_size}")
    print(f"Duplicate files waste: {formatted_waste}")

    print("\nFiles by type:")
    files_by_type = organizer.categorize_by_type(files)
    for category, file_list in files_by_type.items():
        print(f"{category}: {len(file_list)}")

    print("\nTop 5 largest files:")
    largest_files = sorted(files, key=lambda x: x['size'], reverse=True)[:5]
    for file in largest_files:
        print(f"{file['path']} - {format_size(file['size'])}")

if __name__ == '__main__':
    main()