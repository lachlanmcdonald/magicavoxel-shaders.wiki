#!/usr/bin/env python3

# Copyright (c) 2023 Lachlan McDonald
# This work is licensed under the MIT License (MIT)
# https://github.com/lachlanmcdonald/magicavoxel-shaders

from os import path, listdir
import re

BASE_DIR = path.abspath(path.dirname(path.dirname(__file__)))

SAMPLE_PATTERN = re.compile(r"""
	[\s\n]*<!--\s+SAMPLE\s+  # Start of marker
	([a-z0-9_]+)             # YAML file
""", re.DOTALL + re.VERBOSE + re.IGNORECASE)

# Process markdown files
for f in listdir(BASE_DIR):
	if path.splitext(f)[1] == '.md':
		contents = None
		new_contents = None

		with open(f, 'r', newline='\n') as file_handle:
			contents = file_handle.read()
			samples = set(SAMPLE_PATTERN.findall(contents))

			if len(samples) == 1:
				new_contents = contents + '\n'
				new_contents += '<!-- DW %s -->\n<!-- END -->\n\n' % list(samples)[0]

		if (contents != new_contents and new_contents is not None):
			with open(f, 'w', newline='\n') as file_handle:
				file_handle.write(new_contents.strip() + '\n')
