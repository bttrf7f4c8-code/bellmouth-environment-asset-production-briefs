"""Tinted instances: the same texture files with one colour parameter (blue-green water mains)."""
import bpy
import orra_core as core
from orra_core import TILE_M, TEXTURE_BUILDERS
TINTS = {}                    # instance name -> (base material, linear RGB multiplier, masked by ORM.b)
def tint_instance(base, suffix, rgb, masked):
    nm = f"{base}_{suffix}"; TINTS[nm] = (base, rgb, masked); TILE_M[nm] = TILE_M[base]; core.MAT_KIND[nm] = "surface"; core.MAT_COLOR[nm] = rgb; TEXTURE_BUILDERS[nm.replace("M_BM_", "", 1)] = TEXTURE_BUILDERS[base.replace("M_BM_", "", 1)]; return nm
_tf, _gm = core.tex_files, core.get_material
def _tex_files(mat): return _tf(TINTS[mat][0] if mat in TINTS else mat)
def _get_material(name, texdir):
    ex = bpy.data.materials.get(name)
    if ex: return ex
    m = _gm(name, texdir)
    if name in TINTS:
        nt = m.node_tree; base, rgb, masked = TINTS[name]
        bc = next(n for n in nt.nodes if n.type == "TEX_IMAGE" and n.image.name.startswith("T_BM_" + base[5:] + "_BC")); mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.; mx.inputs[7].default_value = (*rgb, 1); to = [l.to_socket for l in bc.outputs[0].links]
        for s in to: nt.links.new(mx.outputs[2], s)
        nt.links.new(bc.outputs[0], mx.inputs[6])
    return m
core.tex_files, core.get_material = _tex_files, _get_material
MAIN = tint_instance("M_BM_IronPaintGreen", "MainPipe", (.96, 1.27, 1.48), False)
