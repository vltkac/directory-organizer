import argparse
import os
import re
import shutil
import datetime
import json
from collections import defaultdict


def get_args():
    parser = argparse.ArgumentParser()

    parser.add_argument('path', type=str, help='Path to this directory')
    parser.add_argument('--sort_by_type', action='store_true', default=False, help='Sort files in this directory by extensions in separate subfolders')
    parser.add_argument('--remove_empty', action='store_true', default=False, help='Removes empty folders in this directory')
    parser.add_argument('--log', action='store_true', default=True, help='Path to the file with logs')

    return parser.parse_args()


def main():
    args = get_args()

    path = args.path
    sort_files = args.sort_by_type
    remove_empty = args.remove_empty
    show_path_to_logs = args.log

    logs_and_json_dir = os.getcwd()

    os.chdir(path)
    absolute_path = os.path.abspath(path)

    data_json = defaultdict(int)

    file_timestamp_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    if sort_files:
        all_files = list(filter(lambda dir_element: os.path.isfile(dir_element), os.listdir(path)))

        for file in all_files:
            extension_pattern = r'\.[a-z]+\b'
            extension = re.search(extension_pattern, file).group()
            folder_name = extension + '_files'

            if not (os.path.exists(folder_name) and os.path.isdir(folder_name)):
                os.mkdir(folder_name)

            shutil.move(file, folder_name)

            with open(f'{logs_and_json_dir}\\cleaner_{file_timestamp_str}.log', 'a', encoding='utf-8') as f:
                f.write(f'[{datetime.datetime.now().strftime("%H:%M:%S")}] {file} was moved from {absolute_path} to {os.path.abspath(folder_name)}\n')

            data_json['moved_files'] += 1

        print('Files were successfully sorted by extensions in subfolders.\n')

    if remove_empty:
        all_directories = list(filter(lambda dir_element: os.path.isdir(dir_element), os.listdir(path)))

        for directory in all_directories:
            if not os.listdir(directory):
                os.rmdir(directory)
                with open(f'{logs_and_json_dir}\\cleaner_{file_timestamp_str}.log', 'a', encoding='utf-8') as f:
                    f.write(f'[{datetime.datetime.now().strftime("%H:%M:%S")}] {os.path.abspath(directory)} was deleted because it was empty\n')

                data_json['removed_empty_folders'] += 1

        print('Empty folders were removed.\n')

    if show_path_to_logs:
        if os.path.exists(f'{logs_and_json_dir}\\cleaner_{file_timestamp_str}.log'):
            print(f'[LOG FILES] {logs_and_json_dir}\\cleaner_{file_timestamp_str}.log')
        else:
            print('Logs were not registered.\n')

    data_json = dict(data_json)
    data_json.update({'directory_name': absolute_path})

    if data_json:
        with open(f'{logs_and_json_dir}\\cleaner_{file_timestamp_str}.json', 'w', encoding='utf-8') as f:
            json.dump(data_json, f, indent=4, ensure_ascii=False)

        print(f'{logs_and_json_dir}\\cleaner_{file_timestamp_str}.json was created')


if __name__ == '__main__':
    main()