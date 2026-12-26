"""Audit compiled fields, including every free piece and articulated link. Run from any path."""

from pathlib import Path
import numpy as np
import mujoco as mj
import csv, json, sys, hashlib, os
from concurrent.futures import ProcessPoolExecutor

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "audit"


def hashfile(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)


def values(x):
    return " ".join(f"{v:.10g}" for v in x)


def overlap(d):
    return max(0.0, -float(min(d.contact.dist, default=0.0))) * 1000


def check(y):
    folder = BASE / str(y)
    f = folder / "model.xml"
    h = hashfile(f)
    if "RC_CACHE" in os.environ:
        file = Path(os.environ["RC_CACHE"]) / f"{y}-{mj.__version__}-{h}.json"
        if file.exists():
            return json.loads(file.read_text())
    m = mj.MjModel.from_xml_path(str(f))
    d = mj.MjData(m)
    mj.mj_forward(m, d)
    assert (
        np.allclose(m.opt.gravity, [0, 0, -9.81]) and 0 < m.opt.timestep <= 0.00200001
    )
    v = m.geom_group == 2
    c = m.geom_group == 3
    assert (c | v).all() and c.any() and v.any()
    assert not (m.geom_contype[v] | m.geom_conaffinity[v]).any()
    assert (m.geom_friction[c] >= 0).all() and np.isfinite(m.geom_pos).all()
    assert np.isfinite(m.geom_solref[c]).all() and np.all(m.geom_solref[c, 0] != 0)
    assert not ((m.geom_contype[c] == 0) & (m.geom_conaffinity[c] == 0)).any()
    assert any(m.geom(i).name.endswith("_painted_wood") for i in np.flatnonzero(c))
    ids = np.unique(m.jnt_bodyid)
    assert len(ids) > 0
    free = m.jnt_type == mj.mjtJoint.mjJNT_FREE
    info = []
    x0 = d.xipos.copy()
    init = overlap(d)
    mxd = init
    peak = np.zeros(m.nbody)

    def validate():
        assert not d.warning.number.any() and all(
            np.isfinite(ar).all() for ar in (d.qacc, d.qvel, d.qpos, d.xipos)
        )

    for k in range(50):
        mj.mj_step(m, d, nstep=round(0.1 / m.opt.timestep))
        mj.mj_forward(m, d)
        validate()
        peak = np.maximum(peak, np.linalg.norm(d.xipos - x0, axis=1) * 1000)
        mxd = max(mxd, overlap(d))
    assert abs(d.time - 5) < 0.00001
    end = np.linalg.norm(d.xipos - x0, axis=1) * 1000
    speed = np.max(abs(d.qvel))
    # A common upward velocity keeps resting piles together. Constrained mechanisms may resist.
    mj.mj_resetData(m, d)
    for j in np.flatnonzero(free):
        d.qvel[m.jnt_dofadr[j] + 2] = 0.45
    mj.mj_step(m, d, nstep=round(0.03 / m.opt.timestep))
    mj.mj_forward(m, d)
    validate()
    lift = (d.xipos[:, 2] - x0[:, 2]) * 1000
    mj.mj_step(m, d, nstep=round(0.32 / m.opt.timestep))
    validate()
    for i in ids:
        b = m.body(i)
        I = b.inertia
        assert (
            np.isfinite(I).all()
            and min(I) > 0
            and max(I) * 2 <= sum(I) + 1e-8
            and 0 < b.mass[0] < 1000
        )
        geoms = np.flatnonzero(c & (m.geom_bodyid == i))
        j = m.jnt_type[m.body_jntadr[i]]
        assert b.name
        info.append(
            dict(
                year=y,
                body=b.name,
                joint=mj.mjtJoint(j).name.split("_")[-1],
                mass_g=round(1000 * float(b.mass[0]), 6),
                com_local_mm=values(b.ipos * 1000),
                I_principal_kg_m2=values(I),
                I_quat=values(b.iquat),
                colliders=len(geoms),
                max_com_drift_mm=round(float(peak[i]), 6),
                end_drift_mm=round(float(end[i]), 6),
                kick_z_mm_30ms=round(float(lift[i]), 5),
            )
        )
    rec = dict(
        year=y,
        mujoco=mj.__version__,
        dt_ms=m.opt.timestep * 1000,
        free=int(free.sum()),
        hinge=int(sum(m.jnt_type == mj.mjtJoint.mjJNT_HINGE)),
        slide=int(sum(m.jnt_type == mj.mjtJoint.mjJNT_SLIDE)),
        ball_joint=int(sum(m.jnt_type == mj.mjtJoint.mjJNT_BALL)),
        dof=m.nv,
        visual=int(v.sum()),
        collision=int(c.sum()),
        start_depth_mm=round(init, 5),
        sampled_max_depth_mm=round(mxd, 5),
        max_drift_mm=round(float(peak[ids].max()), 5),
        worst_body=m.body(int(ids[peak[ids].argmax()])).name,
        end_max_abs_qvel=round(float(speed), 6),
        lifted_1mm=int(np.sum(lift[m.jnt_bodyid[free]] > 1)),
        warnings=0,
        sha256=h,
    )
    assert h == hashfile(f), "XML changed during audit"
    print(
        y,
        rec["free"],
        rec["lifted_1mm"],
        rec["start_depth_mm"],
        rec["sampled_max_depth_mm"],
        rec["max_drift_mm"],
        rec["worst_body"],
        rec["end_max_abs_qvel"],
        flush=True,
    )
    if "RC_CACHE" in os.environ:
        cache = Path(os.environ["RC_CACHE"])
        cache.mkdir(exist_ok=True, parents=True)
        (cache / f"{y}-{mj.__version__}-{h}.json").write_text(json.dumps((rec, info)))
    return rec, info


if __name__ == "__main__":
    years = list(map(int, sys.argv[1:])) or list(range(2002, 2028))
    with ProcessPoolExecutor(max_workers=int(os.getenv("RC_JOBS", "4"))) as pool:
        res = {y: pool.submit(check, y) for y in years}
        rows = []
        items = []
        errors = []
        for y, f in res.items():
            try:
                line, objects = f.result()
                rows.append(line)
                items.extend(objects)
            except Exception:
                import traceback

                traceback.print_exc()
                errors.append(y)
    if errors:
        raise RuntimeError(errors)
    if len(years) == 26:
        rows.sort(key=lambda r: r["year"])
        items.sort(key=lambda r: r["year"])
        OUT.mkdir(exist_ok=True)
        save("fields-" + mj.__version__ + ".csv", rows)
        save("bodies-" + mj.__version__ + ".csv", items)
    assert all(
        r["start_depth_mm"] < 1
        and r["sampled_max_depth_mm"] < 3
        and r["max_drift_mm"] < 5 and r["lifted_1mm"] == r["free"] and r["warnings"] == 0
        for r in rows
    )
