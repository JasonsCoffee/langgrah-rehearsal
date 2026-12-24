using UnityEngine;
using System;
using System.IO;

public sealed class PipCue : MonoBehaviour {
    [Serializable] public class Result {
        public double onset, duration;
        public float peak;
        public int rate, samples;
    }
    double start, first, last;
    float peak;
    int rate;
    AudioSource source;
    readonly object gate=new object();

    public void Schedule(double origin, float marker) {
        rate=AudioSettings.outputSampleRate;
        lock(gate) {
            start=origin;
            first=double.PositiveInfinity;
            last=0;
            peak=0;
        }
        if(!source) {
            var speaker=new GameObject("Chime");
            speaker.transform.SetParent(transform,false);
            source=speaker.AddComponent<AudioSource>();
            source.playOnAwake=false;
        }
        source.clip=Resources.Load<AudioClip>("cue");
        source.PlayScheduled(origin+marker);
    }
    void OnAudioFilterRead(float[] data,int channels) {
        double time=AudioSettings.dspTime;
        lock(gate) {
            if(rate<=0) return;
            for(int i=0;i<data.Length;i+=channels) {
                float value=Math.Abs(data[i]);
                if(value<.001f) continue;
                double stamp=time+(double)(i/channels)/rate;
                first=Math.Min(first,stamp);
                last=Math.Max(last,stamp);
                peak=Math.Max(peak,value);
            }
        }
    }
    public Result Measure() {
        var clip=Resources.Load<AudioClip>("cue");
        lock(gate) return new Result{onset=peak>0 ? first-start:-1, duration=peak>0 ? last-first:0,
            peak=peak, rate=rate, samples=clip.samples};
    }
}
