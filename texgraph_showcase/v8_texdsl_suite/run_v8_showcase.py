"""TexGraph v8 Showcase Runner — 100% Declarative `.texdsl` Entity & Character Pipeline.

1. Compiles, audits, repacks UVs, textures via `ironjaw_orc_warlord.texdsl`, exports full
   Baked PBR + LabPBR + Bedrock MER + 8-frame Animated `.mcmeta` Flipbook & GIF, and renders:
   - `orc_turnaround.png` (6-view studio turnaround)
   - `orc_face_and_gear_macro.png` (4x Face/Eyes, Spiked Pauldron, Runic Axe & 4-frame 3D Animated Eye Blink/Glow Filmstrip!)
   - `ironjaw_orc_warlord_multipass.png`, `_pbr_sheet.png`, `_inspector.html`
2. Textures all 8 real 3D creatures from `MH-blockbench-assets` using clean declarative `.texdsl`
   programs with `paint_entity_eyes_and_parts`:
   - `v8_part_aware_3d_entities_sheet.png` (all 8 full-body 3D LabPBR renders)
   - `v8_entity_face_eye_macro_sheet.png` (4x zoomed Head/Face/Eye Macro sheet for all 8 creatures!)
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import time

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path("/Users/tianrui6641/BlockBench-Skill")
sys.path.insert(0, str(ROOT / "synccraft_v20" / "src"))
sys.path.insert(0, str(ROOT / "skills" / "blockbench-sculpted-style" / "scripts"))

import studio_render_kit as kit
from synccraft.audit.sync_audit import audit_scene
from synccraft.backends.bbmodel5_exporter import export_bbmodel
from synccraft.dsl import parse_program
from synccraft.kinematics.se3_chain import compile_geometry
from synccraft.shading.uv_packer import build_atlas, repack_bbmodel_uvs
from synccraft.texgraph import (
    TexGraph,
    bake_bbmodel_maps,
    evaluate_texture_quality,
    export_html_inspector,
    rgba_float_to_u8,
)

ORC_DIR = ROOT / "test_flights" / "texgraph_showcase" / "ironjaw_orc_warlord"
V8_DIR = ROOT / "test_flights" / "texgraph_showcase" / "v8_texdsl_suite"
PROG_DIR = V8_DIR / "programs"
ASSETS = ROOT / "MH-blockbench-assets"


def _extract_faces_map(bb_doc: dict) -> dict[str, dict[str, list[int]]]:
    fmap: dict[str, dict[str, list[int]]] = {}
    for el in bb_doc.get("elements", []):
        en = el.get("name", "")
        fd = {}
        for fname, fobj in (el.get("faces") or {}).items():
            if isinstance(fobj, dict) and fobj.get("uv"):
                fd[fname] = [int(round(c)) for c in fobj["uv"]]
        fmap[en] = fd
    return fmap


def _atlas_from_eval(bb_doc: dict, ev) -> dict:
    assert ev.pbr_maps is not None
    return {
        "faces": _extract_faces_map(bb_doc),
        "albedo_rgba": ev.pbr_maps["albedo"],
        "emissive_rgba": rgba_float_to_u8(ev.emissive) if ev.emissive is not None else None,
        "labpbr_n": ev.pbr_maps["labpbr_n"],
        "labpbr_s": ev.pbr_maps["labpbr_s"],
    }


def _make_grid_sheet(
    panels: list[tuple[str, str, Image.Image]],
    *,
    title: str,
    subtitle: str,
    cols: int = 4,
    cell_w: int = 480,
    cell_h: int = 380,
) -> Image.Image:
    n = len(panels)
    rows = (n + cols - 1) // cols
    pad = 14
    hdr_h = 56
    lbl_h = 40
    W = cols * cell_w + (cols + 1) * pad
    H = hdr_h + rows * (cell_h + lbl_h) + (rows + 1) * pad
    canvas = Image.new("RGBA", (W, H), (10, 14, 22, 255))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, hdr_h], fill=(15, 21, 34, 255))
    draw.text((pad + 4, 10), title, fill=(240, 246, 255, 255))
    draw.text((pad + 4, 30), subtitle, fill=(56, 189, 248, 255))
    for i, (p_title, p_sub, im) in enumerate(panels):
        r, c = divmod(i, cols)
        x0 = pad + c * (cell_w + pad)
        y0 = hdr_h + pad + r * (cell_h + lbl_h + pad)
        draw.rounded_rectangle([x0 - 2, y0 - 2, x0 + cell_w + 2, y0 + cell_h + lbl_h + 2], radius=8, fill=(18, 24, 36, 255), outline=(42, 54, 78, 255))
        im_fit = im.convert("RGBA").resize((cell_w, cell_h), resample=Image.Resampling.LANCZOS)
        canvas.paste(im_fit, (x0, y0))
        draw.text((x0 + 8, y0 + cell_h + 6), p_title, fill=(238, 244, 255, 255))
        draw.text((x0 + 8, y0 + cell_h + 22), p_sub, fill=(148, 168, 198, 255))
    return canvas


def build_ironjaw_orc() -> None:
    print("\n=== 1. IRONJAW ORC WARLORD (BlockDSL + .texdsl Animated PBR) ===")
    t0 = time.perf_counter()
    dsl_path = ORC_DIR / "ironjaw_orc_warlord.blockdsl"
    tex_path = ORC_DIR / "ironjaw_orc_warlord.texdsl"

    prog = parse_program(dsl_path.read_text(encoding="utf-8"))
    sc = compile_geometry(prog)
    rep = audit_scene(sc)
    min_y = min(float(np.asarray(b.corners(), dtype=float)[:, 1].min()) for b in sc.boxes)
    print(f"  Geometry Audit: passed={rep['passed']}, boxes={len(sc.boxes)}, collisions={len(rep['collision_pairs'])}, violations={len(rep.get('contact_violations', []))}, min_y={min_y:.4f}")
    if not rep["passed"]:
        for cp in rep["collision_pairs"]:
            print("    COL:", cp["pair"], cp["penetration_depth"])
        for cv in rep.get("contact_violations", []):
            print("    VIO:", cv["pair"], cv["violation"], cv["raw_min_overlap"])
        raise SystemExit(1)

    atlas_raw, _ = build_atlas(prog, sc)
    bb_raw = export_bbmodel(sc, name="ironjaw_orc_warlord", atlas=atlas_raw)
    bb_repacked, uv_rep, _ = repack_bbmodel_uvs(bb_raw, padding=2, mirror_lr_uv="adaptive", canvas_mode="tight")
    print(f"  UV Repack: {uv_rep['after']['width']}x{uv_rep['after']['height']} util={uv_rep['after']['utilization_pct']:.1f}%")

    mc = bake_bbmodel_maps(bb_repacked, padding=2)
    graph = TexGraph.from_texdsl(tex_path, mesh_context=mc)
    vrep = graph.validate_graph()
    assert vrep.ok, f"TexDSL validation failed: {vrep.errors}"
    print(f"  TexDSL Compiled: {len(graph.node_order)} nodes, {len(graph.passes)} passes, {len(graph.param_drivers)} anim drivers")

    # Apply base PBR texture to .bbmodel & export full Baked PBR + LabPBR + MER + Multipass + Inspector!
    bb_textured, alb_u8, em_u8 = graph.apply_to_bbmodel(bb_repacked, phase=0.0, pad=2)
    (ORC_DIR / "ironjaw_orc_warlord.bbmodel").write_text(json.dumps(bb_textured, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    graph.save_recipe(ORC_DIR / "ironjaw_orc_warlord.texgraph.json")
    graph.export_pbr_bundle(ORC_DIR / "pbr", stem="ironjaw_orc_warlord", save_material_sheet=True)
    graph.export_baked_pbr(
        ORC_DIR / "baked",
        stem="ironjaw_orc_warlord",
        preset="studio_hero",
        bbmodel_doc=bb_textured,
        recipe_path=str(ORC_DIR / "ironjaw_orc_warlord.texgraph.json"),
    )
    graph._content_cache.clear()
    graph.render_multipass_sheet(ORC_DIR / "ironjaw_orc_warlord_multipass.png", tile_size=256)

    # Render 8-frame Animated PBR Flipbook (.mcmeta hold-frame + _e_flipbook.png + GIF!)
    anim_cfg = graph.animation_config
    fb = graph.render_pbr_flipbook(
        n_frames=int(anim_cfg.get("frames", 8)),
        out_dir=ORC_DIR / "animated",
        stem="ironjaw_orc_warlord",
        frametime=int(anim_cfg.get("frametime", 3)),
        interpolate=bool(anim_cfg.get("interpolate", False)),
        frames_schedule=anim_cfg.get("frames_schedule"),
        gif_scale=2,
    )
    export_html_inspector(graph, ORC_DIR / "ironjaw_orc_warlord_inspector.html", flipbook_frames=fb["pbr_lit_frames"])
    print(f"  Animated Flipbook: {fb['num_frames']} frames, emissive_strip={'emissive' in fb}, mcmeta_schedule={fb['albedo']['mcmeta']['animation']['frames']}")

    ev0 = graph.evaluate(phase=0.0, build_pbr=True)
    qa = evaluate_texture_quality(ev0.output, domain="entity", tileable=False, mesh_ctx=mc, pbr_channels=ev0.pbr_channels, pbr_maps=ev0.pbr_maps)
    print(f"  QA Score: {qa.score}/100 passed={qa.passed} metrics={qa.metrics}")

    atlas0 = _atlas_from_eval(bb_textured, ev0)
    # 6-View Turnaround Sheet
    views = [
        ("Hero 3/4 Front", "az=-34 el=14 | Full LabPBR GGX", -34.0, 14.0),
        ("Pure Front", "az=0 el=10 | Armor + Face Symmetry", 0.0, 10.0),
        ("Right Profile (Runic Axe)", "az=78 el=12 | Glowing Axe + Leather", 78.0, 12.0),
        ("Left Profile (Spiked Pauldron)", "az=-78 el=12 | Iron Pauldron + Tusks", -78.0, 12.0),
        ("Back 3/4 (Wolf Pelt Mantle)", "az=148 el=18 | Wolf Fur + Baldric", 148.0, 18.0),
        ("High Hero 3/4", "az=32 el=32 | Shoulders & Silhouette", 32.0, 32.0),
    ]
    turn_panels = [
        (lbl, sub, kit.render_view(sc, atlas=atlas0, az_deg=az, el_deg=el, width=520, height=440, bg_rgb=(0.055, 0.068, 0.10)))
        for lbl, sub, az, el in views
    ]
    sheet = _make_grid_sheet(
        turn_panels,
        title="Ironjaw Orc Warlord | 100% .texdsl 7-Material PBR + 3D Baked Bounce (TexGraph v9)",
        subtitle=f"{len(sc.boxes)} sculpted boxes | 0 collisions | {mc.width}x{mc.height} tight UV | QA {qa.score}/100 | Sage-olive clusters + broken steel bevels + 8f anim",
        cols=3,
        cell_w=520,
        cell_h=440,
    )
    sheet.save(ORC_DIR / "orc_turnaround.png", format="PNG", optimize=True)

    # 4x Face/Eye/Gear Macro + 3D Animated Eye Blink & Rune Glow Filmstrip!
    head_fn = lambda b: any(k in b.lower() for k in ("head", "jaw", "neck"))
    pauldron_fn = lambda b: any(k in b.lower() for k in ("arm_l_upper", "torso"))
    axe_fn = lambda b: any(k in b.lower() for k in ("battle_axe", "arm_r_fore"))

    macro_panels = [
        ("4x Face & Glowing Ember Eyes (Open)", "Protected eyes + dark sockets + ivory tusks + scars",
         kit.render_view(sc, atlas=atlas0, az_deg=-18.0, el_deg=8.0, width=480, height=420, fill_frac=0.88, focus_bone_filter=head_fn, draw_ground=False, bg_rgb=(0.06, 0.075, 0.11))),
        ("4x Face Front Macro", "Zero skin bleed over eyes/teeth/tongue/ear ring",
         kit.render_view(sc, atlas=atlas0, az_deg=14.0, el_deg=6.0, width=480, height=420, fill_frac=0.88, focus_bone_filter=head_fn, draw_ground=False, bg_rgb=(0.06, 0.075, 0.11))),
        ("4x Forged Steel Pauldron & Leather", "Steel 1px bevels/rivets vs satin stitched leather & wolf fur",
         kit.render_view(sc, atlas=atlas0, az_deg=-42.0, el_deg=16.0, width=480, height=420, fill_frac=0.86, focus_bone_filter=pauldron_fn, draw_ground=False, bg_rgb=(0.06, 0.075, 0.11))),
        ("4x Runic Battle-Axe Macro", "Chipped forged iron + glowing molten runes + leather grip",
         kit.render_view(sc, atlas=atlas0, az_deg=62.0, el_deg=12.0, width=480, height=420, fill_frac=0.88, focus_bone_filter=axe_fn, draw_ground=False, bg_rgb=(0.06, 0.075, 0.11))),
    ]
    # Add 4 animated 3D face frames across phase [0.0, 0.375, 0.75 (BLINK!), 0.875]
    anim_gif_frames: list[Image.Image] = []
    for f_idx, ph, lbl in (
        (0, 0.0, "Anim Frame 0 (Peak Ember Glow)"),
        (3, 0.375, "Anim Frame 3 (Breathing Dim Pulse)"),
        (6, 0.75, "Anim Frame 6 (Animated Eyelid BLINK!)"),
        (7, 0.875, "Anim Frame 7 (Blink Recovery)"),
    ):
        ev_f = graph.evaluate(phase=ph, build_pbr=True)
        at_f = _atlas_from_eval(bb_textured, ev_f)
        im_f = kit.render_view(sc, atlas=at_f, az_deg=-16.0, el_deg=8.0, width=480, height=420, fill_frac=0.88, focus_bone_filter=head_fn, draw_ground=False, bg_rgb=(0.06, 0.075, 0.11))
        macro_panels.append((lbl, f"phase={ph:.3f} | driven via @animate in .texdsl", im_f))

    # Render full 8-frame 3D animated GIF of the Orc Warlord breathing glow + blinking eyes!
    for k in range(8):
        ev_k = graph.evaluate(phase=k / 8.0, build_pbr=True)
        at_k = _atlas_from_eval(bb_textured, ev_k)
        im_k = kit.render_view(sc, atlas=at_k, az_deg=-26.0, el_deg=12.0, width=400, height=380, fill_frac=0.86, bg_rgb=(0.055, 0.068, 0.10))
        anim_gif_frames.append(im_k.convert("RGBA"))
    sched = anim_cfg.get("frames_schedule") or list(range(8))
    gif_seq, gif_durs = [], []
    for entry in sched:
        if isinstance(entry, dict):
            gif_seq.append(anim_gif_frames[entry["index"] % 8])
            gif_durs.append(max(80, entry["time"] * 50))
        else:
            gif_seq.append(anim_gif_frames[int(entry) % 8])
            gif_durs.append(150)
    gif_seq[0].save(ORC_DIR / "orc_3d_animated_eyes_runes.gif", format="GIF", save_all=True, append_images=gif_seq[1:], duration=gif_durs, loop=0, disposal=2)

    macro_sheet = _make_grid_sheet(
        macro_panels,
        title="Ironjaw Orc Warlord | 4x Face/Material Macros & 3D Animated Eye-Blink/Rune Filmstrip",
        subtitle="Top row: 4x closeups (Face, Eyes/Tusks, Steel/Leather/Fur, Runic Axe) | Bottom row: Live .texdsl @animate eye blink & ember pulse",
        cols=4,
        cell_w=480,
        cell_h=420,
    )
    macro_sheet.save(ORC_DIR / "orc_face_and_gear_macro.png", format="PNG", optimize=True)
    print(f"  Done Orc Warlord in {time.perf_counter() - t0:.2f}s!")


def build_part_aware_3d_entities() -> None:
    print("\n=== 2. 8 PART-AWARE 3D ENTITIES AUTHORED 100% IN .texdsl ===")
    specs = [
        ("Wulg -> Husky Wolf", "small_monsters/fanged_wyverns/wulg/wulg.blockdsl", "wulg_husky.texdsl", -38.0, 14.0, -32.0, 10.0),
        ("Wulg -> Red Fox", "small_monsters/fanged_wyverns/wulg/wulg.blockdsl", "wulg_red_fox.texdsl", -38.0, 14.0, -32.0, 10.0),
        ("Hymstrigian -> Barn Owl", "endemic_life/mh_wilds_ascendance/hymstrigian/hymstrigian.blockdsl", "hymstrigian_barn_owl.texdsl", -32.0, 16.0, -18.0, 8.0),
        ("Hymstrigian -> Solar Phoenix", "endemic_life/mh_wilds_ascendance/hymstrigian/hymstrigian.blockdsl", "hymstrigian_phoenix.texdsl", -32.0, 16.0, -18.0, 8.0),
        ("Hornetaur -> Emperor Scorpion", "small_monsters/neopterons/hornetaur/hornetaur.blockdsl", "hornetaur_scorpion.texdsl", -42.0, 20.0, -34.0, 14.0),
        ("Sushifish -> Reef Fish", "endemic_life/mh_wilds_ascendance/sushifish/sushifish.blockdsl", "sushifish_reef.texdsl", -58.0, 12.0, -68.0, 8.0),
        ("Paratoad -> Cobalt Dart Frog", "endemic_life/mh_wilds_ascendance/paratoad/paratoad.blockdsl", "paratoad_dart_frog.texdsl", -34.0, 18.0, -24.0, 12.0),
        ("Rhenoplos -> Magma Golem", "small_monsters/herbivores/rhenoplos/rhenoplos.blockdsl", "rhenoplos_magma_golem.texdsl", -40.0, 16.0, -48.0, 10.0),
    ]
    scene_cache: dict[str, tuple] = {}
    body_panels = []
    macro_panels = []
    head_filter = lambda b: any(k in b.lower() for k in ("head", "jaw", "face", "eye", "orbital", "tongue", "nasal", "cheek", "ear", "brow", "horn", "mandible"))

    for label, rel_dsl, tex_name, az, el, maz, mel in specs:
        t0 = time.perf_counter()
        if rel_dsl not in scene_cache:
            prog = parse_program((ASSETS / rel_dsl).read_text(encoding="utf-8"))
            sc = compile_geometry(prog)
            at_raw, _ = build_atlas(prog, sc)
            bb_raw = export_bbmodel(sc, name=Path(rel_dsl).stem, atlas=at_raw)
            bb_rep, _, _ = repack_bbmodel_uvs(bb_raw, padding=2, mirror_lr_uv="adaptive", canvas_mode="tight")
            mc = bake_bbmodel_maps(bb_rep, padding=2)
            scene_cache[rel_dsl] = (sc, bb_rep, mc)
        sc, bb_rep, mc = scene_cache[rel_dsl]

        graph = TexGraph.from_texdsl(PROG_DIR / tex_name, mesh_context=mc)
        vrep = graph.validate_graph()
        assert vrep.ok, f"{tex_name} failed validation: {vrep.errors}"
        ev = graph.evaluate(phase=0.0, build_pbr=True)
        qa = evaluate_texture_quality(ev.output, domain="entity", tileable=False, mesh_ctx=mc, pbr_channels=ev.pbr_channels, pbr_maps=ev.pbr_maps)
        atlas_pbr = _atlas_from_eval(bb_rep, ev)

        im_body = kit.render_view(sc, atlas=atlas_pbr, az_deg=az, el_deg=el, width=480, height=380, bg_rgb=(0.055, 0.068, 0.10))
        im_head = kit.render_view(sc, atlas=atlas_pbr, az_deg=maz, el_deg=mel, width=480, height=380, fill_frac=0.86, focus_bone_filter=head_filter, draw_ground=False, bg_rgb=(0.06, 0.075, 0.11))

        sub = f"{tex_name} | {mc.width}x{mc.height} | QA {qa.score:.0f}/100 | {time.perf_counter()-t0:.2f}s"
        print(f"  [{label}] {sub}")
        body_panels.append((label, sub, im_body))
        macro_panels.append((f"4x Head Macro: {label}", "Protected eyes/sockets/noses/beaks/teeth/claws/fins", im_head))

    sheet_body = _make_grid_sheet(
        body_panels,
        title="TexGraph v9 | 8 Real 3D Entities Programmed 100% in .texdsl (Pixel Clusters + 3D GI Bounce)",
        subtitle="Crisp 2-4px directional pixel clusters, heightmap roof-tile shadows, protected eyes/noses/beaks/teeth/claws & Hytale 3D baked emissive bounce!",
        cols=4,
        cell_w=480,
        cell_h=380,
    )
    sheet_body.save(V8_DIR / "v8_part_aware_3d_entities_sheet.png", format="PNG", optimize=True)

    sheet_macro = _make_grid_sheet(
        macro_panels,
        title="TexGraph v9 | 4x Head, Eye & Facial Landmark Inspection Sheet (All 8 Creatures)",
        subtitle="Direct pixel-level proof: crisp directional clusters + protected eyes/sockets/beaks/teeth + 3D baked emissive bounce light!",
        cols=4,
        cell_w=480,
        cell_h=380,
    )
    sheet_macro.save(V8_DIR / "v8_entity_face_eye_macro_sheet.png", format="PNG", optimize=True)


if __name__ == "__main__":
    build_ironjaw_orc()
    build_part_aware_3d_entities()
    print("\nALL V8 .TEXDSL SHOWCASE RENDERS COMPLETE!")
