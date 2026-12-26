"""Optional tool-less quick-connect for 2026. Invoke after mj_forward, before stepping."""

import numpy as np
import mujoco as mj


def connect(m, d, rod, head):
    """Latch an aligned, slow-moving plug. Refuse an occupied connector or pose jump."""
    i = m.equality("couple_" + rod + "_" + head).id
    rid, hid = m.body(rod).id, m.body(head).id
    if any(
        m.eq_obj1id[k] == rid or m.eq_obj2id[k] == hid
        for k in np.flatnonzero(d.eq_active)
    ):
        return False
    a = d.site(rod + "_plug")
    b = d.site(head + "_socket")
    if np.linalg.norm(a.xpos - b.xpos) > 0.002 or np.trace(
        a.xmat.reshape(3, 3).T @ b.xmat.reshape(3, 3)
    ) < 1 + 2 * np.cos(0.07):
        return False
    v = []
    for site in [a, b]:
        u = np.zeros(6)
        mj.mj_objectVelocity(m, d, mj.mjtObj.mjOBJ_SITE, site.id, u, 0)
        v.append(u)
    if np.linalg.norm((v[1] - v[0])[3:]) > 0.1 or np.linalg.norm((v[1] - v[0])[:3]) > 1:
        return False
    d.eq_active[i] = 1
    return True


def release(m, d, rod, head):
    d.eq_active[m.equality("couple_" + rod + "_" + head).id] = 0
