using System.IO;
using Unity.Pipeline.Commands;
using UnityEditor;
using UnityEngine;

namespace UnityCoder
{
    internal static class VerificationCommands
    {
        [CliGroupCommand("framework", "Check verification host identity and readiness.",
            Effect = CommandEffect.ReadOnly)]
        internal static ExitCode Capabilities(CommandContext cmd)
        {
            var capabilities = UnityCoderVerifier.Capabilities();
            cmd.Result.Write(new {
                project = Path.GetFullPath(Path.Combine(Application.dataPath, "..")),
                version = Application.unityVersion,
                protocol = (int)capabilities["protocol"],
                modes = capabilities["modes"].ToObject<string[]>(),
                ready = (bool)capabilities["ready"] && !EditorApplication.isPlayingOrWillChangePlaymode,
                active_ticket = (string)capabilities["active_ticket"]
            });
            return ExitCode.Success;
        }

        [CliGroupCommand("framework", "Submit a durable compile or EditMode verification ticket.",
            Effect = CommandEffect.Additive, MayReloadDomain = true)]
        internal static ExitCode Verify(CommandContext cmd,
            [CliArg("ticket", "SHA-256 of the host's verification request", Required = true)] string ticket)
        {
            UnityCoderVerifier.Begin(ticket);
            cmd.Result.Write(new { ticket });
            return ExitCode.Success;
        }
    }
}
