using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class CreativeFixture {
    [Serializable] public class Track {
        public float[] times, angles;
        public float @event;
    }
    [Serializable] public class Sample {
        public string bone;
        public float time, angle, foot, root;
        public bool @event;
    }
    static void Save(string key, object value) =>
        File.WriteAllText("../"+key+".json",JsonUtility.ToJson(value));

    static void Sequence(SkinnedMeshRenderer skin, string fault) {
        var track=JsonUtility.FromJson<Track>(Resources.Load<TextAsset>("model").text);
        var arm=skin.bones.Single(b=>b.name=="Arm");
        var foot=skin.bones.Single(b=>b.name=="Left");
        var start=foot.localPosition;
        var mesh=new Mesh();
        for(int i=0;i<track.times.Length;i++) {
            bool inject=i==4;
            arm.name=inject && fault=="bone" ? "Missing":"Arm";
            foot.localPosition=start+(inject && fault=="foot" ? Vector3.down*.1f:Vector3.zero);
            skin.rootBone.localPosition=inject && fault=="root" ? Vector3.right*.2f:Vector3.zero;
            arm.localRotation=Quaternion.AngleAxis(track.angles[i], Vector3.forward);
            skin.BakeMesh(mesh);
            var row=new Sample { time=track.times[i], angle=Quaternion.Angle(arm.localRotation,Quaternion.identity),
                bone=arm.name, foot=mesh.vertices.Min(v=>v.y), root=skin.rootBone.localPosition.magnitude,
                @event=track.times[i]==track.@event };
            Save(fault+i,row);
            if(fault=="wave" || inject) {
                // Synchronous Editor renders otherwise reuse the previous skinned buffer.
                var frame=new GameObject("MeasuredPose");
                frame.AddComponent<MeshFilter>().sharedMesh=mesh;
                frame.AddComponent<MeshRenderer>().sharedMaterial=skin.sharedMaterial;
                skin.enabled=false;
                PipStudy.Capture(Camera.allCameras.Single(),fault+i);
                skin.enabled=true;
                UnityEngine.Object.DestroyImmediate(frame);
            }
        }
        UnityEngine.Object.DestroyImmediate(mesh);
    }

    public static void Check() {
        EditorSceneManager.OpenScene("Assets/Study.unity");
        // Transient calibration only. Never save or replace the scene.
        GameObject.Find("Placeholder").SetActive(false);
        var prefab=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Pip.prefab");
        var skin=((GameObject)PrefabUtility.InstantiatePrefab(prefab)).GetComponent<SkinnedMeshRenderer>();
        var mat=skin.sharedMaterial;
        var copy=new Material(mat);
        skin.sharedMaterial=null;
        Save("material",PipStudy.Inspect(skin));
        skin.sharedMaterial=copy;
        copy.mainTexture=null;
        Save("texture",PipStudy.Inspect(skin));
        copy.shader=Shader.Find("Unlit/Color");
        Save("shader",PipStudy.Inspect(skin));
        skin.sharedMaterial=mat;
        var bone=skin.rootBone;
        skin.rootBone=skin.bones[1];
        Save("binding",PipStudy.Inspect(skin));
        skin.rootBone=bone;
        var original=skin.sharedMesh;
        var modified=UnityEngine.Object.Instantiate(original);
        var v=modified.vertices;
        v[0]+=Vector3.right;
        modified.vertices=v;
        modified.RecalculateBounds();
        skin.sharedMesh=modified;
        Save("positions",PipStudy.Inspect(skin));
        skin.sharedMesh=original;
        Save("corrected",PipStudy.Inspect(skin));
        PipStudy.Capture(Camera.allCameras.Single(),"corrected");
        foreach(var fault in new[]{"bone","foot","root","wave"}) Sequence(skin,fault);
    }
}
