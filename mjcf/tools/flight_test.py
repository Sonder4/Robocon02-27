"""Reproducible, physics-only field checks. No GUI, no original Blender assets required."""

import argparse
import json
import math
from pathlib import Path

import mujoco as mj
import numpy as np

BASE = Path(__file__).resolve().parents[1]


def release(d, name, pos, velocity=(0, 0, 0), spin=(0, 0, 0), quat=(1, 0, 0, 0)):
    j = d.joint(name + "_joint")
    j.qpos[:] = [*pos, *quat]
    j.qvel[:] = [*velocity, *spin]
    return j


def fly(m, d, seconds, stride=1):
    for i in range(round(seconds / (stride * m.opt.timestep))):
        mj.mj_step(m, d, nstep=stride)
        yield d.time
    assert np.isfinite(d.qvel).all() and not d.warning.number.any(), d.warning.number


def flight2015(m, d):
    # Synthetic launch sweep, not an instrumented racket strike.
    starts = []
    angle = math.radians(33)
    for k, speed in enumerate([20, 25, 30, 35, 40, 45]):
        a = -(math.pi / 2 + angle)
        starts.append(
            release(
                d,
                f"shuttle_{k + 1:02}",
                [-6.655, -2.5 + k, 1.20],
                [speed * math.cos(angle), 0, speed * math.sin(angle)],
                quat=[math.cos(a / 2), 0, math.sin(a / 2), 0],
            )
        )
    x = np.zeros(len(starts)) + np.nan
    h = np.copy(x)
    ids = [m.body(f"shuttle_{i + 1:02}").id for i in range(len(starts))]
    ground = m.body("rc2015_field").id
    for t in fly(m, d, 2.4):
        # Record the actual first resolved contact with the court.
        hits = m.geom_bodyid[d.contact.geom] if d.ncon else np.empty((0, 2), dtype=int)
        direct = hits[np.any(hits == ground, axis=1)].ravel()
        for j, item in enumerate(starts):
            if np.isnan(h[j]) and item.qpos[0] > 0:
                h[j] = item.qpos[2]
            if np.isnan(x[j]) and ids[j] in direct and item.qpos[2] < 0.08:
                x[j] = item.qpos[0]
    assert np.isfinite(h).all() and np.nanmin(h) > 1.55 and 5.71 <= x[4] <= 6.17, (x, h)
    assert np.isfinite(x).all()
    return dict(
        speed_m_s=[20, 25, 30, 35, 40, 45],
        angle_deg=33,
        range_m=(x + 6.655).round(3).tolist(),
        net_height_m=h.round(3).tolist(),
        short_of_far_line_m=round(6.7 - x[4], 5),
    )


def flight2016(m, d):
    d.eq_active[m.equality("rotor_01_magnet").id] = False
    d.joint("rotor_01_joint").qvel[1] = -1.5
    for _ in fly(m, d, 0.30, 5):
        pass
    z = [d.joint(f"rotor_0{i}_joint").qpos[2] for i in [1, 2]]
    assert z[0] < 2.23 and abs(z[1] - 2.4) < 0.001
    return dict(released_z=z[0], latched_z=z[1])


def flight2017(m, d):
    # Simulate the FAQ's 12 mm bare plywood surface in a separate in-memory validation run.
    spec = mj.MjSpec.from_file(str(BASE / "2017" / "model.xml"))
    spec.worldbody.add_geom(
        type=mj.mjtGeom.mjGEOM_BOX,
        pos=[-3, -3, 0.006],
        size=[1.6, 0.6, 0.006],
        group=3,
        priority=1,
        condim=4,
        friction=[0.74, 0.003, 0],
        solref=[0.006, 1],
        solimp=[0.92, 0.98, 0.002, 0.5, 2],
    )
    a = spec.compile()
    b = mj.MjData(a)
    beach = [
        release(b, f"beach_0{i + 1}", [-4 + i, -3, height - 0.14 + 0.012])
        for i, height in enumerate([0.997, 1.0, 1.003])
    ]
    q = math.sqrt(0.5)
    item = release(
        b, "disc_001", [-6, 1, 1.25], [9.0, 0, 1.7], [0, 38.0, 0], [q, q, 0, 0]
    )
    peaks = np.zeros(3)
    top = 0
    for t in fly(a, b, 0.80):
        if t > 0.445:
            peaks = np.maximum(peaks, [v.qpos[2] + 0.14 - 0.012 for v in beach])
        top = max(top, item.qpos[0] + 6)
    assert np.all((peaks >= 0.50) & (peaks <= 0.60)), peaks
    assert top > 2
    return dict(top_rebound_m=peaks.round(5).tolist(), disc_dx_m=top)


def flight2018(m, d):
    b = release(d, "embroidered_01", [-3.26, -1.7, 2.283], [0, 6.2, 1.82])
    peak = 0
    z = None
    for _ in fly(m, d, 0.5):
        peak = max(peak, np.linalg.norm(d.joint("embroidered_01_flex0").qvel))
        if z is None and b.qpos[1] > 0:
            z = b.qpos[2]
    assert peak > 0.1 and z and abs(z - 2.379) < 0.32 and b.qpos[1] > 0.6
    return dict(ring_cross_z=z, tail_peak_rad_s=peak, end_y=b.qpos[1])


def flight2019(m, d):
    b = release(d, "shagai_01", [0.96, -3, 1.1], [1, 0.6, 1.1], [1.2, 1, 2])
    plate = release(
        d,
        "gerege_01",
        [-0.7, -3.4, 0.70],
        [0.25, 0.25, 0],
        [0, 0, 2],
        [2**-0.5, 2**-0.5, 0, 0],
    )
    for _ in fly(m, d, 1.4, 5):
        pass
    assert 0.12 < b.qpos[2] < 0.35 and 0.001 < plate.qpos[2] < 0.01
    return dict(shagai_end_z=b.qpos[2], token_end_z=plate.qpos[2])


def flight2020(m, d):
    t = release(d, "tee_01", [2.8, -1.2, 0.00002])
    b = release(d, "rugby_01", [2.8, -1.2, 0.216])
    for _ in fly(m, d, 0.3, 5):
        pass
    height = b.qpos[2]
    assert height > 0.19 and abs(t.qpos[2]) < 0.001
    b.qvel[:] = [1.2, 5, 4, 0, 9, 0]
    for _ in fly(m, d, 0.4, 5):
        pass
    assert b.qpos[1] > 0.2
    return dict(seated_z=height, kicked_dy=b.qpos[1] + 1.2)


def flight2021(m, d):
    b = release(d, "arrow_01", [0.35, 0, 1.69], quat=[0, 1, 0, 0])
    j = d.joint("pot_table_01_axis")
    k = d.joint("pot_table_03_axis")
    d.qfrc_applied[m.joint("pot_table_01_axis").dofadr[0]] = 8.0
    d.qfrc_applied[m.joint("pot_table_03_axis").dofadr[0]] = 2.0
    for _ in fly(m, d, 0.68, 5):
        pass
    nose = b.qpos[2] - 0.60
    assert 0.35 < nose < 0.4 and j.qpos[0] > 0.12 and abs(k.qpos[0]) < 0.015
    return dict(arrow_nose_z=nose, turn_8Nm_rad=j.qpos[0], turn_2Nm_rad=k.qpos[0])


def test(y):
    model = mj.MjModel.from_xml_path(str(BASE / str(y) / "model.xml"))
    data = mj.MjData(model)
    result = globals()[f"flight{y}"](model, data)
    print(y, mj.__version__, json.dumps(result, allow_nan=False), flush=True)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("years", nargs="*", type=int)
    args = p.parse_args()
    out = {y: test(y) for y in (args.years or range(2015, 2022))}
    if set(out) == set(range(2015, 2022)):
        for y, result in out.items():
            dest = BASE / str(y) / ("flight-" + mj.__version__ + ".json")
            dest.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
