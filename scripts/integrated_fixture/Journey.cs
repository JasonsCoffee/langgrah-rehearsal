using System;
using System.IO;
using System.Collections;
using System.Runtime.InteropServices;
using UnityEngine;

public partial class PipPanel {
    string build, candidate, session, output, pending, confirmed="rest", store, operation;
    int pid, trial, clicks;
    readonly Rect yes=new Rect(578,395,130,48), no=new Rect(722,395,130,48);
    TextMesh accept, discard;
    void Save(string path,object value) => File.WriteAllText(path,JsonUtility.ToJson(value));
    void Preview() {
        pending=confirmed=="rest"?"wave":"rest";
        if(pending=="wave") Begin();
        else {running=false;Pose(0);}
    }
    void Labels() {
        accept.text=language==0?"Confirm":"Bestätigen";
        discard.text=language==0?"Cancel":"Abbrechen";
        action.text=confirmed=="rest"?profile.labels[language]:(language==0?"Rest":"Ruhe");
    }
    void OnGUI() {
        if(!view || !view.targetTexture || !accept) return;
        DrawPanel(Screen.width,Screen.height);
    }
    public void DrawPanel(float width,float height) {
        GUI.DrawTexture(new Rect(0,0,width,height),view.targetTexture);
        var e=Event.current;
        if(e.type!=EventType.MouseDown || e.button!=0) return;
        var point=new Vector2(e.mousePosition.x*960/width,e.mousePosition.y*600/height);
        clicks++;
        if(automated) File.AppendAllText(Path.Combine(output,"events.txt"),
            clicks+" "+point.x+" "+point.y+" "+Time.frameCount+"\n");
        if(toggle.Contains(point)) { Localize(1-language); Labels(); }
        if(button.Contains(point)) wave?.Invoke();
        if(pending!=null && (yes.Contains(point)||no.Contains(point))) {
            if(yes.Contains(point)) {
                confirmed=pending;
                File.WriteAllText(store,confirmed);
            }
            pending=null;
            Labels();
            running=false;
            Pose(0);
            if(confirmed=="wave") Begin();
        }
        e.Use();
    }
#if !UNITY_EDITOR
    [DllImport("user32.dll")] static extern bool PostMessage(IntPtr h,uint msg,IntPtr w,IntPtr l);
    [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h,out uint owner);
#endif
    IEnumerator Click(Rect control) {
        int previous=clicks;
        var pt=new Vector2(control.center.x*Screen.width/960,control.center.y*Screen.height/600);
#if UNITY_EDITOR
        var game=ScriptableObject.CreateInstance<StudyWindow>();
        game.panel=this;
        game.position=new Rect(80,80,960,600);
        game.ShowPopup();
        game.Focus();
        yield return null;
        var target=control.center;
        game.SendEvent(new Event{type=EventType.MouseDown,button=0,mousePosition=target});
        game.SendEvent(new Event{type=EventType.MouseUp,button=0,mousePosition=target});
        yield return null;
        game.Close();
#else
        var window=System.Diagnostics.Process.GetCurrentProcess().MainWindowHandle;
        GetWindowThreadProcessId(window,out var owner);
        if(window==IntPtr.Zero || owner!=pid) throw new Exception("Unbound window");
        var lp=new IntPtr(((int)pt.y<<16)|(int)pt.x);
        PostMessage(window,513,new IntPtr(1),lp);
        yield return null;
        PostMessage(window,514,IntPtr.Zero,lp);
#endif
        for(int i=0;i<30 && clicks==previous;i++) yield return null;
        if(clicks!=previous+1) throw new Exception("Inconclusive pointer");
        yield return null;
    }
    [Serializable] class Step {
        public int pid, clicks;
        public string pending, confirmed, display, locale, session, stored;
    }
    void Record(int i) {
        Save(Path.Combine(output,i+".json"),new Step {pid=pid,clicks=clicks,pending=pending,
            confirmed=confirmed,display=pending??confirmed,locale=profile.locales[language],
            session=session,stored=File.Exists(store)?File.ReadAllText(store):"rest"});
    }
    IEnumerator Exercise() {
        if(operation=="restart") { Record(4); yield break; }
        int i=0;
        foreach(var rect in new[]{button,yes,button,no}) {
            yield return Click(rect);
            Record(i++);
        }
    }
    [Serializable] class Timing {
        public string device,api;
        public int warmup,vsync,fps,msaa,width,height;
        public bool shadows;
        public float[] samples;
    }
    IEnumerator Performance() {
        var data=new Timing {device=SystemInfo.graphicsDeviceName,api=SystemInfo.graphicsDeviceType.ToString(),
            vsync=QualitySettings.vSyncCount,fps=Application.targetFrameRate,msaa=QualitySettings.antiAliasing,
            shadows=QualitySettings.shadows!=ShadowQuality.Disable,width=view.targetTexture.width,
            height=view.targetTexture.height,samples=new float[360]};
        for(int i=-60;i<360;i++) {
            Pose(Time.realtimeSinceStartup%2);
            if(i>=0 && trial==5 && i%5==0) System.Threading.Thread.Sleep(75);
            yield return null;
            if(i<0) data.warmup++;
            else data.samples[i]=1000*Time.unscaledDeltaTime;
        }
        Save(Path.Combine(output,"timing.json"),data);
    }
    IEnumerator Start() {
        profile=JsonUtility.FromJson<Track>(Resources.Load<TextAsset>("profile").text);
        clip=JsonUtility.FromJson<Track>(Resources.Load<TextAsset>("model").text);
        head=arm.parent.Find("Head");
        headRest=head.localPosition;
        UnityEngine.Random.InitState(profile.seed);
        Application.runInBackground=true;
        QualitySettings.vSyncCount=0;
        QualitySettings.antiAliasing=0;
        QualitySettings.shadows=ShadowQuality.Disable;
        Application.targetFrameRate=60;
        view.targetTexture=new RenderTexture(960,600,24);
        Box(new Rect(555,106,328,396),"123449",-1.3f);
        Box(new Rect(555,106,328,6),"4EE1C5",-1.4f);
        Text("S T U D I O    /    0 1",719,157,14,"83E8D6");
        Text("Pip",719,212,54,"FFF6DE");
        subtitle=Text("",719,266,19,"DAEBF4");
        Box(button,"65E5C5",-1.5f);
        action=Text("",719,351,24,"0E3744");
        Box(yes,"28566A",-1.5f);
        Box(no,"28566A",-1.5f);
        accept=Text("",643,419,17,"FFF6DE");
        discard=Text("",787,419,17,"FFF6DE");
        languageSwitch=Text("",719,469,18,"D0F2F0");
        shade=Box(face,"153347",-2.5f);
        shade.SetActive(false);
        wave=Preview;
        mode=Application.isEditor ? "live":"player";
        folder=Path.GetFullPath(Path.Combine(Application.dataPath,"../.."));
        pid=System.Diagnostics.Process.GetCurrentProcess().Id;
        var launch=Path.Combine(folder,"execute.txt");
        automated=File.Exists(launch);
        store=Path.Combine(folder,"manual.txt");
        if(automated) {
            var args=File.ReadAllLines(launch);
            build=args[0];candidate=args[1];session=args[2];operation=args[3];
            trial=int.Parse(args[4]);language=int.Parse(args[5]);
            store=Path.Combine(folder,args[6]+".txt");
            output=Path.Combine(folder,session);
            File.WriteAllText(Path.Combine(output,"pid.txt"),pid.ToString());
        }
        if(File.Exists(store)) confirmed=File.ReadAllText(store);
        Localize(language);
        Labels();
        if(confirmed=="wave") Begin();
        if(!automated) yield break;
        yield return new WaitForSecondsRealtime(1);
        yield return Guard(operation=="capture"?Capture():operation=="performance"?Performance():Exercise());
    }
    IEnumerator Guard(IEnumerator work) {
        var stack=new System.Collections.Generic.Stack<IEnumerator>();
        stack.Push(work);
        while(stack.Count>0) {
            object next=null;
            try {
                var top=stack.Peek();
                if(!top.MoveNext()) { stack.Pop();continue; }
                next=top.Current;
            } catch(Exception e) {
                File.WriteAllText(Path.Combine(output,"error.txt"),e.ToString());
                break;
            }
            if(next is IEnumerator sub) stack.Push(sub);
            else yield return next;
        }
        File.WriteAllText(Path.Combine(folder,mode+".txt"),session);
#if UNITY_EDITOR
        UnityEditor.EditorApplication.ExitPlaymode();
#else
        Application.Quit();
#endif
    }
}
#if UNITY_EDITOR
public sealed class StudyWindow : UnityEditor.EditorWindow {
    public PipPanel panel;
    void OnGUI() {
        if(panel) panel.DrawPanel(position.width,position.height);
    }
}
#endif
