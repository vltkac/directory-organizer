# Folder Cleaner / Organizer

## Description

A script for organizing folders: sorts files by extensions, removes empty directories, and creates a log and JSON file with information about the performed actions.

## Requirements

* Python 3.8+
* Standard library modules: `argparse`, `os`, `re`, `shutil`, `datetime`, `json`, `collections`

## Usage

```bash
python main.py PATH [--sort_by_type] [--remove_empty] [--log]
```

### Arguments

* `PATH` — the path to the folder to process (required)
* `--sort_by_type` — sort files by their extensions into separate subfolders
* `--remove_empty` — remove empty subfolders
* `--log` — display the path to the log file

## Examples

Sort files by extensions:

```bash
python main.py C:\Users\User\Downloads --sort_by_type
```

Remove empty folders:

```bash
python main.py C:\Users\User\Downloads --remove_empty
```

Sort files and remove empty folders at the same time:

```bash
python main.py C:\Users\User\Downloads --sort_by_type --remove_empty
```

## Logs and JSON

* The script creates a `cleaner_<timestamp>.log` file in the current working directory recording all actions
* The script creates a `cleaner_<timestamp>.json` file in the current working directory with information about the number of moved files, removed folders, and the absolute path of the processed directory

Timestamp format: `YYYY-MM-DD_HH-MM-SS`