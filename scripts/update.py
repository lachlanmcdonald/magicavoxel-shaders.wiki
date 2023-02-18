#!/usr/bin/env python3

# Copyright (c) 2023 Lachlan McDonald
# This work is licensed under the MIT License (MIT)
# https://github.com/lachlanmcdonald/magicavoxel-shaders

from os import path, listdir
from pybars import Compiler
from copy import deepcopy
import yaml
import re

BASE_DIR = path.abspath(path.dirname(path.dirname(__file__)))
DATA_DIR = path.join(BASE_DIR, 'data')
IMAGE_BASE_URL = 'https://s3.amazonaws.com/misc.lachlanmcdonald.com/magicavoxel-shaders'

# Load YAML data
YAML_DATA = {}
SEEN_YAML_DATA = []

# LIST template marker pattern
LIST_PATTERN = re.compile(r"""
	[\s\n]*<!--\s+LIST\s+    # Start of marker
	([a-z0-9_]+)             # YAML file
	\s+                      # Mandatory whitespace
	(\d+)                    # Width of image preview
	\s+-->                   # End of marker
	.*?                      # HTML
	<!--\s+END\s+-->[\s\n]*  # END marker
""", re.DOTALL + re.VERBOSE + re.IGNORECASE)

# SAMPLE table template
SAMPLE_PATTERN = re.compile(r"""
	[\s\n]*<!--\s+SAMPLE\s+  # Start of marker
	([a-z0-9_]+)             # YAML file
	\s+                      # Mandatory whitespace
	([a-z0-9_]+)             # Dictionary key in YAML
	\s+                      # Mandatory whitespace
	(\d+)                    # Items per row
	\s+-->                   # End of marker
	.*?                      # HTML
	<!--\s+END\s+-->[\s\n]*  # END marker
""", re.DOTALL + re.VERBOSE + re.IGNORECASE)

# Extract headings
HEADING_PATTERN = re.compile(r"""
	^      # Start of line
	(\#+)  # Depth of header
	\s*    # Ignore any whitespace
	(.+)$  # Match to end of line
""", re.VERBOSE + re.MULTILINE)

# Pattern to identify existing TOC
TOC_PATTERN = re.compile(r"""
	<!--\s+TOC\s+-->        # Marker
	.*?                     # HTML
	<!--\s+END\s+-->[\s\n]* # END marker
""", re.DOTALL + re.VERBOSE + re.IGNORECASE)

# Pattern to identify sidebar links
SIDEBAR_PATTERN = re.compile(r"""
	[\s\n]*<!--\s+SIDEBAR\s+-->  # Marker
	.*?                          # HTML
	<!--\s+END\s+-->[\s\n]*      # END marker
""", re.DOTALL + re.VERBOSE + re.IGNORECASE)

# Pattern to identify download links
DW_PATTERN = re.compile(r"""
	[\s\n]*<!--\s+DW\s+  # Start of marker
	([a-z0-9_]+)             # YAML file
	\s+-->                   # End of marker
	.*?                      # HTML
	<!--\s+END\s+-->[\s\n]*  # END marker
""", re.DOTALL + re.VERBOSE + re.IGNORECASE)

# Template compiler
compiler = Compiler()

with open(path.join(BASE_DIR, 'templates', 'list.hbs')) as f:
	LIST_TEMPLATE = compiler.compile(f.read().strip())

with open(path.join(BASE_DIR, 'templates', 'sample.hbs')) as f:
	SAMPLES_TEMPLATE = compiler.compile(f.read().strip())

with open(path.join(BASE_DIR, 'templates', 'sidebar.hbs')) as f:
	SIDEBAR_TEMPLATE = compiler.compile(f.read().strip())

with open(path.join(BASE_DIR, 'templates', 'dw_links.hbs')) as f:
	DW_LINK_TEMPLATE = compiler.compile(f.read().strip())

# Load YAML
print("=> Reading YAML")
for file_name in listdir(DATA_DIR):
	if path.splitext(file_name)[1] == '.yml':
		print("   {}".format(file_name))

		with open(path.join(DATA_DIR, file_name), 'r') as file_handle:
			k = path.splitext(path.basename(file_name))[0]
			YAML_DATA[k] = yaml.safe_load(file_handle)


def chunks(j, n):
	for i in range(0, len(j), n):
		yield j[i:i + n]


def list_repl(match):
	yaml_file = match.group(1)
	width = match.group(2)
	assert yaml_file in YAML_DATA, '{} not in data ({})'.format(yaml_file, f)

	data = YAML_DATA[yaml_file]
	SEEN_YAML_DATA.append(yaml_file)

	for row in data:
		if 'sub_yaml' in row:
			sub_yaml = row['sub_yaml']
			assert sub_yaml in YAML_DATA, '{} not in data'.format(sub_yaml)
			row['sublinks'] = YAML_DATA[sub_yaml]

	contents = LIST_TEMPLATE({
		'image_base': IMAGE_BASE_URL,
		'args': ' '.join(['LIST', yaml_file, width]),
		'items': data,
		'width': width
	}).strip()
	return '\n\n' + contents + '\n\n'


def arg_sample_repl(match):
	yaml_file = match.group(1)
	key = match.group(2)
	per_row = int(match.group(3))
	assert yaml_file in YAML_DATA, '"{}" not in data ("{}")'.format(yaml_file, f)
	assert key in YAML_DATA[yaml_file], '"{}" not in data ("{}")'.format(key, yaml_file)

	data = YAML_DATA[yaml_file][key]
	SEEN_YAML_DATA.append(yaml_file)

	contents = SAMPLES_TEMPLATE({
		'image_base': IMAGE_BASE_URL,
		'args': ' '.join(['SAMPLE', yaml_file, key, str(per_row)]),
		"has_value_label": any([ 'value' in j or 'label' in j for j in data]),
		"has_text": any([ 'raw' in j or 'text' in j for j in data]),
		'rows': list(chunks(data, per_row)),
		'width': re.sub(r'\.?0+%$', '%', "{:.2f}%".format(100 / per_row))
	}).strip()
	return '\n\n' + contents + '\n\n'

def sidebar_repl(_matches):
	def parse(key, indent: 0):
		assert key in YAML_DATA
		data = YAML_DATA[key]

		temp = []
		for row in data:
			temp.append({
				'label': row['heading'],
				'href': row['href'],
				'indent': '  ' * indent
			})

			if 'sub_yaml' in row and row['sub_yaml'] in YAML_DATA:
				sub_data = YAML_DATA[row['sub_yaml']]

				for sub_row in sub_data:
					temp.append({
						'label': sub_row['heading'],
						'href': sub_row['href'],
						'indent': '  ' * (indent + 1)
					})
		return temp

	brushes = parse('list_brushes', 1)
	primitives = parse('list_primitives', 1)
	volumes = parse('list_volumes', 1)

	contents = SIDEBAR_TEMPLATE({
		'items': [
			{"label": 'Home', 'href': 'home'},
			{"label": 'Brush Shaders', 'href': 'Brush-Shaders'},
			*brushes,
			{"label": 'Primitive Brush Shaders', 'href': 'Brush-Shaders'},
			*primitives,
			{"label": 'Volume Shaders', 'href': 'Volume-Shaders'},
			*volumes,
			{"label": 'Commands', 'href': 'Commands'},
			{"label": 'Terms', 'href': 'terms'},
			{"label": 'Shaders in MagicaVoxel', 'href': 'Shaders-in-MagicaVoxel'},
		]
	}).strip()
	return '\n\n' + contents + '\n\n'

def dw_link_repl(match):
	yaml_file = match.group(1)
	assert yaml_file in YAML_DATA, '"{}" not in data ("{}")'.format(yaml_file, f)
	assert 'shaders' in YAML_DATA[yaml_file], '"{}" not in data ("{}")'.format('shaders', yaml_file)

	SEEN_YAML_DATA.append(yaml_file)

	shaders = []
	for name in YAML_DATA[yaml_file]["shaders"]:
		fix_name = re.sub(r'[\/\\]+', '/', name)

		shaders.append({
			"name": fix_name,
			"url": "https://raw.githubusercontent.com/lachlanmcdonald/magicavoxel-shaders/master/shader/%s.txt" % fix_name
		})

	contents = DW_LINK_TEMPLATE({
		'args': ' '.join(['DW', yaml_file]),
		'shaders': shaders,
	}).strip()
	return '\n\n' + contents + '\n\n'


# Process markdown files
for f in listdir(BASE_DIR):
	if path.splitext(f)[1] == '.md':
		with open(f, 'r') as h:
			contents = h.read()

			# Templates
			new_contents = LIST_PATTERN.sub(list_repl, contents)
			new_contents = SAMPLE_PATTERN.sub(arg_sample_repl, new_contents)
			new_contents = DW_PATTERN.sub(dw_link_repl, new_contents)

			# Sidebar
			new_contents = SIDEBAR_PATTERN.sub(sidebar_repl, new_contents)

			# TOC
			headings = HEADING_PATTERN.findall(new_contents)
			existing_toc = TOC_PATTERN.findall(new_contents)
			toc = ['<!-- TOC -->']

			if existing_toc and headings:
				base_depth = min([len(depth) for depth, _ in headings])

				for depth, heading in headings:
					indentation = '  ' * (len(depth) - base_depth)
					anchor = re.sub('\s', '-', re.sub('[^\w\d\s]', '', heading.strip())).lower()

					temp = '{}- [{}](#{})'.format(indentation, heading.strip(), anchor)
					toc.append(temp)

				toc = '\n'.join(toc) + '\n<!-- END -->\n\n'
				new_contents = new_contents.replace(existing_toc[0], toc, 1)

		with open(f, 'w') as h:
			h.write(new_contents.strip() + '\n')

# Check for unused YAML files
for x in YAML_DATA.keys():
	if x not in SEEN_YAML_DATA:
		print("=> Data not used: {}".format(x))
