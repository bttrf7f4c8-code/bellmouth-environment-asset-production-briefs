"""Sky dome with the twilight panorama of this batch."""
import os
import bpy
import orra_core as core
from go_base import *
SKY_T = "T_BM_SkyTwilight_BC.png"
SKY_M = register_material("M_BM_SkyTwilight", 2666., None, kind="emissive", color=(.42, .36, .46)); R_SKY = 600.          # one picture round 3,770 m and over 1,885 m of height: as if a tile of 2,666 m
_gm = core.get_material
def _get_material(name, texdir):
    """The sky lights itself: panorama into emission."""
    ex = bpy.data.materials.get(name); m = _gm(name, texdir)
    if name == SKY_M and not ex:
        f = next((q for q in (os.path.join(texdir, SKY_T), os.path.join(os.path.dirname(os.path.abspath(__file__)), "textures", SKY_T)) if os.path.exists(q)), None)
        if f: N, L = m.node_tree.nodes, m.node_tree.links; P = next(n for n in N if n.type == "BSDF_PRINCIPLED"); t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f, check_existing=True); P.inputs["Base Color"].default_value = (0, 0, 0, 1); P.inputs["Specular IOR Level"].default_value = 0.; L.new(t.outputs[0], P.inputs["Emission Color"]); P.inputs["Emission Strength"].default_value = 1.
    return m
core.get_material = _get_material
def dome(seed):
    """Half sphere and a rim 12 degrees below the horizon, seen from inside. U runs once round the horizon, V = 0.5 at the horizon as in an equirectangular panorama."""
    b = Buf(); na, ne = 128, 52; az = np.linspace(0, 2 * np.pi, na + 1); el = np.radians(np.r_[np.linspace(-12, 0, 5), np.linspace(0, 90, ne)[1:]]); AZ, EL = np.meshgrid(az, el, indexing="ij"); V = np.stack([R_SKY * np.cos(EL) * np.cos(AZ), R_SKY * np.cos(EL) * np.sin(AZ), R_SKY * np.sin(EL)], -1); U = np.stack([.5 - AZ / (2 * np.pi), .5 + EL / np.pi], -1)
    m = V.shape[1]; I = np.arange((na + 1) * m).reshape(na + 1, m); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); cap = (F % m == m - 1).sum(1) == 2; T = np.where(cap[:, None], np.c_[F[:, 0], F[:, 1], F[:, 3], np.full(len(F), -1)], F); uv = U.reshape(-1, 2); UV = np.where(cap[:, None, None], uv[np.c_[F[:, 0], F[:, 1], F[:, 3], F[:, 0]]], uv[F])
    if len(T[cap]): b.add(V.reshape(-1, 3), T[cap][:, :3], UV[cap][:, :3], [0, 0, 0, .5], SKY_M)
    b.add(V.reshape(-1, 3), F[~cap], UV[~cap], [0, 0, 0, .5], SKY_M); return dict(buf=b, hulls=[], pivot="centre of the dome at sea level", connections=[], view=dict(ring=False, az=-120, pitch=12, fill=.95, ground=False), close=dict(at=(0, 0, 100.), dist=1500., az=-120, pitch=20), notes="Dome of 600 m radius for the fixed twilight sky, faces inwards. Unlit material, two-sided off, base colour from textures/T_BM_SkyTwilight_BC.png (4096 x 2048, equirectangular) into Emissive; no collision, no shadows, not in Lumen or distance fields. Scale it freely; keep it centred on the camera or on the map. The low sun of the panorama stands at azimuth 0 (+X): turn the dome about Z so that it agrees with the Directional Light.")
