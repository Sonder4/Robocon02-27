"""Full-scene game object checks. Run with only MuJoCo and NumPy installed."""

import copy
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import mujoco as mj
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def field(y):
    return ROOT / str(y) / "model.xml"


def compile_tree(tree, folder):
    """Compile an in-memory copy, resolving mesh files against the edition directory."""
    for e in tree.findall(".//*[@file]"):
        e.set("file", str((folder / e.get("file")).resolve()))
    return mj.MjModel.from_xml_string(ET.tostring(tree.getroot(), encoding="unicode"))


def preload_2006(blue_positions, red_positions):
    """Return a model with up to 6 extra blocks per team, at supplied world XYZ centres (m).
    Each local origin is the centre of the semicircular bore. No welds or robot are added.
    The caller must provide legal load poses and supports before beginning a game.
    """
    src = field(2006)
    tree = ET.parse(src)
    w = tree.find("worldbody")
    for team, index, xyzs in [("blue", 1, blue_positions), ("red", 8, red_positions)]:
        if len(xyzs) > 6:
            raise ValueError("最多每队 6 块预装件")
        for i, xyz in enumerate(xyzs):
            if np.shape(xyz) != (3,) or not np.isfinite(xyz).all():
                raise ValueError("expected XYZ")
            clone = copy.deepcopy(w.find(f'body[@name="rc2006_ublock_{index:02}"]'))
            prefix = f"preload_{team}_{i + 1}_"
            for e in clone.iter():
                if e.get("name"):
                    e.set("name", prefix + e.get("name"))
            clone.set("pos", " ".join(map(str, xyz)))
            w.append(clone)
    return compile_tree(tree, src.parent)


def simulate(m, d, seconds):
    mj.mj_step(m, d, nstep=round(seconds / m.opt.timestep))
    mj.mj_forward(m, d)
    assert (
        np.isfinite(d.qpos).all()
        and np.isfinite(d.qvel).all()
        and not d.warning.number.any()
    )


def transfer(m, y, name, xyz, z_final, tol=0.005):
    d = mj.MjData(m)
    joint = d.joint(f"rc{y}_{name}_joint")
    joint.qpos[:3] = xyz
    simulate(m, d, 2.4 if y == 2002 else 1.3)
    p = joint.qpos[:3]
    assert abs(p[2] - z_final) < tol and np.linalg.norm(p[:2] - xyz[:2]) < 0.06, (
        y,
        p,
        z_final,
    )
    return p.round(6).tolist()


def heights(y):
    f = field(y)
    tree = ET.parse(f)
    # This added test slab affects only the drop fixture. The competition deck stays painted wood.
    concrete = y == 2008
    if concrete:
        ET.SubElement(
            tree.find("worldbody"),
            "geom",
            name="concrete_bench",
            type="box",
            pos="2.6 2.5 .02",
            size="1.3 .45 .02",
            priority="4",
            condim="6",
            friction=".9 .0035 .001",
            solref="-97000 -36.1",
            solimp=".4 .78 .014 .45 2",
        )
    m = compile_tree(tree, f.parent)
    d = mj.MjData(m)
    family = "cheese" if concrete else "fuel"
    base = 0.040 if concrete else 0.0
    zs = []
    hs = [0.996, 1.0, 1.004]
    for i, h in enumerate(hs):
        v = d.joint(f"rc{y}_{family}_{i + 1:02}_joint").qpos
        v[:3] = (
            [1.8 + i * 0.8, 2.5, base + 0.075 + h]
            if concrete
            else [-1.0 + i, 3.0, 0.075 + h]
        )
        zs.append(v)
    # The first contact occurs near 0.45 s. The first apex falls inside this interval.
    simulate(m, d, 0.40)
    data = []
    for _ in range(round(0.60 / m.opt.timestep)):
        mj.mj_step(m, d)
        data.append([v[2] - base - 0.075 for v in zs])
    data = np.array(data)
    assert np.isfinite(data).all() and not d.warning.number.any()
    peaks = data[int(0.12 / m.opt.timestep) :].max(axis=0)
    assert 0.72 <= peaks[1] <= 0.78 if concrete else 0.05 <= peaks[1] <= 0.15, peaks
    return {
        "release_m": hs,
        "rebound_m": peaks.round(6).tolist(),
        "surface": "concrete fixture" if concrete else "painted wood",
    }


def verify(y):
    m = mj.MjModel.from_xml_path(str(field(y)))
    d = mj.MjData(m)
    mj.mj_forward(m, d)
    p = d.xpos.copy()
    overlap = max(0.0, -min(d.contact.dist, default=0))
    n = int(sum(m.jnt_type == mj.mjtJoint.mjJNT_FREE))
    assert n == [32, 32, 51, 32, 14, 40, 19][y - 2002]
    simulate(m, d, 5.0)
    shift = np.linalg.norm(d.xpos - p, axis=1).max()
    assert shift < 0.002 and overlap < 0.001, (shift, overlap)
    record = dict(
        year=y,
        free=n,
        overlap_t0_mm=round(1000 * overlap, 6),
        drift_5s_mm=round(1000 * shift, 5),
        max_abs_qvel_5s=round(abs(d.qvel).max(), 7),
    )
    if y == 2002:
        record["summit_tube_xyz"] = transfer(m, y, "beach_01", [0, 0, 1.25], 0.15)
    if y == 2003:
        # Start inside the horizontal mouth, then enter the lower net.
        record["net_xyz"] = transfer(m, y, "takraw_01", [3, 0, 1.50], 1.13, 0.025)
    if y == 2004:
        record["score_bin_xyz"] = transfer(m, y, "gift_02", [-4.5, -1.5, 0.4], 0.10)
        assert abs(m.body("rc2004_bridge_01").ipos[1] - 0.02666667) < 1e-5
        assert (
            abs(
                m.body("rc2004_partial_01").mass[0]
                + m.body("rc2004_partial_02").mass[0]
                - 3.2
            )
            < 1e-5
        )
    if y == 2005:
        record["rebound"] = heights(y)
        j = m.joint("rc2005_torch_joint")
        k = j.dofadr[0]
        d.qfrc_applied[k] = 0.65
        simulate(m, d, 0.40)
        record["angle_after_pulse_rad"] = float(d.qpos[j.qposadr[0]])
        assert 0.05 < record["angle_after_pulse_rad"] < 0.5
        d.qfrc_applied[k] = 0
        simulate(m, d, 1.0)
        assert abs(d.qvel[k]) < 0.001
        record["stopped_speed_rad_s"] = float(d.qvel[k])
    if y == 2006:
        record["bore_on_shaft_xyz"] = transfer(m, y, "ublock_02", [4.50, 0, 0.33], 0.20)
        assert abs(m.body("rc2006_ublock_02").ipos[0]) > 0.040
        opt = preload_2006(
            *[
                [
                    (sign * x, sign * y0, 0.15)
                    for x in (1, 1.6, 2.2)
                    for y0 in (0.8, 1.4)
                ]
                for sign in [1, -1]
            ]
        )
        assert opt.njnt == 26
        tmp = mj.MjData(opt)
        simulate(opt, tmp, 0.30)
        assert np.max(abs(tmp.qpos - opt.qpos0)) < 0.003
        record["inventory_staging_count"] = opt.njnt
    if y == 2007:
        record["island_pole_xyz"] = transfer(
            m, y, "pearl_03", [0, 1.32 / np.cos(np.pi / 10), 0.69], 0.33
        )
    if y == 2008:
        record["rebound"] = heights(y)
        record["cheese_on_pot_z"] = float(d.joint("rc2008_cheese_01_joint").qpos[2])
        assert abs(record["cheese_on_pot_z"] - 0.675) < 0.001
        # The pot is supported by the post, not welded to it. Remove the pot,
        # then the cheese must drop to the cap of the post.
        d.joint("rc2008_pot_01_joint").qpos[:3] = [-4.15, -3.0, 0.1]
        simulate(m, d, 1.0)
        record["pot_after_release_z"] = float(d.joint("rc2008_pot_01_joint").qpos[2])
        record["cheese_without_pot_z"] = float(
            d.joint("rc2008_cheese_01_joint").qpos[2]
        )
        assert abs(record["pot_after_release_z"] - 0.075) < 0.002
        assert abs(record["cheese_without_pot_z"] - 0.56) < 0.015
    return record


if __name__ == "__main__":
    for y in list(map(int, sys.argv[1:])) or range(2002, 2009):
        print(json.dumps({"version": mj.__version__, **verify(y)}), flush=True)
