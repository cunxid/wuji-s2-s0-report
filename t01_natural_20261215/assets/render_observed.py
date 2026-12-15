"""Saved-pose comparison from the explicitly sanitized series; no scene or policy execution."""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
from pathlib import Path
import xml.etree.ElementTree as ET

import render as R
import numpy as np

ROOT = Path(__file__).resolve().parent
STUDY = R.REPO / "s2/outputs/harness_round/s0skill/tracknet/gap/t01_natural_sequence_20261215"
SERIES = STUDY / "measurements_natural/side_first_low_wrist_quintic6__run0/series.npz"
BENCH = STUDY / "bench.npz"
GALLERY = Path("/tmp/t01-handle-roll-composed-video-20261214/gallery_staged.py")
ORIGINAL_GALLERY = R.REPO / "s2/outputs/harness_round/s0skill/tracknet/motion/gallery.py"
ASSET = R.REPO / "data/forge_releases/v9001/local_mocap/assets/hammerS_local_mocap"
KEYS = ("row", "time_s", "reference_wrist", "reference_object", "reference_fingers", "actual_palm",
        "actual_object", "actual_fingers", "object_position_error_mm", "object_orientation_error_deg", "phase")
FAILURE_ROW = 94  # Supplied by the coordinating agent from this probe's public native readout.
CANVAS = (1280, 720)


def load_series():
    with np.load(SERIES, allow_pickle=False) as archive:
        series = {key: np.array(archive[key], copy=True) for key in KEYS}
    assert np.array_equal(series["row"], np.arange(1419))
    np.testing.assert_allclose(series["time_s"], np.arange(1419)/50, atol=1e-9)
    for key in ("reference_wrist", "reference_object", "actual_palm", "actual_object"):
        series[key] = series[key].astype(np.float64)
        assert series[key].shape == (1419, 7) and np.isfinite(series[key]).all()
        assert np.max(abs(np.linalg.norm(series[key][:, 3:], axis=1)-1)) < 1e-5
    for key in ("reference_fingers", "actual_fingers"):
        series[key] = series[key].astype(np.float64)
        assert series[key].shape == (1419, 20) and np.isfinite(series[key]).all()
    with np.load(BENCH, allow_pickle=False) as archive:
        for rendered, reference in (("reference_wrist", "wrist"), ("reference_object", "thing"),
                                    ("reference_fingers", "fingers")):
            np.testing.assert_allclose(series[rendered], archive[reference], rtol=0, atol=1e-6)
    return series


def prepare():
    series = load_series()
    paths = [Path(__file__), ROOT/"render.py", ROOT/"encode_web_gif.py", SERIES, BENCH, GALLERY, ORIGINAL_GALLERY, R.HAND,
             ASSET/"mesh.stl", ASSET/"mesh_viz.stl"]
    hand = ET.parse(R.HAND).getroot()
    meshdir = R.HAND.parent / hand.find("compiler").get("meshdir")
    paths.extend((meshdir / mesh.get("file")).resolve() for mesh in hand.find("asset").findall("mesh"))
    assert R.sha(ASSET/"mesh_viz.stl") == "77c833b392e74fac4548adbce73d08c3a3f027b0b20d205b263204542c90bc2a"
    center = np.concatenate([series[key][:, :3] for key in
                             ("reference_wrist", "reference_object", "actual_palm", "actual_object")])
    center = (center.min(0)+center.max(0))/2
    manifest = dict(kind="saved_reference_and_observed_poses", rows=1419, fps=50, web_gif_fps=10,
                    series_keys_read=list(KEYS), first_native_failure_row=FAILURE_ROW,
                    first_native_failure_time_s=FAILURE_ROW/50,
                    failure_source="Coordinator supplied this probe's public native first-failure row; no outcome file read.",
                    source_hashes={str(p): R.sha(p) for p in sorted(set(paths))},
                    camera=dict(lookat=center.tolist(), distance=.75, azimuth=135, elevation=-22),
                    snapshots=[0, 72, 94, 272, 610, 760, 910, 1418],
                    limits=["Saved poses replayed with mj_forward; no new policy or physics run.",
                            "The bench has no fixture or nails; this is not a task-scene attempt.",
                            "Native failure is latched at row94 and remains visible thereafter.",
                            "Later motion does not demonstrate successful handle-roll delivery."])
    R.write_json(ROOT/"observed_manifest.json", manifest)
    print(json.dumps(dict(prepared=True, rows=1419, first_native_failure_row=94,
                          source_files=len(manifest["source_hashes"]), model_compiled=False), indent=2))


def checked_manifest():
    manifest = json.loads((ROOT/"observed_manifest.json").read_text())
    for path, expected in manifest["source_hashes"].items():
        if R.sha(path) != expected:
            raise RuntimeError(f"Observed render input changed: {path}")
    return manifest


def render(manifest, lock_fd):
    guard = R.resource_guard(lock_fd)
    output = ROOT/"observed_rendered"
    output.mkdir(exist_ok=False)
    receipt = dict(completed=False, kind=manifest["kind"], resources_before=guard,
                   first_native_failure_row=94, model_compiles=0, forward_calls=0,
                   physics_steps=0, policy_calls=0)
    os.environ.setdefault("MUJOCO_GL", "egl")
    os.environ.setdefault("PYOPENGL_PLATFORM", "egl")
    os.environ.setdefault("__GL_SHADER_DISK_CACHE", "0")
    import imageio.v2 as imageio
    import mujoco
    from PIL import Image, ImageDraw, ImageFont

    spec = importlib.util.spec_from_file_location("t01_existing_gallery", ORIGINAL_GALLERY)
    gallery = importlib.util.module_from_spec(spec)
    exec(compile(GALLERY.read_bytes(), str(ORIGINAL_GALLERY), "exec"), gallery.__dict__)
    fonts = {size: ImageFont.truetype(R.FONT, size) for size in (16, 18, 21, 24)}
    series = load_series()
    try:
        model, palm, obj, fingers = gallery.build_model(ASSET, hand_xml=R.HAND)
        receipt["model_compiles"] += 1
        assert len([i for i in range(model.ngeom) if model.geom(i).name.startswith("right_softcover_")]) == 21
        assert len([i for i in range(model.ngeom) if model.geom_group[i] == 1 and
                    model.geom_type[i] == mujoco.mjtGeom.mjGEOM_MESH]) == 43
        data, option = mujoco.MjData(model), mujoco.MjvOption()
        option.geomgroup[:] = [1, 1, 1, 0, 0, 0]
        option.sitegroup[:] = 0
        camera = mujoco.MjvCamera()
        for key, value in manifest["camera"].items():
            setattr(camera, key, value)
        reference_excursion = R.excursion(series["reference_wrist"][:, 3:], 61)
        actual_excursion = R.excursion(series["actual_palm"][:, 3:], 61)
        snapshots = []
        mp4 = output/"reference_vs_observed.mp4"
        with mujoco.Renderer(model, height=480, width=640) as renderer, \
                imageio.get_writer(mp4, fps=50, codec="libx264", quality=8, macro_block_size=1,
                                   output_params=["-threads", "1"]) as writer:
            for k in range(1419):
                canvas = Image.new("RGB", CANVAS, "#f7f8fa")
                draw = ImageDraw.Draw(canvas)
                draw.text((16, 8), "Side-first low-wrist reference | one observed S0 bench probe", font=fonts[24], fill="#172333")
                draw.text((16, 41), "Frozen S0 Link64 v25 · complete pickup + suffix · 50 fps · 1× speed · saved-pose replay", font=fonts[18], fill="#48566a")
                for j, (name, palm_key, obj_key, q_key) in enumerate((
                        ("REFERENCE (requested)", "reference_wrist", "reference_object", "reference_fingers"),
                        ("OBSERVED S0 (recorded)", "actual_palm", "actual_object", "actual_fingers"))):
                    data.qpos[palm:palm+7] = series[palm_key][k]
                    data.qpos[obj:obj+7] = series[obj_key][k]
                    data.qpos[fingers] = series[q_key][k]
                    mujoco.mj_forward(model, data)
                    receipt["forward_calls"] += 1
                    for body_name, key in (("right_palm_link", palm_key), ("gallery_thing", obj_key)):
                        body = model.body(body_name).id
                        pose = series[key][k]
                        assert np.linalg.norm(data.xpos[body]-pose[:3]) < 1e-7
                        assert abs(np.dot(data.xquat[body], pose[3:])/np.linalg.norm(pose[3:])) > 1-1e-10
                    renderer.update_scene(data, camera=camera, scene_option=option)
                    canvas.paste(Image.fromarray(renderer.render()), (j*640, 118))
                    draw.text((j*640+16, 69), name, font=fonts[21], fill="#2056a8")
                    detail = "Reference fingers shown for visualization." if j == 0 else "Measured palm, 20 finger joints and free hammer pose."
                    draw.text((j*640+16, 96), detail, font=fonts[16], fill="#48566a")
                phase = str(series["phase"][k]).replace("_", " ")
                draw.text((16, 605), f"{k/50:05.2f} s | row {k}/1418 | {phase}", font=fonts[18], fill="#172333")
                text = (f"Object tracking error {series['object_position_error_mm'][k]:.1f} mm / {series['object_orientation_error_deg'][k]:.1f}°"
                        f" | wrist from grasp: reference {reference_excursion[k]:.1f}° / observed {actual_excursion[k]:.1f}°")
                draw.text((16, 633), text, font=fonts[18], fill="#172333")
                if k >= FAILURE_ROW:
                    draw.rectangle((0, 659, CANVAS[0], 686), fill="#ffe3e5")
                    draw.text((16, 660), "NATIVE FAILURE LATCHED at 1.88 s / row 94 during pickup-lift, before the handle roll.",
                              font=fonts[18], fill="#a51e2a")
                else:
                    draw.text((16, 660), "This probe later fails at 1.88 s / row 94, before the handle roll.", font=fonts[18], fill="#a51e2a")
                draw.text((16, 692), "No fixture or nails in this bench. Post-failure motion is observation, not successful delivery or task validation.",
                          font=fonts[16], fill="#48566a")
                writer.append_data(np.asarray(canvas))
                if k in manifest["snapshots"]:
                    snapshots.append(canvas.copy())
                if k % 250 == 0:
                    print(f"rendered observed comparison row {k}/1418", flush=True)
        sheet = Image.new("RGB", (1280, 1440), "white")
        for j, frame in enumerate(snapshots):
            sheet.paste(frame.resize((640, 360), Image.Resampling.LANCZOS), ((j%2)*640, (j//2)*360))
        sheet.save(output/"observed_contact_sheet.jpg", quality=94)
        from encode_web_gif import encode
        gif_receipt = encode(mp4, output/"reference_vs_observed_web.gif", lock_fd)
        with imageio.get_reader(mp4, input_params=["-threads", "1"]) as reader:
            count = sum(1 for _ in reader)
            metadata = reader.get_meta_data()
        assert count == 1419 and metadata["fps"] == 50
        receipt.update(completed=True, frames=count, fps=50, duration_s=count/50,
                       web_gif=gif_receipt,
                       manifest_sha256=R.sha(ROOT/"observed_manifest.json"),
                       output_hashes={str(p): R.sha(p) for p in sorted(output.iterdir()) if p.is_file()})
    except BaseException as error:
        receipt["failure"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        R.write_json(output/"render_receipt.json", receipt)
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--lock-fd", type=int, default=-1)
    args = parser.parse_args()
    if args.prepare:
        assert not args.render
        prepare()
    else:
        manifest = checked_manifest()
        if args.render:
            render(manifest, args.lock_fd)
        else:
            print(json.dumps(dict(checked_sources=len(manifest["source_hashes"]), rows=1419,
                                  model_compiled=False), indent=2))
