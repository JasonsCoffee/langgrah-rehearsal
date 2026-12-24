using System;
using System.IO;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;

[InitializeOnLoad]
public static class CreativeFixture {
    const string Scene="Assets/Study.unity";
    static CreativeFixture() {
        EditorApplication.playModeStateChanged+=state=>{
            if(state==PlayModeStateChange.EnteredEditMode && SessionState.GetBool("PipLive",false)) {
                SessionState.SetBool("PipLive",false);
                EditorApplication.Exit(0);
            }
        };
    }
    public static void Edit() {
        EditorSceneManager.OpenScene(Scene);
        SessionState.SetBool("PipLive",true);
        EditorApplication.EnterPlaymode();
    }
    static string Id(GameObject obj) => GlobalObjectId.GetGlobalObjectIdSlow(obj).ToString();
    public static void Check() {
        var scene=EditorSceneManager.OpenScene(Scene);
        var parent=GameObject.Find("Presenter");
        var capsule=parent.transform.Find("Placeholder").gameObject;
        string socket=Id(parent), original=Id(capsule);
        capsule.SetActive(false);
        var prefab=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Pip.prefab");
        var pip=(GameObject)PrefabUtility.InstantiatePrefab(prefab,parent.transform);
        pip.transform.localRotation=Quaternion.Euler(0,8,0);
        parent.transform.position=Vector3.left*1.15f;
        GameObject.Find("Stage").transform.position+=Vector3.left*1.15f;
        var panel=parent.AddComponent<PipPanel>();
        panel.view=GameObject.Find("Studio").GetComponent<Camera>();
        panel.view.gameObject.AddComponent<AudioListener>();
        panel.meter=panel.view.gameObject.AddComponent<PipCue>();
        panel.arm=pip.transform.Find("Root/Arm");
        panel.font=Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
        panel.paint=new Material(Shader.Find("Unlit/Color"));
        AssetDatabase.CreateAsset(panel.paint,"Assets/Panel.mat");
        if(!panel.arm || !panel.font || !panel.paint.shader.isSupported) throw new Exception("Panel binding");
        EditorBuildSettings.scenes=new[]{new EditorBuildSettingsScene(Scene,true)};
        EditorSceneManager.SaveScene(scene,Scene);
        AssetDatabase.SaveAssets();
        EditorSceneManager.OpenScene(Scene);
        parent=GameObject.Find("Presenter");
        capsule=parent.transform.Find("Placeholder").gameObject;
        panel=parent.GetComponent<PipPanel>();
        if(Id(parent)!=socket || Id(capsule)!=original || capsule.activeSelf || !panel.arm ||
           PrefabUtility.GetCorrespondingObjectFromSource(parent.transform.Find("Pip").gameObject)!=prefab)
            throw new Exception("Reference mismatch");
        File.WriteAllLines("../references.txt",new[]{socket,original,Id(prefab)});
    }
}
