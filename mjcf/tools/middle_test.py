"""Integration tests in complete fields. State resets stand in for pick and place.
Run: python tools/middle_test.py [year...] e.g. 2011 2012. No model files are modified.
"""

import json
import sys
from pathlib import Path

import mujoco as mj
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def test(y):
    model = mj.MjModel.from_xml_path(str(ROOT / str(y) / "model.xml"))
    d = mj.MjData(model)
    out = {"year": y, "mujoco": mj.__version__}

    def q(name):
        return d.joint(name + "_joint").qpos

    def advance(t):
        mj.mj_step(model, d, round(t / model.opt.timestep))
        mj.mj_forward(model, d)
        assert not d.warning.number.any() and np.isfinite(d.qacc).all()
        assert min(d.contact.dist, default=0) > -0.003, (y, min(d.contact.dist))

    def reset():
        mj.mj_resetData(model, d)
        mj.mj_forward(model, d)

    def mass(*names):
        return float(sum(model.body(n).mass[0] for n in names))

    reset()
    if y == 2009:
        assert np.isclose(mass("kago_red", "seat_red"), 3.0)
        # A seat displaced upwards while its unsupported upper cables are slack.
        q("seat_red")[2] += 0.08
        advance(0.19)
        out["max_wire_length_m"] = round(float(max(d.ten_length)), 6)
        assert abs(q("seat_red")[2] - 0.146) < 0.005
        assert np.max(d.ten_length) < 0.833
        reset()
        for name in ("kago_red", "seat_red"):
            d.joint(name + "_joint").qvel[2] = 1.0
        advance(0.09)
        out["pole_lift_mm"] = round(float(1000 * (q("kago_red")[2] - 0.952)), 3)
        assert out["pole_lift_mm"] > 40
    if y == 2010:
        assert np.isclose(mass("stone_01", "gold_09"), 1.50)
        # Through bores traversed by mutually orthogonal probe rays from inside a block.
        c = q("stone_02")[:3]
        for direction in ([1.0, 0, 0], [0.0, 1.0, 0]):
            g = np.array([-1], np.int32)
            length = mj.mj_ray(
                model,
                d,
                c.copy(),
                np.array(direction),
                np.array([0, 0, 0, 1, 0, 0], np.uint8),
                True,
                -1,
                g,
            )
            assert length < 0 or length > 0.2499
        out["clear_axes"] = 2
        q("gold_09")[:3] = [6.35, 1.15, 1.29]
        advance(0.4)
        out["gold_base_mm"] = round(float((q("gold_09")[2] - 0.05) * 1000), 4)
        assert abs(out["gold_base_mm"] - 1165) < 0.5
    if y == 2011:
        parts = [
            "candle_01",
            "petal_01",
            "flower_01",
            "flame_01",
            "stick_01",
            "stick_02",
            "stick_03",
        ]
        assert np.isclose(mass(*parts), 1.740)
        for name, z in zip(parts[:4], [0.3002, 0.4035, 0.507, 0.7525]):
            q(name)[:3] = [-2, 1, z]
        for i, name in enumerate(parts[4:]):
            a = i * 2 * np.pi / 3
            q(name)[:3] = [-2 - 0.085 * np.cos(a), 1 + 0.085 * np.sin(a), 0.5075]
        d.joint("river_slide0").qvel[0] = 0.08
        advance(0.23)
        out["river_displacement_mm"] = round(
            float(1000 * d.joint("river_slide0").qpos[0]), 4
        )
        assert 5 < out["river_displacement_mm"] < 22
        advance(0.25)
        out["assembly_mass_kg"] = round(mass(*parts), 3)
        out["assembly_bottom_z_mm"] = [round(float(q(n)[2] * 1000), 3) for n in parts]
        assert np.allclose(
            out["assembly_bottom_z_mm"], [300, 403, 506, 751, 506, 506, 506], atol=2.0
        )
    if y == 2012:
        assert np.isclose(mass("basket_1"), 2.85)
        q("bun_15")[:3] = [0, 5, 0.97]
        q("token_1")[:3] = [-6.37, -0.82, 1.18]
        q("token_1")[3:] = [2**-0.5, 0, 0, 2**-0.5]
        advance(0.56)
        out["bun_bottom_mm"] = round(float(1000 * (q("bun_15")[2] - 0.075)), 3)
        out["token_bottom_mm"] = round(float(1000 * (q("token_1")[2] - 0.15)), 3)
        assert abs(out["bun_bottom_mm"] - 494) < 1.0
        assert abs(out["token_bottom_mm"] - 15) < 1.0
    if y == 2013:
        assert mass("bud_red_1") < 0.3
        q("leaf_01")[:3] = [-0.5, 2.435, 0.29]
        q("bud_red_1")[:3] = [0, 6.95, 1.54]
        advance(0.41)
        out["leaf_bottom_mm"] = round(float(1000 * (q("leaf_01")[2] - 0.1)), 3)
        out["bud_bottom_mm"] = round(float(1000 * q("bud_red_1")[2]), 3)
        assert abs(out["leaf_bottom_mm"]) < 1.0
        assert abs(out["bud_bottom_mm"] - 1500) < 1.0
    if y == 2014:
        # Apply the moment of 100 g placed on one seat centre and release a swing at 0.30 rad.
        for side in (-1, 1):
            reset()
            d.joint("seesaw_pivot_1").qfrc_applied[0] = side * 0.1 * 9.81 * 0.87
            d.joint("swing_pivot_1").qpos[0] = 0.30
            advance(0.33)
            angle = float(d.joint("seesaw_pivot_1").qpos[0])
            swing = float(d.joint("swing_pivot_1").qpos[0])
            out[f"angle_{side}_rad"] = round(angle, 6)
            out["swing_after_330ms_rad"] = round(swing, 6)
            assert angle * side > 0.001 and abs(swing) < 0.25
    return out


if __name__ == "__main__":
    for yr in map(int, sys.argv[1:] or range(2009, 2015)):
        print(json.dumps(test(yr)), flush=True)
