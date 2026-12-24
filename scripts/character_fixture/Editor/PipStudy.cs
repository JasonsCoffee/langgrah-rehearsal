using System;
using System.IO;
using System.Linq;
using System.Security.Cryptography;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

// Private pip-1 importer for the reviewed fixture only.
public static class PipStudy
{
    [Serializable] public class Model {
        public string[] rig;
        public int[] parents, weights, indices;
        public int vertices, triangles;
        public float[] positions, normals, uv, bounds, rest;
        public string material, texture, shader;
        public bool binding;
    }

    static Vector3 Point(float[] a, int i) => new Vector3(a[i*3],a[i*3+1],a[i*3+2]);
    static float[] Flat(Vector3[] a) => a.SelectMany(v => new[]{v.x,v.y,v.z}).ToArray();
    static string Digest(string file) {
        using(var sha = SHA256.Create())
            return BitConverter.ToString(sha.ComputeHash(File.ReadAllBytes(file))).Replace("-","").ToLowerInvariant();
    }

    static Model Inspect(SkinnedMeshRenderer skin) {
        var mesh = skin.sharedMesh;
        var mat = skin.sharedMaterial;
        var bones = skin.bones;
        var weights = mesh.boneWeights;
        return new Model {
            rig = bones.Select(b => b.name).ToArray(),
            parents = bones.Select(b => Array.IndexOf(bones,b.parent)).ToArray(),
            rest = Flat(bones.Select(b => skin.transform.InverseTransformPoint(b.position)).ToArray()),
            vertices = mesh.vertexCount, triangles = mesh.triangles.Length/3,
            positions = Flat(mesh.vertices), normals = Flat(mesh.normals), indices = mesh.triangles,
            bounds = Flat(new[]{mesh.bounds.min,mesh.bounds.max}),
            uv = mesh.uv.SelectMany(v => new[]{v.x,v.y}).ToArray(),
            weights = weights.Select(w => w.boneIndex0).ToArray(),
            binding = weights.All(w => w.weight0 == 1) && skin.rootBone == bones[0] &&
                mesh.bindposes.SequenceEqual(bones.Select(b => b.worldToLocalMatrix * skin.transform.localToWorldMatrix)),
            material = mat ? mat.name : "",
            texture = mat && mat.mainTexture ? Digest(AssetDatabase.GetAssetPath(mat.mainTexture)) : "",
            shader = mat && mat.shader.isSupported ? mat.shader.name : ""
        };
    }

    static SkinnedMeshRenderer Import() {
        var m = JsonUtility.FromJson<Model>(Resources.Load<TextAsset>("model").text);
        var unit = new GameObject("Pip");
        var skin = unit.AddComponent<SkinnedMeshRenderer>();
        var bones = new Transform[m.rig.Length];
        for(int i=0;i<bones.Length;i++) {
            bones[i] = new GameObject(m.rig[i]).transform;
            bones[i].parent = m.parents[i]<0 ? unit.transform : bones[m.parents[i]];
            bones[i].position = Point(m.rest,i);
        }
        var rows = Enumerable.Range(0,m.vertices);
        var mesh = new Mesh { name="Pip", indexFormat=UnityEngine.Rendering.IndexFormat.UInt32 };
        mesh.vertices = rows.Select(i => Point(m.positions,i)).ToArray();
        mesh.normals = rows.Select(i => Point(m.normals,i)).ToArray();
        mesh.uv = rows.Select(i => new Vector2(m.uv[2*i],m.uv[2*i+1])).ToArray();
        mesh.triangles = m.indices;
        mesh.bindposes = bones.Select(b => b.worldToLocalMatrix).ToArray();
        mesh.boneWeights = m.weights.Select(i => new BoneWeight{boneIndex0=i,weight0=1}).ToArray();
        mesh.RecalculateBounds();
        AssetDatabase.CreateAsset(mesh,"Assets/Pip.asset");
        var path = "Assets/Resources/palette.png";
        var imp = (TextureImporter)AssetImporter.GetAtPath(path);
        imp.textureCompression = TextureImporterCompression.Uncompressed;
        imp.mipmapEnabled = false;
        imp.filterMode = FilterMode.Point;
        imp.SaveAndReimport();
        var mat = new Material(Shader.Find(m.shader)) { name=m.material, mainTexture=Resources.Load<Texture2D>("palette") };
        mat.SetFloat("_Glossiness",.22f);
        AssetDatabase.CreateAsset(mat,"Assets/Enamel.mat");
        skin.bones=bones;
        skin.rootBone=bones[0];
        skin.sharedMesh=mesh;
        skin.sharedMaterial=mat;
        skin.updateWhenOffscreen=true;
        var asset = PrefabUtility.SaveAsPrefabAsset(unit,"Assets/Pip.prefab");
        UnityEngine.Object.DestroyImmediate(unit);
        return ((GameObject)PrefabUtility.InstantiatePrefab(asset)).GetComponent<SkinnedMeshRenderer>();
    }

    public static void Capture(Camera cam,string name) {
        var rt = RenderTexture.GetTemporary(960,600,24);
        var before = RenderTexture.active;
        cam.targetTexture=rt;
        cam.Render();
        RenderTexture.active=rt;
        var image = new Texture2D(960,600,TextureFormat.RGB24,false);
        image.ReadPixels(new Rect(0,0,960,600),0,0);
        image.Apply();
        File.WriteAllBytes("../"+name+".png",image.EncodeToPNG());
        RenderTexture.active=before;
        cam.targetTexture=null;
        RenderTexture.ReleaseTemporary(rt);
        UnityEngine.Object.DestroyImmediate(image);
    }

    public static void Preview() {
        var scene=EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);
        var skin=Import();
        File.WriteAllText("../import.json",JsonUtility.ToJson(Inspect(skin)));
        var cam=new GameObject("Studio").AddComponent<Camera>();
        cam.transform.position=new Vector3(0,1.54f,-7);
        cam.orthographic=true;
        cam.orthographicSize=2.08f;
        cam.clearFlags=CameraClearFlags.SolidColor;
        cam.backgroundColor=new Color(.72f,.88f,.9f);
        RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;
        RenderSettings.ambientLight=new Color(.68f,.72f,.79f);
        var key=new GameObject("Key").AddComponent<Light>();
        key.type=LightType.Directional;
        key.transform.rotation=Quaternion.Euler(28,32,0);
        key.intensity=1.15f;
        var rim=new GameObject("Rim").AddComponent<Light>();
        rim.type=LightType.Directional;
        rim.transform.rotation=Quaternion.Euler(20,-112,0);
        rim.intensity=.85f;
        var pad=GameObject.CreatePrimitive(PrimitiveType.Sphere);
        pad.name="Stage";
        pad.transform.localScale=new Vector3(2.7f,.19f,2);
        pad.transform.position=new Vector3(0,-.09f,0);
        var paint=new Material(Shader.Find("Standard")) { color=new Color(.16f,.43f,.5f) };
        AssetDatabase.CreateAsset(paint,"Assets/Stage.mat");
        pad.GetComponent<Renderer>().sharedMaterial=paint;
        Capture(cam,"direction");
        UnityEngine.Object.DestroyImmediate(skin.gameObject);
        var socket=new GameObject("Presenter");
        var block=GameObject.CreatePrimitive(PrimitiveType.Capsule);
        block.name="Placeholder";
        block.transform.parent=socket.transform;
        block.transform.localPosition=Vector3.up;
        Capture(cam,"placeholder");
        EditorSceneManager.SaveScene(scene,"Assets/Study.unity");
        AssetDatabase.SaveAssets();
    }
}
