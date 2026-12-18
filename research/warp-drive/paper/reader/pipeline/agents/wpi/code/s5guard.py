"""S5 (WP-I): memory guard and resource record.  A daemon thread reads VmRSS from /proc/self/status every half second
and ends the process (exit code 70, message on stderr) before it passes the limit (default 2.4 GB, under the brief's
2.5 GB).  usage() returns CPU seconds and VmHWM for the outputs."""
import os, sys, threading, time, resource

LIMIT_MB = float(os.environ.get('S5_MEM_LIMIT_MB', '2400'))


def _status(key):
    try:
        with open('/proc/self/status') as f:
            for line in f:
                if line.startswith(key + ':'):
                    return int(line.split()[1]) / 1024.0
    except OSError:
        pass
    return 0.0


def start(limit_mb=None, period=0.5):
    lim = LIMIT_MB if limit_mb is None else limit_mb
    def run():
        while True:
            rss = _status('VmRSS')
            if rss > lim:
                sys.stderr.write('S5 memory guard: VmRSS %.0f MB > %.0f MB, stopping\n' % (rss, lim))
                sys.stderr.flush()
                os._exit(70)
            time.sleep(period)
    t = threading.Thread(target=run, daemon=True)
    t.start()
    return t


def usage():
    r = resource.getrusage(resource.RUSAGE_SELF)
    return dict(cpu_s=round(r.ru_utime + r.ru_stime, 1), VmHWM_MB=round(_status('VmHWM'), 1), VmRSS_MB=round(_status('VmRSS'), 1))
