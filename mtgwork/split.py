# -*- coding: utf-8 -*-
"""section0.xml 의 맨 바깥 <hp:p> 들을 깊이를 세어 쪼갠다."""
import re

def top_paras(xml, start, end):
    out, depth, a = [], 0, None
    for m in re.finditer(r'<hp:p[ >]|</hp:p>', xml[start:end]):
        if m.group(0) != '</hp:p>':
            if depth == 0:
                a = start + m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append((a, start + m.end()))
    return out
