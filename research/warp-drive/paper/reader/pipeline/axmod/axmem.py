"""import to stop this process (exit 86) if its resident set exceeds WPAX_MEMCAP_MB (default 2400): the brief's 2.5 GB
(after WP-CPF's memguard.py)"""
import os, threading, time, sys
CAP = int(os.environ.get('WPAX_MEMCAP_MB', '2400'))
def _watch():
    while True:
        try:
            for l in open('/proc/self/status'):
                if l.startswith('VmRSS'):
                    if int(l.split()[1]) // 1024 > CAP:
                        sys.stderr.write('axmem: VmRSS above %d MB, exiting\n' % CAP); sys.stderr.flush()
                        os._exit(86)
        except Exception:
            pass
        time.sleep(0.2)
threading.Thread(target=_watch, daemon=True).start()
