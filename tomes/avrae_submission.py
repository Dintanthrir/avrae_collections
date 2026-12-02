import json
import argparse
import os
import pathlib
import re

parser = argparse.ArgumentParser(
  description="generate files from a tome for submission to Avrae"
)
parser.add_argument("-f", "--file", help="Tome JSON dump.")
args = parser.parse_args()

dir = pathlib.Path(args.file).stem
try:
  os.mkdir(dir)
except FileExistsError:
  pass

with open(args.file) as tome_file:
  tome_json = json.load(tome_file)
  for spell in tome_json.get('data', {}).get('spells', []):
    file_name = re.sub(
      r'[\\/:*?"<>|]',
      '_',
      f"""{spell['name']}.json"""
    )
    with open(pathlib.Path(dir, file_name), mode='w') as spell_file:
      json.dump(spell, spell_file, indent=2)
    print(pathlib.Path(dir, file_name))
