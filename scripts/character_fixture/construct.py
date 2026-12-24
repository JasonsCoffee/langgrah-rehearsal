"""Reviewed construction and inspection script for the isolated Pip study."""
import hashlib
import json
import math
from pathlib import Path
import sys

import bpy

root = Path(sys.argv[-1])
cfg = json.loads((root / "profile.json").read_bytes())
colors = ["142d3e", "f7edd1", "ffa838", "ed593b", "40d7bc", "fdfbf3", "115761", "96e8da"]


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    image = bpy.data.images.new("Enamel", width=8, height=1, alpha=True)
    image.pixels = [v/255 for c in colors for v in bytes.fromhex(c+"ff")]
    image.filepath_raw = str(root / "palette.png")
    image.file_format = "PNG"
    image.save()
    material = bpy.data.materials.new("Enamel")
    material.use_nodes = True
    graph = material.node_tree
    tex = graph.nodes.new("ShaderNodeTexImage")
    tex.image, tex.interpolation = image, "Closest"
    graph.links.new(tex.outputs[0], graph.nodes.get("Principled BSDF").inputs["Base Color"])
    skeleton = bpy.data.armatures.new("Pip")
    rig = bpy.data.objects.new("Rig", skeleton)
    bpy.context.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for name, x, z in [("Root",0,0), ("Arm",.57,1.49), ("Head",0,1.77),
                       ("Left",-.31,.37), ("Right",.31,.37)]:
        bone = skeleton.edit_bones.new(name)
        bone.head, bone.tail = (x,0,z), (x,0,z+.25)
        if name != "Root":
            bone.parent = skeleton.edit_bones["Root"]
    bpy.ops.object.mode_set(mode="OBJECT")
    scene = bpy.context.scene
    scene.render.fps = 24
    scene.frame_start, scene.frame_end = 1,49
    arm = rig.pose.bones["Arm"]
    arm.rotation_mode = "XYZ"
    for t, angle in zip(cfg["times"],cfg["angles"]):
        arm.rotation_euler.z = math.radians(angle)
        arm.keyframe_insert(data_path="rotation_euler", frame=1+round(t*24))
    scene.timeline_markers.new("Chime", frame=25)
    scene.frame_set(1)

    def part(name, pos, size, index, group="Root", radius=0., tilt=0.):
        if radius:
            bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
        else:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=.5, location=pos)
        obj = bpy.context.object
        obj.name = name
        obj.scale = size
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        if radius:
            bevel = obj.modifiers.new("Fillet", "BEVEL")
            bevel.width, bevel.segments = radius, 5
            bpy.ops.object.modifier_apply(modifier=bevel.name)
        obj.rotation_euler.y = tilt
        obj.data.materials.append(material)
        for face in obj.data.polygons:
            face.use_smooth = not radius
        uv = obj.data.uv_layers.active
        for point in uv.data:
            point.uv = ((index+.5)/8,.5)
        obj.vertex_groups.new(name=group).add(list(range(len(obj.data.vertices))), 1., "REPLACE")
        obj.modifiers.new("Skin","ARMATURE").object = rig

    for i in (-1,1):
        leg = "Left" if i < 0 else "Right"
        part("Boot", (i*.31,-.09,.185), (.52,.8,.37), 6, leg,.14)
        part("Sole", (i*.31,-.09,.069), (.54,.82,.134), 0, leg,.06)
        part("Ankle", (i*.31,0,.477), (.30,.31,.47), 0, leg,.1)
        part("Cuff", (i*.31,0,.45), (.39,.41,.17), 4, leg,.06)
        side = "Arm" if i > 0 else "Root"
        part("Pivot", (i*.59,0,1.49), (.34,.44,.36), 0, side)
        part("Sleeve", (i*.74,0,1.21), (.38,.51,.65), 2, side,.15,-i*.37)
        part("Glove", (i*.9,-.04,.9), (.43,.47,.48), 6, side)
        part("Thumb", (i*.77,-.2,.94), (.2,.22,.28), 4, side)
        part("Receiver", (i*.91,0,2.34), (.27,.51,.54), 2, "Head",.12)
    part("Hull",(0,0,1.13),(1.18,.9,1.12),1,"Root",.28)
    part("Pack",(0,.47,1.17),(.93,.46,.99),6,"Root",.17)
    part("Collar",(0,0,1.70),(1.15,1,.27),3,"Root",.13)
    part("Badge",(0,-.441,1.12),(.56,.12,.45),0,"Root",.055)
    for i in range(3):
        part("Charge",(-.14+i*.14,-.51,1.12),(.081,.04,.13+i*.05),4,"Root",.019)
    part("Helmet",(0,0,2.31),(1.78,1.37,1.14),1,"Head",.4)
    part("Gasket",(0,-.568,2.31),(1.54,.39,.92),6,"Head",.19)
    part("Visor",(0,-.632,2.31),(1.44,.35,.81),0,"Head",.17)
    for i in (-1,1):
        part("Eye",(i*.32,-.81,2.37),(.15,.046,.285),4,"Head",.022)
        part("Glint",(i*.32-.022,-.84,2.456),(.052,.02,.064),5,"Head")
        part("Blush",(i*.48,-.81,2.205),(.12,.024,.049),3,"Head",.011)
        part("Smile",(i*.055,-.818,2.205),(.132,.028,.039),7,"Head",.012,-i*.36)
    part("Antenna",(0,0,2.963),(.086,.086,.28),6,"Head",.04)
    part("Beacon",(0,0,3.12),(.23,.23,.23),2,"Head")
    part("Leaf",(-.16,0,3.19),(.43,.145,.184),4,"Head",0,.52)
    bpy.ops.wm.save_as_mainfile(filepath=str(root / "Pip.blend"), relative_remap=True)


def xyz(v):
    return [round(v[i],6) for i in (0,2,1)]


def measure():
    rig = bpy.data.objects["Rig"]
    names = list(rig.data.bones.keys())
    model = dict(rig=names, parents=[], rest=[], positions=[], normals=[], indices=[],
                 uv=[], weights=[], shader=cfg["shader"], binding=True)
    for bone in rig.data.bones:
        model["parents"].append(names.index(bone.parent.name) if bone.parent else -1)
        model["rest"].extend(xyz(bone.head_local))
    for obj in sorted(bpy.data.objects, key=lambda o:o.name):
        if obj.type != "MESH":
            continue
        mesh = obj.data
        assert obj.find_armature() == rig
        mat = mesh.materials[0]
        assert mat.name == "Enamel" and mat.node_tree.nodes.get("Image Texture").image
        model["material"] = mat.name
        mesh.calc_loop_triangles()
        for tri in mesh.loop_triangles:
            for li in reversed(tri.loops):
                vertex = mesh.vertices[mesh.loops[li].vertex_index]
                model["positions"].extend(xyz(obj.matrix_world @ vertex.co))
                model["normals"].extend(xyz((obj.matrix_world.to_3x3() @ mesh.corner_normals[li].vector).normalized()))
                model["uv"].extend(mesh.uv_layers.active.data[li].uv)
                weight, = vertex.groups
                assert weight.weight == 1.
                model["weights"].append(names.index(obj.vertex_groups[weight.group].name))
    model["vertices"] = len(model["weights"])
    model["triangles"] = model["vertices"]//3
    model["indices"] = list(range(model["vertices"]))
    model["bounds"] = [op(model["positions"][i::3]) for op in (min,max) for i in range(3)]
    model["texture"] = hashlib.sha256((root/"palette.png").read_bytes()).hexdigest()
    scene = bpy.context.scene
    model["event"] = (scene.timeline_markers["Chime"].frame-1)/scene.render.fps
    model["angles"] = []
    model["times"] = cfg["times"]
    for t in cfg["times"]:
        scene.frame_set(1+round(t*24))
        model["angles"].append(round(math.degrees(rig.pose.bones["Arm"].rotation_euler.z),4))
    return model


if __name__ == "__main__":
    if sys.argv[-2] == "create":
        build()
    else:
        bpy.ops.wm.open_mainfile(filepath=str(root/"Pip.blend"))
    path = Path(bpy.path.abspath(bpy.data.images["Enamel"].filepath))
    if path.resolve() != (root/"palette.png").resolve() or not path.is_file():
        raise ValueError("Palette outside source")
    result = measure()
    (root / ("model.json" if sys.argv[-2] == "create" else "reopened.json")).write_text(json.dumps(result))
