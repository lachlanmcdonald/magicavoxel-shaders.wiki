#!/usr/bin/env python3

# Copyright (c) 2023 Lachlan McDonald
# This work is licensed under the MIT License (MIT)
# https://github.com/lachlanmcdonald/magicavoxel-shaders

from os import path, listdir
import yaml
import json

BASE_DIR = path.dirname(path.dirname(__file__))
DATA_DIR = path.join(BASE_DIR, '..', 'data')

for fp in listdir(DATA_DIR):
	if path.splitext(fp)[1] == '.json':
		with open(path.join(DATA_DIR, fp), 'r') as fh:
			data = json.safe_load(fh)

		new_path = path.splitext(fp)[0] + '.yml'
		with open(path.join(DATA_DIR, new_path), 'w') as fh:
			yaml.safe_dump(data, fh, default_flow_style=False, allow_unicode=True)
