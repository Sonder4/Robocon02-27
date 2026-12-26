"""On-field dynamics checks; initial poses emulate release, not robot manipulation."""

from pathlib import Path
import mujoco as mj, numpy as np
import json, sys
from coupling import connect, release
import props27

BASE = Path(__file__).resolve().parents[1]


def step(m, d, seconds):
    mj.mj_step(m, d, nstep=round(seconds / m.opt.timestep))
    mj.mj_forward(m, d)
    assert np.isfinite(d.qpos).all() and not d.warning.number.any()


def run(y):
    f = str(BASE / str(y) / "model.xml")
    if y == 2027:
        return props27.verify(f)
    m = mj.MjModel.from_xml_path(f)
    d = mj.MjData(m)
    mj.mj_forward(m, d)
    if y == 2022:
        ball = d.joint("rc2022_p026_joint")
        ball.qpos[:3] = [0, -0.8, 1.08]
        ball.qvel[:3] = [0, -6, 0]
        ids = [m.body(f"rc2022_p{i:03}").id for i in range(38, 43)]
        start = d.xpos[ids].copy()
        step(m, d, 0.55)
        delta = np.linalg.norm(d.xpos[ids] - start, axis=1)
        assert (
            delta.max() > 0.15
            and np.max(
                np.linalg.norm(
                    d.xpos[ids + np.array(5)] - m.body_pos[ids + np.array(5)], axis=1
                )
            )
            < 0.003
        )
        return dict(
            impact_velocity_m_s=6.0,
            displacement_m=delta.tolist(),
            tower_kg=m.body_mass[ids].tolist(),
        )
    if y == 2023:
        ring = d.joint("ring_10_joint")
        ring.qpos[:3] = [3.2, 0, 1.15]
        step(m, d, 0.52)
        pos = ring.qpos[:3]
        assert (
            abs(pos[2] - 0.813) < 0.005 and np.linalg.norm(pos[:2] - [3.2, 0]) < 0.01
        ), pos
        return dict(
            ring_kg=m.body("ring_10").mass[0],
            pole_tip_m=1.0,
            ring_position=pos.tolist(),
        )
    if y == 2024:
        ball = d.joint("paddy_17_joint")
        ball.qpos[:3] = [0, 2.5, 0.97]
        plant = d.joint("seedling_01_joint")
        plant.qpos[:3] = [-1, -3.75, 0.012]
        step(m, d, 0.85)
        assert (
            abs(ball.qpos[2] - 0.400) < 0.004
            and abs(plant.qpos[2]) < 0.002
            and abs(plant.qpos[3]) > 0.99
        )
        return dict(
            silo_ball_xyz=ball.qpos[:3].tolist(),
            planted_base_xyz=plant.qpos[:3].tolist(),
        )
    if y == 2025:
        stores = []
        for i in range(9):
            b = d.joint(f"basketball_{i + 1:02}_joint")
            b.qpos[:3] = [
                (i % 3 - 1) * 1.5,
                (i // 3 - 1) * 1.5,
                0.121 + 1.796 + i * 0.001,
            ]
            stores.append(b)
        hoop = d.joint("basketball_10_joint")
        hoop.qpos[:3] = [6.525, 0, 3.55]
        step(m, d, 0.7)
        assert hoop.qpos[2] < 1.4
        z = []
        for _ in range(round(0.7 / m.opt.timestep)):
            mj.mj_step(m, d)
            z.append([b.qpos[2] - 0.121 for b in stores])
        rebounds = np.max(z, axis=0)
        assert (
            np.all((rebounds >= 1.035) & (rebounds <= 1.085))
            and not d.warning.number.any()
        )
        return dict(
            hoop_clear=True,
            releases_mm=list(range(1796, 1805)),
            rebound_mm=(rebounds * 1000).round(3).tolist(),
        )
    if y == 2026:
        assert m.neq == 48 and not d.eq_active.any()
        res = {}
        for head, grams in [("fist_a", 280), ("palm_a", 276), ("spear_a", 301)]:
            mj.mj_resetData(m, d)
            mj.mj_forward(m, d)
            rod = "rod_red_1"
            assert not connect(m, d, rod, head)
            r = d.joint(rod + "_joint")
            h = d.joint(head + "_joint")
            r.qpos[:] = [2, 5, 1.25, 1, 0, 0, 0]
            h.qpos[:] = [2, 5, 2.257, 1, 0, 0, 0]
            mj.mj_forward(m, d)
            assert connect(m, d, rod, head) and not connect(m, d, rod, head)
            d.xfrc_applied[m.body(head).id, :3] = [0.45, 0, 0]
            step(m, d, 0.20)
            gap = np.linalg.norm(
                d.site(rod + "_plug").xpos - d.site(head + "_socket").xpos
            )
            assert gap < 0.001, gap
            mass = (m.body(rod).mass[0] + m.body(head).mass[0]) * 1000
            assert np.isclose(mass, grams)
            release(m, d, rod, head)
            h.qvel[2] += 1
            step(m, d, 0.05)
            assert (
                np.linalg.norm(
                    d.site(rod + "_plug").xpos - d.site(head + "_socket").xpos
                )
                > 0.03
            )
            res[head] = dict(mass_g=float(mass), loaded_gap_mm=gap * 1000)
        mj.mj_resetData(m, d)
        box = d.joint("rc2026_p084_joint")
        box.qpos[:3] = [-0.55, -4.75, 1.61]
        box.qvel[0] = 4.0
        step(m, d, 0.27)
        assert box.qpos[0] > 0.25, box.qpos
        res["KFS_x_after_crossing_m"] = float(box.qpos[0])
        return res


if __name__ == "__main__":
    results = {}
    for y in list(map(int, sys.argv[1:])) or range(2022, 2028):
        results[str(y)] = run(y)
        print(y, results[str(y)], flush=True)
    if len(results) == 6:
        (BASE / "audit" / f"modern-{mj.__version__}.json").write_text(
            json.dumps(results, indent=2) + "\n"
        )
