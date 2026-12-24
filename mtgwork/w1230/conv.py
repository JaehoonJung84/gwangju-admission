# -*- coding: utf-8 -*-
"""한글을 한 번만 띄워 argv 의 (여는 파일, [저장할 파일:포맷]...) 을 처리한다."""
import os, sys, subprocess, time, win32com.client as W
T0 = time.time()
def log(m): print('%.1f %s' % (time.time()-T0, m), flush=True)

def pids():
    out = subprocess.run(['tasklist', '/fi', 'imagename eq hwp.exe', '/fo', 'csv', '/nh'],
                         capture_output=True, text=True, timeout=20).stdout
    got = set()
    for line in out.splitlines():
        parts = [p.strip('"') for p in line.split('","')]
        if len(parts) > 1 and parts[1].isdigit():
            got.add(int(parts[1]))
    return got

src = sys.argv[1]
jobs = [a.rsplit(':', 1) for a in sys.argv[2:]]
was = pids()
hwp = W.DispatchEx('HWPFrame.HwpObject')
mine = pids() - was
try:
    hwp.RegisterModule('FilePathCheckDLL', 'FilePathCheckerModule')
    hwp.XHwpWindows.Item(0).Visible = True
    log('open=%s' % hwp.Open(src, '', 'forceopen:true'))
    log('pages=%s' % hwp.PageCount)
    for path, fmt in jobs:
        log('%s=%s' % (fmt, hwp.SaveAs(path, fmt, '')))
except Exception as e:
    log('ERR %r' % (e,))
finally:
    for fn in (lambda: hwp.Clear(1), lambda: hwp.Quit()):
        try: fn()
        except Exception: pass
    del hwp
    left = mine & pids()
    for p in left:
        os.system('taskkill /f /pid %d >nul 2>&1' % p)
    if left: log('유령 %d개 정리' % len(left))
log('done')
