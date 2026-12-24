using UnityEngine;
using UnityEditor;
using System.IO;

[InitializeOnLoad]
public static class CreativeFixture {
    static double origin;
    static PipCue meter;
    static CreativeFixture() {
        EditorApplication.playModeStateChanged+=Changed;
    }
    public static void Edit() {
        SessionState.SetBool("PipAudio",true);
        EditorApplication.EnterPlaymode();
    }
    static void Changed(PlayModeStateChange state) {
        if(!SessionState.GetBool("PipAudio",false)) return;
        if(state==PlayModeStateChange.EnteredPlayMode) {
            var obj=new GameObject("CueMonitor");
            foreach(var listener in Object.FindObjectsByType<AudioListener>(FindObjectsSortMode.None))
                listener.enabled=false;
            obj.AddComponent<AudioListener>();
            meter=obj.AddComponent<PipCue>();
            origin=AudioSettings.dspTime+.5;
            var track=JsonUtility.FromJson<Track>(Resources.Load<TextAsset>("model").text);
            meter.Schedule(origin,track.@event);
            EditorApplication.update+=Check;
        }
        if(state==PlayModeStateChange.EnteredEditMode) {
            SessionState.SetBool("PipAudio",false);
            EditorApplication.Exit(0);
        }
    }
    [System.Serializable] class Track { public float @event; }
    static void Check() {
        if(AudioSettings.dspTime-origin<2) return;
        EditorApplication.update-=Check;
        File.WriteAllText("../live.txt",JsonUtility.ToJson(meter.Measure()));
        EditorApplication.ExitPlaymode();
    }
}
