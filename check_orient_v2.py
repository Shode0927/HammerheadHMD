"""
Corrected orientation check figures.
Draws actual mesh triangles (no convex hull), correct axis assignment.
"""
import numpy as np
import trimesh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
import warnings
warnings.filterwarnings('ignore')

OUT = "C:/Users/shonk/cfd_output_v2"

def load(path):
    m = trimesh.load(path)
    if not isinstance(m, trimesh.Trimesh):
        m = trimesh.util.concatenate(list(m.geometry.values()))
    if m.extents.max() > 2.0:
        m.apply_scale(1e-3)
    m.apply_translation(-m.centroid)
    trimesh.repair.fix_normals(m)
    return m

def remove_strap(mesh):
    dists = np.linalg.norm(mesh.vertices - mesh.centroid, axis=1)
    med   = np.median(dists)
    keep  = dists[mesh.faces].max(axis=1) < 1.6 * med
    body  = trimesh.Trimesh(vertices=mesh.vertices, faces=mesh.faces[keep], process=True)
    trimesh.repair.fix_normals(body)
    body.apply_translation(-body.centroid)
    return body

hh  = load("C:/Users/shonk/Downloads/hammerhead.stl")
hmd = remove_strap(load("C:/Users/shonk/Downloads/HMD.stl"))

print(f"HH  extents: X={hh.extents[0]*100:.1f} Y={hh.extents[1]*100:.1f} Z={hh.extents[2]*100:.1f} cm")
print(f"HMD extents: X={hmd.extents[0]*100:.1f} Y={hmd.extents[1]*100:.1f} Z={hmd.extents[2]*100:.1f} cm")

def draw_mesh_2d(ax, mesh, h_axis, v_axis, color, max_tris=8000):
    """
    Draw mesh by projecting each triangle onto the (h_axis, v_axis) plane.
    Uses actual mesh faces — no convex hull.
    h_axis, v_axis: 0=X, 1=Y, 2=Z
    """
    verts = mesh.vertices  # (N,3)
    faces = mesh.faces     # (M,3)

    # Subsample if too many triangles (keep detail but limit rendering time)
    step = max(1, len(faces) // max_tris)
    f_sub = faces[::step]

    # Build triangle list for PolyCollection
    tris = verts[f_sub][:, :, [h_axis, v_axis]]   # (K, 3, 2)

    # Color by approximate shading: normal component along the 3rd axis
    third_axis = [a for a in [0,1,2] if a != h_axis and a != v_axis][0]
    normals = mesh.face_normals[::step]
    shade = (normals[:, third_axis] + 1) / 2       # 0..1

    pc = PolyCollection(tris * 100,  # convert m → cm
                        facecolors=[(*matplotlib.colors.to_rgb(color), 0.08 + 0.25*s)
                                    for s in shade],
                        edgecolors='none', linewidths=0)
    ax.add_collection(pc)

    # Outline: alpha-blended scatter of vertices
    pts = verts[:, [h_axis, v_axis]] * 100
    ax.scatter(pts[:, 0], pts[:, 1], s=0.05, c=color, alpha=0.25, linewidths=0)

    mn = pts.min(0); mx = pts.max(0)
    pad = max(mx - mn) * 0.18
    ax.set_xlim(mn[0] - pad, mx[0] + pad)
    ax.set_ylim(mn[1] - pad, mx[1] + pad)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.15)


def make_orient_figure(mesh, title, filename, color):
    """
    3 views — correct axis assignments:
      Left  : Top view  (from +Z)  → X horizontal, Y vertical
      Center: Front view(from +Y)  → X horizontal, Z vertical  ← water impact face
      Right : Side view (from +X)  → Y horizontal, Z vertical
    """
    fig, axes = plt.subplots(1, 3, figsize=(18, 7))
    fig.patch.set_facecolor('#f5f5f5')
    fig.suptitle(
        f"{title}\n"
        "Coordinate system:  Y+ = Forward (swimming) / Water from +Y→−Y   |   Z+ = Up   |   X = Lateral",
        fontsize=13, fontweight='bold', y=1.03)

    views = [
        # (h_axis, v_axis, title_str, xlabel, ylabel, flow_dir)
        (0, 1, "Top View  (from +Z)\nX = lateral,  Y = forward",
         "X: Lateral (cm)", "Y: Forward (cm)", "v"),   # flow in -Y = downward in plot
        (0, 2, "Front View  (from +Y)  ◀ Water Impact Face\nX = lateral,  Z = up",
         "X: Lateral (cm)", "Z: Up (cm)", None),
        (1, 2, "Side View  (from +X)\nY = forward,  Z = up",
         "Y: Forward (cm)", "Z: Up (cm)", "h"),   # flow in -Y = leftward in plot
    ]

    for ax, (ha, va, vtitle, xl, yl, flow) in zip(axes, views):
        ax.set_facecolor('white')
        draw_mesh_2d(ax, mesh, ha, va, color)

        # Get current limits
        xmin, xmax = ax.get_xlim()
        ymin, ymax = ax.get_ylim()
        xspan = xmax - xmin; yspan = ymax - ymin

        # ── Axis arrows ─────────────────────────────────────────────────────
        ax_len = min(xspan, yspan) * 0.22
        ax.annotate('', xy=(ax_len, 0), xytext=(0, 0),
                    arrowprops=dict(arrowstyle='->', color='red', lw=2))
        ax.text(ax_len * 1.06, 0, xl[0], color='red', fontsize=10,
                va='center', fontweight='bold')
        ax.annotate('', xy=(0, ax_len), xytext=(0, 0),
                    arrowprops=dict(arrowstyle='->', color='green', lw=2))
        ax.text(0, ax_len * 1.08, yl[0], color='green', fontsize=10,
                ha='center', fontweight='bold')
        ax.plot(0, 0, 'k+', ms=9, mew=2, zorder=5)
        ax.axhline(0, color='gray', lw=0.5, ls='--', alpha=0.35)
        ax.axvline(0, color='gray', lw=0.5, ls='--', alpha=0.35)

        # ── Flow arrows ──────────────────────────────────────────────────────
        if flow == "h":    # flow in -Y = leftward (Side view)
            y_start = xmax - xspan * 0.05
            for zl in np.linspace(ymin + yspan*0.2, ymin + yspan*0.8, 5):
                ax.annotate('', xy=(xmin + xspan*0.05, zl),
                            xytext=(y_start, zl),
                            arrowprops=dict(arrowstyle='->', color='royalblue',
                                            lw=1.4, mutation_scale=12))
            ax.text(y_start * 0.98, ymax - yspan*0.07,
                    'WATER\nFLOW →', color='royalblue', fontsize=9,
                    ha='right', fontweight='bold')
        elif flow == "v":  # flow in -Y = downward (Top view)
            x_arr = np.linspace(xmin + xspan*0.15, xmin + xspan*0.85, 5)
            for xl_ in x_arr:
                ax.annotate('', xy=(xl_, ymin + yspan*0.08),
                            xytext=(xl_, ymax - yspan*0.05),
                            arrowprops=dict(arrowstyle='->', color='royalblue',
                                            lw=1.4, mutation_scale=12))
            ax.text(xmin + xspan*0.5, ymax - yspan*0.02,
                    'WATER FLOW ↓ (−Y)', color='royalblue', fontsize=9,
                    ha='center', fontweight='bold')

        # ── Direction labels ─────────────────────────────────────────────────
        mg = min(xspan, yspan) * 0.08
        if ha == 0 and va == 1:    # Top view
            ax.text(xmin + xspan*0.5, ymax - mg, 'FRONT (+Y)\n← water from here',
                    color='darkorange', fontsize=8, ha='center', va='top',
                    fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.2', fc='#fff3cd', ec='darkorange', alpha=0.8))
            ax.text(xmin + xspan*0.5, ymin + mg, 'BACK (−Y)',
                    color='gray', fontsize=8, ha='center', va='bottom')
            ax.text(xmin + mg*0.5, ymin + yspan*0.5, 'LEFT\n(−X)',
                    color='gray', fontsize=8, ha='left', va='center')
            ax.text(xmax - mg*0.5, ymin + yspan*0.5, 'RIGHT\n(+X)',
                    color='gray', fontsize=8, ha='right', va='center')
        elif ha == 0 and va == 2:  # Front view
            ax.text(xmin + mg*0.3, ymin + yspan*0.5, 'LEFT (−X)',
                    color='gray', fontsize=8, ha='left', va='center')
            ax.text(xmax - mg*0.3, ymin + yspan*0.5, 'RIGHT (+X)',
                    color='gray', fontsize=8, ha='right', va='center')
            ax.text(xmin + xspan*0.5, ymax - mg, 'UP (+Z)',
                    color='green', fontsize=8, ha='center', va='top')
            ax.text(xmin + xspan*0.5, 0.02,
                    '▶  Looking from +Y (water comes from here)',
                    transform=ax.transAxes, fontsize=8, color='royalblue',
                    ha='center', style='italic')
        elif ha == 1 and va == 2:  # Side view
            ax.text(xmax - mg*0.3, ymin + yspan*0.5, 'BACK (−Y)',
                    color='gray', fontsize=8, ha='right', va='center')
            ax.text(xmin + mg*0.3, ymin + yspan*0.5, 'FRONT (+Y)\n↓ water hits here',
                    color='darkorange', fontsize=8, ha='left', va='center',
                    fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.2', fc='#fff3cd', ec='darkorange', alpha=0.8))
            ax.text(xmin + xspan*0.5, ymax - mg, 'UP (+Z)',
                    color='green', fontsize=8, ha='center', va='top')

        # Dimensions
        pts = mesh.vertices[:, [ha, va]] * 100
        w_ = pts[:,0].max() - pts[:,0].min()
        h_ = pts[:,1].max() - pts[:,1].min()
        ax.set_title(vtitle, fontsize=10, fontweight='bold', pad=6)
        ax.set_xlabel(f"{xl}   ({w_:.1f} cm)", fontsize=9)
        ax.set_ylabel(f"{yl}   ({h_:.1f} cm)", fontsize=9)
        ax.tick_params(labelsize=7)

    plt.tight_layout(rect=[0, 0, 1, 0.97])
    plt.savefig(f"{OUT}/{filename}", dpi=150, bbox_inches='tight',
                facecolor=fig.get_facecolor())
    plt.close()
    print(f"Saved: {OUT}/{filename}")


make_orient_figure(hh,  "Hammerhead Device — Orientation Confirmation (v2)",
                   "orient_v2_hammerhead.png", "#1f6eb5")
make_orient_figure(hmd, "VR HMD (Quest 3) — Orientation Confirmation (v2)",
                   "orient_v2_hmd.png",        "#c0392b")
print("Done.")
