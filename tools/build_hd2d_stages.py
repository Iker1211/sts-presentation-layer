#!/usr/bin/env python3
"""Build, spatially verify (/world-building-3d), audit, and render Solarpunk HD-2D stages in Windows Summer Engine."""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from summer_win import DEFAULT_PROJECT_WSL, run_summer_json, win_to_wsl


def call(args, label):
    res = run_summer_json(args, timeout=120)
    if not res.get("ok"):
        print(f"[ERROR] {label} failed:\n{json.dumps(res, indent=2)}")
        sys.exit(1)
    inner = res.get("result") or {}
    if isinstance(inner.get("results"), list) and inner["results"]:
        first = inner["results"][0]
        if isinstance(first, dict) and first.get("ok") is False:
            print(f"[ERROR] {label} inner op failed:\n{json.dumps(first, indent=2)}")
            sys.exit(1)
        return first
    return inner


def run_stage(stage_id, scene_path, builder_fn, pillar_names, prop_names, anchor_specs):
    print(f"\n================ BUILD STAGE: {stage_id} ({scene_path}) ================")
    rel = scene_path.replace("res://", "")
    disk_path = os.path.join(DEFAULT_PROJECT_WSL, rel)
    if not os.path.exists(disk_path):
        call(
            ["engine", "create-scene", "--input", json.dumps({"path": scene_path, "rootType": "Node3D", "rootName": "StageRoot"})],
            f"create-scene {scene_path}",
        )
    call(["engine", "open-scene", "--input", json.dumps({"path": scene_path})], f"open-scene {scene_path}")

    snap_before = call(["engine", "world-snapshot", "--input", json.dumps({"scene_path": scene_path})], "snapshot before")
    snap_id = snap_before["snapshot_id"]
    print(f"[OK] BEFORE snapshot_id={snap_id}")

    gd_source = f"""func run(ctx):
    var SB = load("res://scripts/stage_builder.gd")
    var root = ctx.get_scene_root()
    for old_child in root.get_children():
        root.remove_child(old_child)
        old_child.free()
    var lights = SB.{builder_fn}(root)
    for child in root.get_children():
        ctx.set_owner_recursive(child)
    ctx.save_scene()
    var uvs = SB.extract_lantern_uvs(root, lights)
    ctx.report("lanterns", uvs)
    ctx.report("summary", ctx.summary())
"""
    r_data = call(
        ["engine", "run-script", "--input", json.dumps({"scenePath": scene_path, "source": gd_source, "max_seconds": 60})],
        f"run-script {stage_id}",
    )
    if r_data.get("errors"):
        print(f"[ERROR] Script errors in {stage_id}:", json.dumps(r_data, indent=2))
        sys.exit(1)
    print(f"[OK] Script built {stage_id}: reports={json.dumps(r_data.get('reports', {}), indent=2)[:700]}")

    diff_res = call(
        ["engine", "snapshot-diff", "--input", json.dumps({"from_id": snap_id})],
        "snapshot-diff",
    )
    d_sum = diff_res.get("summary", {})
    print(f"[OK] snapshot-diff: {d_sum}")

    # /world-building-3d Tool 1: align-distribute-3d on colonnade back pillars
    pillar_paths = [f"./Columns/{p}" for p in pillar_names]
    al_z = call(
        [
            "engine",
            "align-distribute-3d",
            "--input",
            json.dumps({"scenePath": scene_path, "subjectPaths": pillar_paths, "axis": [0, 0, 1], "mode": "align_center"}),
        ],
        "align_center Z pillars",
    )
    al_x = call(
        [
            "engine",
            "align-distribute-3d",
            "--input",
            json.dumps({"scenePath": scene_path, "subjectPaths": pillar_paths, "axis": [1, 0, 0], "mode": "distribute_centers"}),
        ],
        "distribute_centers X pillars",
    )
    print(
        f"[OK] align-distribute-3d Z changed={al_z.get('changedCount')} / "
        f"X changed={al_x.get('changedCount')}"
    )

    # /world-building-3d Tool 2: snap-to-surface for every foreground/flank ground prop
    snap_receipts = []
    for pname in prop_names:
        spath = f"./Props/{pname}"
        sres = call(
            [
                "engine",
                "snap-to-surface",
                "--input",
                json.dumps(
                    {
                        "scenePath": scene_path,
                        "subjectPath": spath,
                        "direction": [0, -1, 0],
                        "gap": 0.0,
                        "maxDistance": 5.0,
                        "alignUp": False,
                    }
                ),
            ],
            f"snap-to-surface {spath}",
        )
        ev = sres.get("evidence")
        gap = (sres.get("verify") or {}).get("final_gap")
        supp = sres.get("supportPath") or (sres.get("evidenceDetails") or {}).get("supportPath")
        print(f"[OK] snap-to-surface {spath}: evidence={ev}, support={supp}, final_gap={gap}")
        snap_receipts.append({"path": spath, "evidence": ev, "support": supp, "final_gap": gap})

    # Re-bake NavigationMesh & re-extract final UVs after align/snap
    rebake_src = f"""func run(ctx):
    var SB = load("res://scripts/stage_builder.gd")
    var root = ctx.get_scene_root()
    var nav = root.get_node_or_null("TerraceNavRegion")
    if nav:
        nav.bake_navigation_mesh(false)
    var lights = []
    for sub in ["Columns", "Props", "Landmark"]:
        var n = root.get_node_or_null(sub)
        if n:
            for c in n.find_children("*", "OmniLight3D", true, false):
                lights.append(c)
    ctx.report("lanterns", SB.extract_lantern_uvs(root, lights))
    ctx.save_scene()
"""
    uv_res = call(
        ["engine", "run-script", "--input", json.dumps({"scenePath": scene_path, "source": rebake_src})],
        f"rebake navmesh & final UVs {stage_id}",
    )
    lanterns = (uv_res.get("reports") or {}).get("lanterns", [])

    # /world-building-3d Tool 3: test-placement for combat anchors
    placement_receipts = []
    for apath, apos in anchor_specs:
        tres = call(
            [
                "engine",
                "test-placement",
                "--input",
                json.dumps(
                    {
                        "scenePath": scene_path,
                        "subjectPath": apath,
                        "candidateGlobalPosition": apos,
                        "candidateGlobalRotationDegrees": [0, 0, 0],
                    }
                ),
            ],
            f"test-placement {apath}",
        )
        print(
            f"[OK] test-placement {apath} @ {apos}: grounded={tres.get('grounded')}, "
            f"floorGap={tres.get('floorGap')}, overlapCount={tres.get('overlapCount')}, fits={tres.get('fits')}"
            + (f", overlaps={tres.get('overlaps')}" if tres.get("overlapCount") else "")
        )
        placement_receipts.append({"path": apath, **tres})

    # /world-building-3d Tool 4: navigation-probe across terrace combat lanes
    time.sleep(0.4)
    nav_receipts = []
    for dest in [[2.2, 0.0, 0.1], [3.5, 0.0, -0.45]]:
        nres = call(
            [
                "engine",
                "navigation-probe",
                "--input",
                json.dumps({"scenePath": scene_path, "start": [-3.1, 0.0, 0.2], "end": dest}),
            ],
            f"navigation-probe -> {dest}",
        )
        if not nres.get("ready"):
            time.sleep(0.8)
            nres = call(
                [
                    "engine",
                    "navigation-probe",
                    "--input",
                    json.dumps({"scenePath": scene_path, "start": [-3.1, 0.0, 0.2], "end": dest}),
                ],
                f"navigation-probe retry -> {dest}",
            )
        print(
            f"[OK] navigation-probe -> {dest}: ready={nres.get('ready')}, reachable={nres.get('reachable')}, "
            f"len={nres.get('length')}, startSnap={nres.get('startSnapDistance')}, endSnap={nres.get('endSnapDistance')}"
        )
        nav_receipts.append({"end": dest, "ready": nres.get("ready"), "reachable": nres.get("reachable"), "length": nres.get("length")})

    # Scene Audit (saved scene)
    ares = call(
        [
            "engine",
            "scene-audit",
            "--input",
            json.dumps(
                {
                    "scenePath": scene_path,
                    "checks": ["floating", "sunken", "interpenetration", "z_fight", "lights"],
                    "budget_ms": 6000,
                }
            ),
        ],
        f"scene-audit {stage_id}",
    )
    print(f"[AUDIT] {stage_id} counts={json.dumps(ares.get('counts', {}))}")
    if ares.get("issues"):
        print(f"[AUDIT ISSUES] {stage_id}:", json.dumps(ares["issues"][:10], indent=2))

    # Render camera framing at 1280x720
    shot = call(
        [
            "engine",
            "screenshot",
            "--input",
            json.dumps({"target": "scene", "scenePath": scene_path, "framing": "camera", "size": [1280, 720]}),
        ],
        f"screenshot {stage_id}",
    )
    lp = shot["localPath"]
    wsl_img = win_to_wsl(lp)
    print(f"[SHOT] {stage_id}: {wsl_img} ({shot.get('bytes')} bytes, quality={shot.get('frameQuality')})")
    return {
        "stage_id": stage_id,
        "scene_path": scene_path,
        "wsl_img": wsl_img,
        "lanterns": lanterns,
        "snap": snap_receipts,
        "placement": placement_receipts,
        "nav": nav_receipts,
        "audit_counts": ares.get("counts", {}),
    }


STAGES = {
    "act1": (
        "res://stages/act1_brass_citadel.tscn",
        "build_act1_citadel",
        ["BackPillar_0", "BackPillar_1", "BackPillar_2", "BackPillar_3"],
        ["Prop_PlanterL", "Prop_PlanterR", "Prop_BrazierL", "Prop_BrazierR", "Prop_CrystalL", "Prop_CrystalR"],
        [
            ("./Anchors/AlchemistAnchor", [-3.0, 0.02, 0.18]),
            ("./Anchors/EnemySlot_0", [2.35, 0.02, 0.12]),
            ("./Anchors/EnemySlot_1", [3.35, 0.02, -0.60]),
            ("./Anchors/EnemySlot_2", [4.25, 0.02, 0.55]),
        ],
    ),
    "act2": (
        "res://stages/act2_cinder_caldera.tscn",
        "build_act2_caldera",
        ["BackPillar_0", "BackPillar_1", "BackPillar_2", "BackPillar_3"],
        ["Prop_BrazierForeL", "Prop_BrazierForeR", "Prop_BrazierBackL", "Prop_BrazierBackR", "Prop_CinderUrnL", "Prop_CinderUrnR"],
        [
            ("./Anchors/AlchemistAnchor", [-3.0, 0.02, 0.18]),
            ("./Anchors/EnemySlot_0", [2.35, 0.02, 0.12]),
            ("./Anchors/EnemySlot_1", [3.35, 0.02, -0.60]),
            ("./Anchors/EnemySlot_2", [4.25, 0.02, 0.55]),
        ],
    ),
    "act3": (
        "res://stages/act3_aether_zenith.tscn",
        "build_act3_zenith",
        ["BackPillar_0", "BackPillar_1", "BackPillar_2", "BackPillar_3"],
        ["Prop_CrystalForeL", "Prop_CrystalForeR", "Prop_CrystalBackL", "Prop_CrystalBackR", "Prop_MoonUrnL", "Prop_MoonUrnR"],
        [
            ("./Anchors/AlchemistAnchor", [-3.0, 0.02, 0.18]),
            ("./Anchors/EnemySlot_0", [2.35, 0.02, 0.12]),
            ("./Anchors/EnemySlot_1", [3.35, 0.02, -0.60]),
            ("./Anchors/EnemySlot_2", [4.25, 0.02, 0.55]),
        ],
    ),
    "title": (
        "res://stages/title_cathedral.tscn",
        "build_title_cathedral",
        ["CathedralPillar_0", "CathedralPillar_1", "CathedralPillar_2", "CathedralPillar_3"],
        ["Prop_CathedralPlanterL", "Prop_CathedralPlanterR", "Prop_CathedralBrazierL", "Prop_CathedralBrazierR"],
        [
            ("./Anchors/AlchemistAnchor", [-3.0, 0.02, 0.18]),
            ("./Anchors/EnemySlot_0", [2.35, 0.02, 0.12]),
        ],
    ),
}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stages", nargs="+", choices=list(STAGES.keys()))
    ap.add_argument("--out-json", default="")
    args = ap.parse_args()
    results = {}
    for sid in args.stages:
        sc, fn, pils, props, anch = STAGES[sid]
        results[sid] = run_stage(sid, sc, fn, pils, props, anch)
    if args.out_json:
        with open(args.out_json, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)
