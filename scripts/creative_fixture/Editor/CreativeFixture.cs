using System;
using System.IO;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEditor;
using UnityEditor.SceneManagement;

public static class CreativeFixture
{
    static void Report(string mode, string detail)
    {
        var id = System.Diagnostics.Process.GetCurrentProcess().Id;
        File.WriteAllLines("../" + mode + ".txt", new[] {
            Application.dataPath, Application.unityVersion, id.ToString(),
            File.ReadAllText("Assets/Resources/Identity.txt"),
            File.ReadAllText("Assets/Resources/Launch.txt"), mode, detail });
    }

    static Sprite Import(string name)
    {
        var path = "Assets/" + name + ".png";
        var importer = (TextureImporter)AssetImporter.GetAtPath(path);
        importer.textureType = TextureImporterType.Sprite;
        importer.spriteImportMode = SpriteImportMode.Single;
        importer.textureCompression = TextureImporterCompression.Uncompressed;
        importer.isReadable = true;
        importer.mipmapEnabled = false;
        importer.SaveAndReimport();
        var sprite = AssetDatabase.LoadAssetAtPath<Sprite>(path);
        if (sprite == null || sprite.rect != new Rect(0, 0, 64, 64)
            || sprite.texture.GetPixel(0, 0).a != 0 || sprite.texture.GetPixel(32, 32).a != 1)
            throw new InvalidDataException(path);
        File.WriteAllBytes("../" + name + ".rgba", Array.ConvertAll(sprite.texture.GetPixels32(),
            c => c.a));
        return sprite;
    }

    public static void Check()
    {
        if (!Application.isBatchMode) throw new InvalidOperationException();
        Import("python");
        Import("node");
        Report("batch", "two sprites imported");
    }

    public static void Edit()
    {
        try
        {
            if (Application.isBatchMode) throw new InvalidOperationException();
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);
            var camera = new GameObject("Camera").AddComponent<Camera>();
            camera.orthographic = true;
            camera.orthographicSize = 2.4f;
            camera.transform.position = new Vector3(0,0,-10);
            camera.clearFlags = CameraClearFlags.SolidColor;
            camera.backgroundColor = new Color32(20, 29, 48, 255);
            camera.gameObject.AddComponent<Preview>();
            int side = -1;
            foreach (var name in new[] {"python", "node"})
            {
                var item = new GameObject(name).AddComponent<SpriteRenderer>();
                item.sprite = AssetDatabase.LoadAssetAtPath<Sprite>("Assets/" + name + ".png");
                item.transform.position = new Vector3(side * 1.3f, 0, 0);
                item.transform.localScale = Vector3.one * 3f;
                side = 1;
            }
            const string path = "Assets/Study.unity";
            if (!EditorSceneManager.SaveScene(scene, path)) throw new IOException();
            EditorBuildSettings.scenes = new[] { new EditorBuildSettingsScene(path, true) };
            AssetDatabase.SaveAssets();
            Report("live", "Study scene saved");
            EditorApplication.Exit(0);
        }
        catch (Exception e)
        {
            Debug.LogException(e);
            EditorApplication.Exit(1);
        }
    }
}
