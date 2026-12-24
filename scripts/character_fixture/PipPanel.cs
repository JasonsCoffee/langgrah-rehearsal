using System;
using System.Collections;
using System.IO;
using System.Linq;
using UnityEngine;

// Disposable interactive fixture. Automatic exercise requires an explicit launch file.
public class PipPanel : MonoBehaviour {
    public Camera view;
    public Transform arm;
    public Material paint;
    public Font font;
    public PipCue meter;
    [Serializable] class Track {
        public float[] angles, times;
        public float @event;
        public string[] labels, locales;
        public int seed;
    }
    [Serializable] class Observation {
        public string build, session, locale, scene, label, state, lighting, render, origin, version, mode;
        public int seed, pid;
        public int[] resolution;
        public float[] camera;
        public float ortho, time, angle;
        public bool binding, overflow, occluded, interaction;
        public PipCue.Result audio;
    }
    Track clip, profile;
    Transform head;
    Vector3 headRest;
    int language;
    bool running, automated;
    double start;
    TextMesh action, subtitle, languageSwitch;
    GameObject shade;
    string folder, mode;
    readonly Rect button=new Rect(602,320,234,62), toggle=new Rect(602,402,234,46);
    readonly Rect face=new Rect(203,129,208,129);
    Action wave;

    Vector3 At(float x,float y,float z) => new Vector3((x-480)*4.16f/600,1.54f+(300-y)*4.16f/600,z);
    GameObject Box(Rect rect,string hex,float z) {
        var quad=GameObject.CreatePrimitive(PrimitiveType.Quad);
        Destroy(quad.GetComponent<Collider>());
        quad.transform.position=At(rect.center.x,rect.center.y,z);
        quad.transform.localScale=new Vector3(rect.width*4.16f/600,rect.height*4.16f/600,1);
        var renderer=quad.GetComponent<Renderer>();
        renderer.sharedMaterial=paint;
        ColorUtility.TryParseHtmlString("#"+hex,out var color);
        renderer.material.color=color;
        return quad;
    }
    TextMesh Text(string value,float x,float y,int size,string hex) {
        var text=new GameObject("Caption").AddComponent<TextMesh>();
        text.transform.position=At(x,y,-2);
        text.font=font;
        text.GetComponent<MeshRenderer>().sharedMaterial=font.material;
        text.anchor=TextAnchor.MiddleCenter;
        text.fontSize=size*2;
        text.characterSize=4.16f/120;
        text.text=value;
        ColorUtility.TryParseHtmlString("#"+hex,out var color);
        text.color=color;
        return text;
    }
    void Localize(int index) {
        language=index;
        subtitle.text=index==0 ? "Little studio companion" : "Kleiner Studiofreund";
        action.text=profile.labels[index];
        languageSwitch.text=index==0 ? "Deutsch" : "English";
    }
    void Begin() {
        if(running) return;
        start=AudioSettings.dspTime+.15;
        meter.Schedule(start,clip.@event);
        running=true;
    }
    void Press(Vector2 pt) {
        if(toggle.Contains(pt)) Localize(1-language);
        if(button.Contains(pt)) wave?.Invoke();
    }
    void Pose(float time) {
        int i=1;
        while(i<clip.times.Length-1 && time>clip.times[i]) i++;
        float angle=Mathf.Lerp(clip.angles[i-1],clip.angles[i],Mathf.InverseLerp(clip.times[i-1],clip.times[i],time));
        // Direct the same keyed swing out from the visor. Counterbalance at the neck.
        float weight=Mathf.SmoothStep(0,1,Mathf.InverseLerp(60,130,angle));
        arm.localRotation=Quaternion.AngleAxis(angle,new Vector3(.78f,-.26f,.56921f).normalized);
        head.localRotation=Quaternion.AngleAxis(16*weight,Vector3.forward);
        head.localPosition=headRest+new Vector3(-.04f,.08f,0)*weight;
    }
    void Update() {
        if(!automated && Input.GetMouseButtonDown(0))
            Press(new Vector2(Input.mousePosition.x*960/Screen.width,600-Input.mousePosition.y*600/Screen.height));
        if(!running) return;
        float t=(float)(AudioSettings.dspTime-start);
        Pose(t);
        if(t>=2) running=false;
    }
    IEnumerator Start() {
        profile=JsonUtility.FromJson<Track>(Resources.Load<TextAsset>("profile").text);
        clip=JsonUtility.FromJson<Track>(Resources.Load<TextAsset>("model").text);
        head=arm.parent.Find("Head");
        headRest=head.localPosition;
        UnityEngine.Random.InitState(profile.seed);
        Box(new Rect(555,106,328,388),"123449",-1.3f);
        Box(new Rect(555,106,328,6),"4EE1C5",-1.4f);
        Text("S T U D I O    /    0 1",719,157,14,"83E8D6");
        Text("Pip",719,212,54,"FFF6DE");
        subtitle=Text("",719,266,19,"DAEBF4");
        Box(button,"65E5C5",-1.5f);
        action=Text("",719,351,24,"0E3744");
        languageSwitch=Text("",719,425,18,"D0F2F0");
        shade=Box(face,"153347",-2.5f);
        shade.SetActive(false);
        wave=Begin;
        Localize(0);
        mode=Application.isEditor ? "live":"player";
        folder=Path.GetFullPath(Path.Combine(Application.dataPath,"../.."));
        automated=File.Exists(Path.Combine(folder,mode+".launch")) &&
            !File.Exists(Path.Combine(folder,mode+".txt"));
        if(!automated) yield break;
        yield return new WaitForSecondsRealtime(1);
        wave=null;
        Press(button.center);
        Capture("binding",0,running);
        wave=Begin;
        Press(toggle.center);
        action.text="Jetzt sofort mit beiden Händen winken";
        yield return null;
        Capture("overflow",0,language==1);
        Localize(1);
        shade.SetActive(true);
        Capture("occlusion",0,language==1);
        shade.SetActive(false);
        for(int pass=0;pass<2;pass++) {
            Press(toggle.center);
            yield return null;
            Capture(pass+"rest",0,language==pass);
            Press(button.center);
            bool started=running;
            while(AudioSettings.dspTime-start<clip.@event) yield return null;
            Pose(clip.@event);
            Capture(pass+"greet",clip.@event,started);
            while(running) yield return null;
            Capture(pass+"loop",2,started && Quaternion.Angle(arm.localRotation,Quaternion.identity)<.01f);
        }
        File.WriteAllText(Path.Combine(folder,mode+".txt"),"complete");
#if UNITY_EDITOR
        UnityEditor.EditorApplication.ExitPlaymode();
#else
        Application.Quit();
#endif
    }
    void Capture(string name,float time,bool interaction) {
        string prefix=Path.Combine(folder,mode+"-"+name);
        var rt=RenderTexture.GetTemporary(960,600,24);
        var before=RenderTexture.active;
        view.targetTexture=rt;
        view.Render();
        RenderTexture.active=rt;
        var image=new Texture2D(960,600,TextureFormat.RGB24,false);
        image.ReadPixels(new Rect(0,0,960,600),0,0);
        image.Apply();
        File.WriteAllBytes(prefix+".png",image.EncodeToPNG());
        Destroy(image);
        var pos=view.transform.position;
        var launch=File.ReadAllLines(Path.Combine(folder,mode+".launch"));
        var row=new Observation {
            build=launch[0],session=launch[1],origin=Application.dataPath,mode=mode,
            pid=System.Diagnostics.Process.GetCurrentProcess().Id,version=Application.unityVersion,
            scene=gameObject.scene.path,locale=profile.locales[language],label=action.text,
            seed=profile.seed,camera=new[]{pos.x,pos.y,pos.z},ortho=view.orthographicSize,
            resolution=new[]{rt.width,rt.height},time=time,angle=Quaternion.Angle(arm.localRotation,Quaternion.identity),
            lighting=GameObject.Find("Key") && GameObject.Find("Rim") ? "studio-v1":"",
            render=UnityEngine.Rendering.GraphicsSettings.currentRenderPipeline==null ? "built-in":"",
            state=time==clip.@event ? "greet":"rest",binding=wave!=null && arm,
            overflow=action.GetComponent<Renderer>().bounds.size.x*600/4.16f>button.width,
            occluded=shade.activeSelf,interaction=interaction,audio=meter.Measure()
        };
        File.WriteAllText(prefix+".json",JsonUtility.ToJson(row));
        view.targetTexture=null;
        RenderTexture.active=before;
        RenderTexture.ReleaseTemporary(rt);
    }
}
