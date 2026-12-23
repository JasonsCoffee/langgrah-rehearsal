using UnityEngine;
using System.Collections;
using System.IO;

public class Preview : MonoBehaviour
{
    IEnumerator Start()
    {
        if (Application.isEditor) yield break;
        var folder = Path.GetFullPath(Path.Combine(Application.dataPath, "../.."));
        while (!UnityEngine.Rendering.SplashScreen.isFinished) yield return null;
        var amber = GameObject.Find("node");
        amber.SetActive(false);
        yield return new WaitForSecondsRealtime(1);
        yield return new WaitForEndOfFrame();
        var prior = ScreenCapture.CaptureScreenshotAsTexture();
        var mint = prior.GetPixel(prior.width * 27 / 80, prior.height / 2);
        if (mint.g <= mint.r) { Application.Quit(2); yield break; }
        var priorBytes = prior.EncodeToPNG();
        File.WriteAllBytes(Path.Combine(folder, "prior.png"), priorBytes);
        amber.SetActive(true);
        yield return null;
        yield return new WaitForEndOfFrame();
        var image = ScreenCapture.CaptureScreenshotAsTexture();
        var right = image.GetPixel(image.width * 53 / 80, image.height / 2);
        if (right.r <= right.g || right.g <= right.b) { Application.Quit(3); yield break; }
        var bytes = image.EncodeToPNG();
        File.WriteAllBytes(Path.Combine(folder, "preview.png"), bytes);
        File.WriteAllLines(Path.Combine(folder, "player.txt"), new[] {
            Application.dataPath, Application.unityVersion,
            System.Diagnostics.Process.GetCurrentProcess().Id.ToString(),
            Resources.Load<TextAsset>("Identity").text,
            Resources.Load<TextAsset>("Launch").text, "player",
            System.BitConverter.ToString(System.Security.Cryptography.SHA256.Create().ComputeHash(priorBytes)).Replace("-", ""),
            System.BitConverter.ToString(System.Security.Cryptography.SHA256.Create().ComputeHash(bytes)).Replace("-", "") });
        Application.Quit();
    }
}
