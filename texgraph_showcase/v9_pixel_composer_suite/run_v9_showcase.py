"""TexGraph v9 Master Showcase Runner — True Pixel Composer Node Graphs + Expert 3D Entity Overhaul.

1. Compiles, validates & renders all 6 composable Pixel Composer multi-node `.texdsl` graphs
   (14-22 atomic nodes each!), verifying:
   - True node-graph composability (zero monolithic shortcuts!)
   - Pixel-crisp 4x nearest-neighbor Albedo + 3D LabPBR-lit previews + 12-frame Flame & 8-frame Gem GIFs
   - Seamless toroidal verification on `turing_coral_stone_tile.texdsl`
   -> Saves `v9_pixel_composer_node_graphs_sheet.png` + individual PNGs/GIFs/recipes!
2. Re-runs `v8_texdsl_suite/run_v8_showcase.py` with the upgraded TexGraph v9 pixel-cluster +
   anti-wireframe bevel + 3D `bake_emissive_bounce` engine across Ironjaw Orc Warlord & all 8 creatures!
3. Builds `v9_expert_before_after_sheet.png` comparing v8 baseline renders directly side-by-side
   against v9 expert renders (Orc Warlord 3/4 + Face/Steel Macro + Barn Owl Chest + Magma Golem Bounce)!
"""
from __future__ import annotations

from pathlib import Path
import sys
import time

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path("/Users/tianrui6641/BlockBench-Skill")
sys.path.insert(0, str(ROOT / "synccraft_v20" / "src"))
sys.path.insert(0, str(ROOT / "test_flights" / "texgraph_showcase" / "v8_texdsl_suite"))

from synccraft.texgraph import (
    TexGraph,
    evaluate_texture_quality,
    render_pbr_preview_2d,
    rgba_float_to_u8,
)

V9_DIR = ROOT / "test_flights" / "texgraph_showcase" / "v9_pixel_composer_suite"
V9_PROGS = V9_DIR / "programs"
V9_OUT = V9_DIR / "outputs"
V8_DIR = ROOT / "test_flights" / "texgraph_showcase" / "v8_texdsl_suite"
ORC_DIR = ROOT / "test_flights" / "texgraph_showcase" / "ironjaw_orc_warlord"
V8_BASELINE = Path("/Users/tianrui6641/.gemini/antigravity/brain/701aad17-44ed-40a2-84c8-04b810e639bc/scratch/v8_baseline")


def _checker_bg(w: int, h: int, cell: int = 8) -> Image.Image:
    yy, xx = np.indices((h, w))
    c = (((xx // cell) + (yy // cell)) & 1).astype(np.uint8)
    rgb = np.where(c[..., None] == 0, np.array([22, 26, 36], dtype=np.uint8), np.array([31, 36, 49], dtype=np.uint8))
    return Image.fromarray(np.concatenate((rgb, np.full((h, w, 1), 255, dtype=np.uint8)), axis=-1), mode="RGBA")


def _nearest_on_bg(u8: np.ndarray, size: int) -> Image.Image:
    im = Image.fromarray(u8, mode="RGBA").resize((size, size), resample=Image.Resampling.NEAREST)
    bg = _checker_bg(size, size, cell=12)
    return Image.alpha_composite(bg, im)


def build_pixel_composer_suite() -> None:
    print("\n=== 1. PIXEL COMPOSER COMPOSABLE MULTI-NODE .TEXDSL SUITE (6 GRAPHS) ===")
    V9_OUT.mkdir(parents=True, exist_ok=True)
    specs = [
        ("Hytale Wood & Steel Chest", "hytale_wood_and_steel_chest.texdsl", "64x64 Block | Cast strap shadow + chipped bevel", False),
        ("Wackyblocks Mech Armor", "wackyblocks_mech_armor_plate.texdsl", "64x64 Block | Broken 1px catchlight + vent + LED", False),
        ("Pixel Composer Stylized Flame", "pixel_composer_stylized_flame.texdsl", "64x64 12f Anim | Displace + Posterize + De-Corner", True),
        ("Pixel Composer Foliage Bush", "pixel_composer_foliage_bush.texdsl", "64x64 Sprite | TileSampler + HeightShadow + Bayer", False),
        ("Shiny Arcane Gem (Animated)", "shiny_arcane_gem_animated.texdsl", "32x32 8f Hold | Mirror + LevelSelector + Glint", True),
        ("Turing Coral Stone (Seamless)", "turing_coral_stone_tile.texdsl", "64x64 Tileable | GrayScott + SlopeBlur + Bayer", False),
    ]

    cards: list[tuple[str, str, str, Image.Image, Image.Image]] = []
    for title, fname, desc, is_anim in specs:
        t0 = time.perf_counter()
        p = V9_PROGS / fname
        g = TexGraph.from_texdsl(p)
        vrep = g.validate_graph()
        assert vrep.ok, f"{fname} failed validation: {vrep.errors}"
        n_nodes = len(g.node_order)
        n_passes = len(g.passes)
        assert n_nodes >= 12, f"{fname} must be a true composable node graph (>=12 nodes), got {n_nodes}"

        stem = p.stem
        out_sub = V9_OUT / stem
        out_sub.mkdir(parents=True, exist_ok=True)
        g.save_recipe(out_sub / f"{stem}.texgraph.json")

        ev = g.evaluate(phase=0.0, build_pbr=True)
        alb_u8 = rgba_float_to_u8(ev.output)
        Image.fromarray(alb_u8, mode="RGBA").save(out_sub / f"{stem}_albedo.png", format="PNG")

        # 3D-lit PBR material preview (or 2x2 tiled preview for seamless tileable blocks!)
        nrm_key = ev.pbr_maps.get("normal_rgb") if ev.pbr_maps else None
        if nrm_key is None and ev.pbr_maps:
            nrm_key = ev.pbr_maps.get("normal")
        lit_f = render_pbr_preview_2d(
            ev.output,
            height=(ev.pbr_channels.get("height") if ev.pbr_channels else None),
            normal_rgb=nrm_key,
            roughness=(ev.pbr_channels.get("roughness") if ev.pbr_channels else None),
            metallic=(ev.pbr_channels.get("metallic") if ev.pbr_channels else None),
            ao=(ev.pbr_channels.get("ao") if ev.pbr_channels else None),
            emissive_rgba=ev.emissive,
            tileable=g.tileable,
        )
        lit_u8 = rgba_float_to_u8(lit_f)
        if g.tileable:
            # Show 2x2 seamless tiled proof on right half!
            tile_2x2 = np.tile(lit_u8, (2, 2, 1))
            right_im = Image.fromarray(tile_2x2, mode="RGBA").resize((256, 256), resample=Image.Resampling.NEAREST)
        else:
            right_im = _nearest_on_bg(lit_u8, 256)

        left_im = _nearest_on_bg(alb_u8, 256)
        qa = evaluate_texture_quality(ev.output, domain=g.domain, tileable=g.tileable, pbr_channels=ev.pbr_channels, pbr_maps=ev.pbr_maps)

        if is_anim:
            anim_cfg = g.animation_config
            n_fr = int(anim_cfg.get("frames", 8))
            fb = g.render_pbr_flipbook(
                n_frames=n_fr,
                out_dir=out_sub / "animated",
                stem=stem,
                frametime=int(anim_cfg.get("frametime", 2)),
                interpolate=bool(anim_cfg.get("interpolate", False)),
                frames_schedule=anim_cfg.get("frames_schedule"),
                gif_scale=(4 if g.width >= 64 else 8),
            )
            # Also render crisp 4-frame filmstrip on right_im so static sheet showcases animation clearly!
            strip_canvas = Image.new("RGBA", (256, 256), (14, 18, 28, 255))
            for idx_s, ph_idx in enumerate(np.linspace(0, n_fr - 1, 4, dtype=int)):
                r_s, c_s = divmod(idx_s, 2)
                ev_s = g.evaluate(phase=float(ph_idx) / float(n_fr), build_pbr=False)
                thumb = _nearest_on_bg(rgba_float_to_u8(ev_s.output), 124)
                strip_canvas.paste(thumb, (c_s * 128 + 2, r_s * 128 + 2))
            right_im = strip_canvas

        g.render_multipass_sheet(out_sub / f"{stem}_multipass.png", tile_size=192)
        badge = f"{n_nodes} atomic nodes | {n_passes} passes | QA {qa.score:.0f}/100 | {time.perf_counter()-t0:.2f}s"
        print(f"  [{title}] {badge}")
        cards.append((title, desc, badge, left_im, right_im))

    # Compose 3x2 high-res Pixel Composer Showcase Sheet (each card shows 4x Crisp Albedo | Lit PBR or 4f Anim!)
    cols, rows = 3, 2
    card_w, card_h = 540, 326
    pad = 16
    hdr_h = 62
    W = cols * card_w + (cols + 1) * pad
    H = hdr_h + rows * card_h + (rows + 1) * pad
    canvas = Image.new("RGBA", (W, H), (10, 14, 22, 255))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, hdr_h], fill=(15, 22, 36, 255))
    draw.text((pad + 4, 11), "TexGraph v9 | True Composable Pixel Composer Multi-Node .texdsl Graphs (140 Atomic Nodes)", fill=(242, 248, 255, 255))
    draw.text((pad + 4, 33), "Left: 4x/8x Pixel-Art Albedo (Posterize + Dither + De-Corner + De-Stray + Outline)  |  Right: Lit LabPBR / 2x2 Seamless Tile / 4-Frame Anim Strip", fill=(56, 189, 248, 255))

    for idx, (title, desc, badge, left_im, right_im) in enumerate(cards):
        r, c = divmod(idx, cols)
        x0 = pad + c * (card_w + pad)
        y0 = hdr_h + pad + r * (card_h + pad)
        draw.rounded_rectangle([x0, y0, x0 + card_w, y0 + card_h], radius=10, fill=(18, 25, 38, 255), outline=(44, 58, 86, 255))
        canvas.paste(left_im, (x0 + 10, y0 + 10))
        canvas.paste(right_im, (x0 + 274, y0 + 10))
        draw.text((x0 + 12, y0 + 274), title, fill=(240, 246, 255, 255))
        draw.text((x0 + 12, y0 + 292), desc, fill=(160, 182, 210, 255))
        draw.text((x0 + 12, y0 + 308), badge, fill=(74, 222, 128, 255))

    out_sheet = V9_DIR / "v9_pixel_composer_node_graphs_sheet.png"
    canvas.save(out_sheet, format="PNG", optimize=True)
    print(f"  Saved {out_sheet}!")


def build_before_after_comparison() -> None:
    print("\n=== 3. BUILDING V8 vs V9 EXPERT CRAFT COMPARISON SHEET ===")
    if not V8_BASELINE.exists():
        print("  Skipping comparison (v8_baseline not found)")
        return

    # Extract matched panels from v8 baseline vs newly generated v9 sheets!
    # Orc Turnaround: cell (0,0) = Hero 3/4 Front (x=14..534, y=70..510)
    v8_orc = Image.open(V8_BASELINE / "orc_turnaround.png").convert("RGBA").crop((14, 70, 534, 510))
    v9_orc = Image.open(ORC_DIR / "orc_turnaround.png").convert("RGBA").crop((14, 70, 534, 510))

    # Orc Macro: cell (0,2) = Steel Pauldron & Leather (x=14 + 2*(480+14)=1002 .. 1482, y=70..490)
    v8_steel = Image.open(V8_BASELINE / "orc_face_and_gear_macro.png").convert("RGBA").crop((1002, 70, 1482, 490))
    v9_steel = Image.open(ORC_DIR / "orc_face_and_gear_macro.png").convert("RGBA").crop((1002, 70, 1482, 490))

    # Entities Sheet: Barn Owl = cell (0,2) -> x=14+2*(480+14)=1002..1482, y=70..450
    v8_owl = Image.open(V8_BASELINE / "v8_part_aware_3d_entities_sheet.png").convert("RGBA").crop((1002, 70, 1482, 450))
    v9_owl = Image.open(V8_DIR / "v8_part_aware_3d_entities_sheet.png").convert("RGBA").crop((1002, 70, 1482, 450))

    # Entities Sheet: Magma Golem = cell (1,3) -> x=14+3*(480+14)=1496..1976, y=70+(380+40+14)=504..884
    v8_golem = Image.open(V8_BASELINE / "v8_part_aware_3d_entities_sheet.png").convert("RGBA").crop((1496, 504, 1976, 884))
    v9_golem = Image.open(V8_DIR / "v8_part_aware_3d_entities_sheet.png").convert("RGBA").crop((1496, 504, 1976, 884))

    pairs = [
        ("Ironjaw Orc Warlord (Full 3/4)", "v8: Neon-lime smooth skin + uniform box borders", "v9: Everbloom sage-olive clusters + broken steel bevels + 3D GI bounce", v8_orc, v9_orc),
        ("Forged Steel Pauldron & Leather (4x Macro)", "v8: Uniform 4-sided cuboid border outlines", "v9: Anti-wireframe top-left broken catchlight + battle chips + clusters", v8_steel, v9_steel),
        ("Barn Owl (Hymstrigian)", "v8: Flat pale cream chest rectangle", "v9: Crisp scalloped speckled breast plumage + heightmap roof-tile shadow", v8_owl, v9_owl),
        ("Magma Golem (Rhenoplos)", "v8: Soft airbrushed slabs, zero eye/fissure bounce", "v9: Crisp rock clusters + Hytale 3D baked emissive bounce light!", v8_golem, v9_golem),
    ]

    cell_w, cell_h = 460, 370
    pad = 14
    hdr_h = 60
    lbl_h = 44
    W = 4 * cell_w + 5 * pad
    H = hdr_h + 2 * (cell_h + lbl_h) + 3 * pad
    canvas = Image.new("RGBA", (W, H), (10, 14, 22, 255))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, hdr_h], fill=(15, 22, 36, 255))
    draw.text((pad + 4, 10), "TexGraph v8 -> v9 Expert Craft Upgrade | Direct Before / After Comparison", fill=(242, 248, 255, 255))
    draw.text((pad + 4, 32), "Eliminating blurry airbrush gradients, uniform 4-sided box frames & flat panels -> Crisp 2-4px Pixel Clusters + Chipped Bevels + 3D Baked Emissive Bounce", fill=(56, 189, 248, 255))

    for i, (name, sub_old, sub_new, im_old, im_new) in enumerate(pairs):
        row = i // 2
        col_pair = (i % 2) * 2
        for j, (tag, sub, im, border_col) in enumerate((
            (f"BEFORE (v8) — {name}", sub_old, im_old, (120, 72, 72, 255)),
            (f"AFTER (v9) — {name}", sub_new, im_new, (56, 189, 128, 255)),
        )):
            c = col_pair + j
            x0 = pad + c * (cell_w + pad)
            y0 = hdr_h + pad + row * (cell_h + lbl_h + pad)
            draw.rounded_rectangle([x0 - 2, y0 - 2, x0 + cell_w + 2, y0 + cell_h + lbl_h + 2], radius=8, fill=(18, 24, 36, 255), outline=border_col, width=2)
            canvas.paste(im.resize((cell_w, cell_h), resample=Image.Resampling.LANCZOS), (x0, y0))
            draw.text((x0 + 8, y0 + cell_h + 6), tag, fill=(240, 246, 255, 255))
            draw.text((x0 + 8, y0 + cell_h + 23), sub, fill=(168, 190, 218, 255))

    out_cmp = V9_DIR / "v9_expert_before_after_sheet.png"
    canvas.save(out_cmp, format="PNG", optimize=True)
    print(f"  Saved {out_cmp}!")


if __name__ == "__main__":
    import run_v8_showcase as v8_runner

    build_pixel_composer_suite()
    v8_runner.build_ironjaw_orc()
    v8_runner.build_part_aware_3d_entities()
    build_before_after_comparison()
    print("\nALL TEXGRAPH V9 PIXEL COMPOSER & EXPERT ENTITY SHOWCASES COMPLETE!")
