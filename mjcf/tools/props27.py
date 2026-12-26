"""Dynamic props for ABU 2027 V1.1. All coordinates are in SI units."""

import xml.etree.ElementTree as ET

import numpy as np


def numbers(values):
    return " ".join(f"{v:.10g}" for v in values)


def _visual(asset, body, obj, centre, meshes):
    """Reuse the actual Blender chamfers, sky colour seams and ball panels."""
    xyz = np.round(obj["v"] - centre, 7)
    for slot, (_, rgba, _) in enumerate(obj["mats"]):
        faces = obj["f"][np.asarray(obj["ids"]) == slot]
        indices, inverse = np.unique(faces.ravel(), return_inverse=True)
        vertices = xyz[indices]
        key = (vertices.tobytes(), inverse.tobytes())
        if key not in meshes:
            meshes[key] = f"game27_mesh_{len(meshes):02d}"
            ET.SubElement(
                asset,
                "mesh",
                name=meshes[key],
                inertia="shell",
                vertex=numbers(vertices.flat),
                face=" ".join(map(str, inverse)),
            )
        ET.SubElement(
            body,
            "geom",
            name=body.get("name") + f"_vis_{slot}",
            type="mesh",
            mesh=meshes[key],
            group="2",
            mass="0",
            contype="0",
            conaffinity="0",
            rgba=numbers(rgba),
        )


def add(root, objects):
    """Insert 40 Earth Blocks, 12 Sky Blocks and the initial Mustika."""
    asset, world = root.find("asset"), root.find("worldbody")
    meshes, handled = {}, set()
    count = dict(red=0, blue=0, sky=0, ball=0)
    for obj in sorted(objects, key=lambda x: x["name"]):
        raw_name = obj["name"]
        if not raw_name.startswith(("大地积木", "天空积木 ", "宝珠")):
            continue
        v = obj["v"]
        centre = (v.max(0) + v.min(0)) / 2
        pos = np.round(centre, 5)
        is_ball = raw_name == "宝珠"
        if is_ball:
            name, mass, half = "mustika", 0.270, 0.105
            pos[2] = 0.5 + np.sqrt(half**2 - 0.09**2)
            inertia = 2 * mass * half**2 / 3  # Thin spherical shell
            contact = dict(
                type="sphere",
                size=str(half),
                priority="3",
                condim="6",
                friction=".65 .003 .002",
                solref="-116000 -58.5",
                solimp=".22 .725 .006 .12 2",
            )
            count["ball"] += 1
        else:
            if raw_name.startswith("大地积木"):
                side = "red" if pos[0] < 0 else "blue"
                count[side] += 1
                name = f"earthblock_{side}_{count[side]:02d}"
                mass, half = 0.600, 0.175
            else:
                name = f"skyblock_{int(raw_name.split()[-1]):02d}"
                mass, half = 0.220, 0.100
                count["sky"] += 1
            inertia = (5 / 18) * mass * (2 * half) ** 2  # Six equal thin panels
            contact = dict(
                type="box",
                size=numbers([half] * 3),
                priority="2",
                condim="4",
                friction=".45 .002 .0005",
                solref=".006 1",
                solimp=".90 .95 .002",
            )
        if not np.allclose(np.ptp(v, axis=0), 2 * half, atol=1e-5):
            raise ValueError(f"Unexpected scale of {raw_name}: {np.ptp(v, axis=0)}")
        body = ET.SubElement(world, "body", name=name, pos=numbers(pos))
        ET.SubElement(body, "freejoint", name=f"{name}_joint")
        ET.SubElement(
            body,
            "inertial",
            pos="0 0 0",
            mass=str(mass),
            diaginertia=numbers([inertia] * 3),
        )
        _visual(asset, body, obj, centre, meshes)
        ET.SubElement(
            body,
            "geom",
            name=f"{name}_col",
            group="3",
            rgba="0.1 0.6 0.8 0.25",
            **contact,
        )
        handled.add(raw_name)
    if count != dict(red=20, blue=20, sky=12, ball=1) or len(handled) != 53:
        raise ValueError(f"Unexpected ABU 2027 inventory: {count}")
    return handled


def verify(xml_path):
    """Run on the actual field, not on a substitute arena or different timestep."""
    import mujoco as mj

    m = mj.MjModel.from_xml_path(xml_path)
    d = mj.MjData(m)
    dt = m.opt.timestep
    assert np.isclose(dt, 0.002) and np.allclose(m.opt.gravity, [0, 0, -9.81])
    expected = [
        (f"earthblock_{side}_{n:02d}", 0.6, 0.35)
        for side in ["red", "blue"]
        for n in range(1, 21)
    ]
    expected += [(f"skyblock_{n:02d}", 0.22, 0.2) for n in range(1, 13)]
    expected += [("mustika", 0.27, 0.21)]
    for name, mass, size in expected:
        body = m.body(name)
        g = m.geom(name + "_col")
        assert np.isclose(body.mass[0], mass)
        coeff = [1 / 6] * 3 if name == "mustika" else [2 / 7, 2 / 7, 11 / 42]
        # I_x: two x faces at 1/6, two y faces at 1/3, and weighted z faces at 1/3.
        assert np.allclose(np.sort(body.inertia), mass * size**2 * np.sort(coeff))
        assert np.isclose(g.size[0] * 2, size) and g.contype[0] != 0
        assert m.joint(name + "_joint").type[0] == mj.mjtJoint.mjJNT_FREE

    def settle(positions):
        mj.mj_resetData(m, d)
        for name, xyz in positions.items():
            d.joint(name + "_joint").qpos[:3] = xyz
        initial = d.qpos.copy()
        mj.mj_step(m, d, nstep=round(5 / dt))
        movement = np.max(np.abs(d.qpos - initial))
        speed = np.max(np.abs(d.qvel))
        assert not d.warning.number.any() and np.isfinite(d.qacc).all()
        assert movement < 0.001 and speed < 0.001, (movement, speed)
        return {
            "max_dq": float(movement),
            "max_speed": float(speed),
            "max_depth_mm": float(-1000 * d.contact.dist.min()),
        }

    def drop(height):
        mj.mj_resetData(m, d)
        ball = d.joint("mustika_joint")
        ball.qpos[:3] = [-4.75, 0, height + 0.105]
        hit = 0
        peak = force = 0.0
        for _ in range(round(1.2 / dt)):
            mj.mj_step(m, d)
            z = ball.qpos[2] - 0.105
            f = ball.qfrc_constraint[2]
            if f > 0:
                hit += 1
                force = max(force, f)
            if hit:
                peak = max(peak, z)
                if z > 0 and ball.qvel[2] < 0:
                    break
        assert not d.warning.number.any() and hit and 0.3 < peak < height
        return {"drop_m": height, "rebound_m": float(peak), "force_N": float(force)}

    report = {
        "mujoco": mj.__version__,
        "initial_5s": settle({}),
        "tower_5s": settle(
            {
                "earthblock_red_01": (-1.25, 1.25, 1.0751),
                "earthblock_red_02": (-1.25, 1.25, 1.4251),
                "skyblock_01": (-1.25, 1.25, 1.7001),
                "mustika": (0, 0, 1.7 + np.sqrt(0.105**2 - 0.09**2)),
            }
        ),
        "drops": [drop(h) for h in (0.997, 1.0, 1.003)],
    }
    one = report["drops"][1]
    assert 0.60 <= one["rebound_m"] <= 0.66 and 387.5 <= one["force_N"] <= 402.5, one
    return report


if __name__ == "__main__":
    import json
    import sys

    print(json.dumps(verify(sys.argv[1]), indent=2))
