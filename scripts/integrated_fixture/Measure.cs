using UnityEngine;
using System;
using System.IO;
using System.Linq;
using System.Collections;

// The host composes this partial with the original panel's serialized fields and pose.
public partial class PipPanel {
    [Serializable] public class Sample {
        public string host, build, candidate, session, locale, state, scene, lighting, render, color,
                      label, device, api, origin, version;
        public float time, angle, left, right, root, ortho;
        public int seed, pid;
        public float[] camera, glyph;
        public int[] resolution;
        public bool binding, interaction, @event;
        public PipCue.Result audio;
    }
    float[] Glyph() {
        var bounds=action.GetComponent<Renderer>().bounds;
        var a=view.WorldToViewportPoint(bounds.min);
        var b=view.WorldToViewportPoint(bounds.max);
        return new[]{a.x*960,(1-b.y)*600,(b.x-a.x)*960,(b.y-a.y)*600};
    }
    void Measure(string prefix,float t) {
        var skin=arm.GetComponentInParent<SkinnedMeshRenderer>();
        var mesh=new Mesh();
        skin.BakeMesh(mesh);
        var weights=skin.sharedMesh.boneWeights;
        float Height(string joint) {
            int index=Array.FindIndex(skin.bones,b=>b.name==joint);
            return mesh.vertices.Where((v,i)=>weights[i].boneIndex0==index)
                .Min(v=>skin.transform.TransformPoint(v).y);
        }
        var pos=view.transform.position;
        var image=new Texture2D(960,600,TextureFormat.RGB24,false);
        var old=RenderTexture.active;
        view.Render();
        RenderTexture.active=view.targetTexture;
        image.ReadPixels(new Rect(0,0,960,600),0,0);
        image.Apply();
        File.WriteAllBytes(prefix+".rgb",image.GetRawTextureData());
        File.WriteAllBytes(prefix+".png",image.EncodeToPNG());
        var sample=new Sample {
            session=session,host=mode,build=build,candidate=candidate,origin=Application.dataPath,
            version=Application.unityVersion,pid=pid,scene=gameObject.scene.path,
            time=t,angle=Quaternion.Angle(arm.localRotation,Quaternion.identity),
            left=Height("Left"),right=Height("Right"),root=skin.rootBone.localPosition.magnitude,
            camera=new[]{pos.x,pos.y,pos.z},ortho=view.orthographicSize,seed=profile.seed,
            lighting=GameObject.Find("Key") && GameObject.Find("Rim") ? "studio-v1":"",
            render=UnityEngine.Rendering.GraphicsSettings.currentRenderPipeline==null ? "built-in":"",
            color="RGB24-sRGB-top-left",resolution=new[]{image.width,image.height},
            locale=profile.locales[language],state=t==0||t==2?"rest":"greet",
            label=action.text,glyph=Glyph(),binding=wave!=null && arm,interaction=pending=="wave",
            @event=t==clip.@event,audio=meter.Measure(),device=SystemInfo.graphicsDeviceName,
            api=SystemInfo.graphicsDeviceType.ToString()
        };
        Save(prefix+".json",sample);
        RenderTexture.active=old;
        Destroy(image);
        Destroy(mesh);
    }
    IEnumerator Capture() {
        var leg=arm.parent.Find("Left");
        var original=leg.localPosition;
        for(int lang=0;lang<2;lang++) {
            Localize(lang);
            Labels();
            pending=null;
            wave=trial==3 ? (Action)null : Preview;
            shade.SetActive(trial==1);
            if(trial==2 && lang==1) action.text="Jetzt sofort mit beiden Händen winken";
            yield return null;
            yield return Click(button);
            // Separate continuous playback from deterministic readback stalls.
            while(running) yield return null;
            for(int i=0;i<clip.times.Length;i++) {
                float t=clip.times[i];
                Pose(t);
                leg.localPosition=original+(trial==4 && t>=.75f && t<=1.25f ? Vector3.down*.08f:Vector3.zero);
                yield return null;
                Measure(Path.Combine(output,profile.locales[lang]+i),t);
            }
        }
    }
}
