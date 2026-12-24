"""Local Pip review study, version 1. All credentials and outputs stay outside Git."""
import argparse
import json
import os
from pathlib import Path
from uuid import uuid4

import verify_integrated_media as media
from verify_integrated_media import digest, put, Pool
from unity_coder.adapters.unity.integrated_media import sample

BASE = Path(__file__).resolve().parents[1]
PROFILE = BASE/"tests/fixtures/playable_review.json"


def preflight() -> tuple[Path, Path, dict]:
    root = Path(os.environ["PREVIEW_PRIVATE"]).resolve()
    original = Path(os.environ["MEDIA_PRIVATE"]).resolve()/"c"
    private = Path(os.environ["REVIEW_PRIVATE"]).resolve()
    policy = json.loads(PROFILE.read_bytes())
    if (private != BASE.parent/"study" or private.is_symlink() or private.is_junction()
            or os.environ.get("REVIEW_GRANT") != "pip-m09"
            or digest(PROFILE.read_bytes()) != os.environ["REVIEW_CONTRACT"]
            or policy["version"] != 1):
        raise ValueError("Missing review authorization")
    media.prior.audit(root)
    cfg = media.confirm(original, policy["hostSeal"])
    if (cfg["candidate"], cfg["player"], cfg["profile"], media.prior.candidate(root)) != (
            policy["source"], policy["build"], policy["m08profile"], media.original_id()):
        raise ValueError("Original changed")
    return root, private, policy


def probes(private: Path) -> Path:
    directory = private/"probes"
    directory.mkdir()
    journey = (media.FIX/"Journey.cs").read_text()
    marker = "language=int.Parse(args[5]);"
    journey = journey.replace(marker, marker+"""
            if(language==1 && (operation=="capture" || operation=="performance")) {
                Destroy(view.targetTexture);
                view.targetTexture=new RenderTexture(1280,800,24);
            }""")
    measure = (media.FIX/"Measure.cs").read_text()
    measure = measure.replace("public float[] camera, glyph;", """
        public float[] camera, glyph, leftAnchor, rightAnchor;
        public float height, margin;""")
    measure = measure.replace("var image=new Texture2D(960,600,", """
        int w=view.targetTexture.width,h=view.targetTexture.height;
        var points=mesh.vertices.Select(v=>view.WorldToViewportPoint(skin.transform.TransformPoint(v)))
            .Select(p=>new Vector2(p.x*w,p.y*h)).ToArray();
        float[] Sole(string joint) {
            int index=Array.FindIndex(skin.bones,b=>b.name==joint);
            var foot=points.Where((p,i)=>weights[i].boneIndex0==index).ToArray();
            return new[]{(foot.Min(p=>p.x)+foot.Max(p=>p.x))/2,foot.Min(p=>p.y)};
        }
        var image=new Texture2D(w,h,""")
    measure = measure.replace("new Rect(0,0,960,600)", "new Rect(0,0,w,h)")
    measure = measure.replace("session=session,host=mode", """
            leftAnchor=Sole("Left"),rightAnchor=Sole("Right"),
            height=points.Max(p=>p.y)-points.Min(p=>p.y),
            margin=points.Min(p=>Mathf.Min(p.x,w-p.x,p.y,h-p.y)),
            session=session,host=mode""")
    for name, text in (("Journey", journey), ("Measure", measure)):
        (directory/(name+".cs")).write_text(text)
    return directory


def frames(target: Path, host: str, size: list, receipt: list, policy: dict):
    run = media.replay(target, *receipt)
    profile = dict(json.loads(media.PROFILE.read_bytes()), resolution=size)
    if run["host"] != host or run["trial"] or profile["times"] != policy["times"]:
        raise ValueError("Unexpected capture")
    for lang in policy["locales"]:
        for i in range(len(policy["times"])):
            _, row, _ = sample(target, run, profile, lang, i)
            yield lang, i, row


def capture(target: Path, policy: dict) -> None:
    for host in policy["hosts"]:
        for index, size in enumerate(policy["sizes"]):
            path = target/f"{host}-{index}.json"
            if not path.exists():
                receipt = media.run(target, host, "capture", 0, index, uuid4().hex)
                put(path, dict(receipt=receipt))
            receipt = json.loads(path.read_bytes())["receipt"]
            rows = list(frames(target, host, size, receipt, policy))
            print(host, size, len(rows), min(r["margin"] for _, _, r in rows), flush=True)


def projection(private: Path, policy: dict, name: str = "first") -> tuple[dict, dict]:
    target = private/name
    os.environ["MEDIA_HOST"] = os.environ["REVIEW_FIRST" if name == "first" else "REVIEW_NEXT"]
    cfg = media.confirm(target)
    candidate = cfg["candidate"]
    groups, files, reports = {}, {}, {}
    for host in policy["hosts"]:
        for index, (w,h) in enumerate(policy["sizes"]):
            receipt = json.loads((target/f"{host}-{index}.json").read_bytes())["receipt"]
            reports[f"{host}/{w}x{h}"] = receipt
            session = receipt[0]
            for lang, i, row in frames(target, host, [w,h], receipt, policy):
                group = f"Pip/{host}/{w}x{h}/{lang}"
                name = f"{target.name}/{session}/{lang}{i}.png"
                key = digest(name.encode())
                pin = json.loads((target/(session+".json")).read_bytes())["files"][lang+str(i)+".png"]
                files[key] = (name, pin)
                measure = (f'{row["height"]:.1f} px tall · {row["margin"]:.1f} px clear'
                           f' · soles {tuple(round(x, 2) for x in row["leftAnchor"])} / '
                           f'{tuple(round(x, 2) for x in row["rightAnchor"])}')
                groups.setdefault(group, []).append(dict(key=key, digest=pin, time=row["time"],
                    state=row["state"], camera=[row["camera"],row["ortho"]], measure=measure))
    evidence = digest(json.dumps(reports, sort_keys=True).encode())
    scope = dict(run="pip-m09", revision=os.environ["REVIEW_CONTRACT"], candidate=candidate,
                 evidence=evidence, policy=os.environ["REVIEW_CONTRACT"], reference=policy["source"],
                 build=cfg["player"], version=1)
    data = dict(available=True, ready=False, scope=scope, title="Pip · Greeting study", build=cfg["player"],
        summary=["Contract 1", "Private study", "Model calls 0", "Final reviews 1 remaining", "Quota unknown"],
        asset=["Pip"], host=policy["hosts"], size=[f"{w}x{h}" for w,h in policy["sizes"]],
        locale=policy["locales"], times=policy["times"],
        revisions=[dict(id=candidate, label="First · proposed reference", frames=groups)],
        steps=["Select English or German. Preview the wave.", "Confirm the wave. Preview rest and cancel.",
               "Restart the same player. Expect the wave."],
        limitations="Both panes initially show the same original. Fit scales display only. No final assessment yet.",
        checks="Proposed change · +5–8% height, ≤2 px per foot, ≤2 cm contact, ≥8 px clear.",
        pending="Owner direction required", results=dict(captures=reports, journeys="pending",
            performance="pending", independent="reserved", delivery=False))
    return dict(run=scope["run"], revision=scope["revision"], candidate=candidate,
                state="Awaiting direction", version=1, review=data,
                usage=dict(model_calls=0, final_reserved=1, provider_quota=None)), files


def paired(private: Path, policy: dict) -> tuple[dict, dict]:
    baseline, files = projection(private, policy)
    first = baseline["review"]
    if first["scope"]["evidence"] != os.environ["REVIEW_EVIDENCE"]:
        raise ValueError("Reference changed")
    rows = json.loads((private/"decisions.json").read_bytes())
    if not any(r["scope"] == first["scope"] and r["actor"] == "owner"
               and r["action"] == "request_changes" and r["operation"] == "larger-pip" for r in rows):
        raise ValueError("Missing owner direction")
    view, assets = projection(private, policy, "revised")
    data = view["review"]
    data["revisions"][0]["label"] = "Revised · larger Pip"
    reference = first["revisions"][0]
    reference["label"] = "Approved · first"
    data["revisions"].insert(0, reference)
    data["scope"]["reference"] = first["scope"]["evidence"]
    data["scope"]["version"] = view["version"] = 2
    data["summary"][0] = "Contract 2"
    data["limitations"] = ("Sampled motion at 0.25 s. Fit scales display only. "
                           "Targeted input in dedicated windows. Review only, no delivery.")
    results = data["results"]
    results["comparison"] = comparison(private, policy)
    results["baseline"] = first["results"]["captures"]
    results["journeys"], results["performance"] = {}, {}
    target = private/"revised"
    for host in policy["hosts"]:
        for kind in ("journey", "timing"):
            for i in range(1 if kind == "journey" else len(policy["sizes"])):
                key = host if kind == "journey" else f"{host}-{i}"
                path = target/f"{kind}-{key}.json"
                if path.is_file():
                    report = json.loads(path.read_bytes())
                    for receipt in report["receipts"]:
                        run = media.replay(target, *receipt, os.environ["REVIEW_NEXT"])
                        if run["host"] != host:
                            raise ValueError("Foreign host")
                    results["journeys" if kind == "journey" else "performance"][key] = report
    from unity_coder.core.integrated_review import admit, assess
    from unity_coder.core.integrated_journey import journeys
    from unity_coder.adapters.unity.playable_review import identity
    scope = data["scope"]
    complete = (len(results["performance"]) == 4 and len(results["journeys"]) == 2
                and all(x["passed"] is True for x in results["performance"].values())
                and all(not x["failures"] for x in results["comparison"]["profiles"].values()))
    cfg = media.confirm(target, os.environ["REVIEW_NEXT"])
    for host, report in results["journeys"].items():
        profile = dict(json.loads(media.PROFILE.read_bytes()), hosts=[host], launches=report["launches"])
        if report["failures"] or journeys(profile, scope["candidate"], cfg, report["rows"]):
            complete = False
    launches = [json.loads(path.read_bytes()) for path in sorted((private/"launch").glob("*.json"))]
    if launches:
        if any(r["candidate"] != scope["candidate"] or r["build"] != identity(target/"build")
               or r["state"] != "started" or not r["session"] or r["pid"] <= 0 for r in launches):
            raise ValueError("Reconcile launch")
        results["launches"] = launches
    complete = complete and bool(launches)
    scope["evidence"] = digest(json.dumps(results, sort_keys=True).encode())
    view["state"] = "Checking revision"
    data["pending"] = "Independent assessment and both owner decisions pending"
    if complete:
        data["checks"] = ("All 72 comparisons passed. Preview, confirm, alternative, cancel and restart "
                          "passed in both languages on both hosts. Timing passed at both sizes.")
    if (private/"judge.json").is_file():
        raw = (private/"judge.json").read_bytes()
        judge = json.loads(raw)
        rubric = json.loads(media.PROFILE.read_bytes())["rubric"]
        if (policy["review"]["model"] != "gpt-6.2-sol" or not os.environ["REVIEW_CONTRIBUTOR_MODEL"].strip()
                or digest(raw) != os.environ["REVIEW_JUDGE"] or judge["candidate"] != scope["candidate"]
                or judge["model"] != policy["review"]["model"]
                or not admit(judge, [("architect", "pip-m09", os.environ["REVIEW_CONTRIBUTOR_MODEL"])], scope["evidence"])):
            raise ValueError("Reopen independent assessment")
        results["independent"] = judge
        score = assess(rubric, judge["scores"], judge["blockers"])
        data["ready"] = complete and score["eligible"] and judge["recommend"] is True
        scope["assessment"] = digest(raw)
        view["state"] = "Owner review" if data["ready"] else "Blocked"
        data["summary"][2:4] = ["Final reviews 1 used", "0 remaining"]
        view["usage"].update(model_calls=1, final_reserved=0, tokens=None)
        data["pending"] = "Resolve mandatory findings" if not data["ready"] else "Owner decisions"
        data["limitations"] += " "+judge["limitations"]
    return view, files | assets


CHANGE = "review-playable-candidates"


def review_delta(archive: str | None) -> Path:
    """Resolve only the operator's exact selection. Never infer a route on loss."""
    from datetime import date
    if archive is None:
        parts = (CHANGE,)
    else:
        if (len(archive) != 11 + len(CHANGE) or archive[10:] != "-" + CHANGE
                or date.fromisoformat(archive[:10]).isoformat() != archive[:10]
                or os.environ.get("REVIEW_ARCHIVE_GRANT") != "inspect"):
            raise ValueError("Select an authorized dated review archive")
        parts = ("archive", archive)
    path = BASE
    for part in ("openspec", "changes", *parts, "specs", "playable-review", "spec.md"):
        path = path/part
        if path.is_symlink() or path.is_junction():
            raise ValueError("Linked review route")
    if (Path.cwd().resolve() != BASE or not path.is_file()
            or digest(path.read_bytes()) != os.environ.get("REVIEW_SPEC")):
        raise ValueError("Restore the pinned review route")
    return path


def archive_history(private: Path) -> str:
    path = private/"decisions.json"
    pin = os.environ.get("REVIEW_HISTORY")
    if not pin or path.is_symlink() or not path.is_file() or digest(path.read_bytes()) != pin:
        raise ValueError("Restore pinned decision history")
    return pin


def checked_inventory(root: Path, session: str, pin: str) -> dict[str, str]:
    """Read only local entries and compare all files to the externally pinned receipt."""
    error = "Original evidence changed. Restore the approved capture."
    try:
        if len(session) != 32 or any(c not in "0123456789abcdef" for c in session):
            raise ValueError(error)
        folder = root/session
        receipt = root/(session+".json")
        for path in (root.parent, root, receipt, folder):
            if path.is_symlink() or path.is_junction():
                raise ValueError(error)
        if not receipt.is_file() or not folder.is_dir():
            raise ValueError(error)
        raw = receipt.read_bytes()
        if digest(raw) != pin:
            raise ValueError(error)
        record = json.loads(raw)
        if not isinstance(record, dict) or record.get("session", session) != session:
            raise ValueError(error)
        expected = record.get("files")
        if not isinstance(expected, dict):
            raise ValueError(error)
        pending = [folder]
        actual = {}
        while pending:
            for entry in pending.pop().iterdir():
                if entry.is_symlink() or entry.is_junction():
                    raise ValueError(error)
                if entry.is_dir():
                    pending.append(entry)
                    continue
                name = entry.relative_to(folder).as_posix()
                if name not in expected or not entry.is_file():
                    raise ValueError(error)
                actual[name] = digest(entry.read_bytes())
        if actual != expected:
            raise ValueError(error)
        return actual
    except (OSError, ValueError, RecursionError):
        raise ValueError(error) from None


def serve(private: Path, policy: dict) -> None:
    from contextlib import contextmanager
    from unity_coder.playable_review import Media, ReviewHost, Workspace
    from unity_coder.core.storage import atomic_write, file_guard
    archive = os.environ.get("REVIEW_ARCHIVE")
    delta = review_delta(archive)
    pair = (private/"revised").exists()
    if archive:
        if not pair:
            raise ValueError("Missing archived pair")
        history_pin = archive_history(private)
    view, files = (paired if pair else projection)(private, policy)
    scope = view["review"]["scope"]
    if scope["evidence"] != os.environ["REVIEW_PAIR" if pair else "REVIEW_EVIDENCE"]:
        raise ValueError("Refresh approved sessions")
    target = private/("revised" if pair else "first")
    grant = set(os.environ.get("REVIEW_RIGHTS", "inspect").split(","))
    allowed = {"inspect", "launch", "request_changes", "reject"}
    if view["review"]["ready"]:
        allowed.update({"behavior", "visual"})
    if not archive and not grant <= allowed:
        raise ValueError("Unsupported initial grant")
    if archive:
        grant = {"inspect"}
    pinned = {}
    for folder in (private/"first", target):
        for path in folder.glob("*.json"):
            pinned[path] = digest(path.read_bytes())
    for path in (private/"launch").glob("*.json"):
        pinned[path] = digest(path.read_bytes())
    if "assessment" in scope:
        pinned[private/"judge.json"] = scope["assessment"]

    def valid() -> bool:
        try:
            if archive and any(p.is_symlink() or p.is_junction()
                               for p in (private, private/"first", target)):
                return False
            return (not (private/"revoked").exists() and review_delta(archive) == delta
                    and digest(PROFILE.read_bytes()) == scope["policy"]
                    and digest((target/"host.json").read_bytes()) == os.environ["MEDIA_HOST"]
                    and pair == (private/"revised").exists()
                    and (not archive or (archive_history(private) == history_pin
                         and all(not path.is_symlink() and digest(path.read_bytes()) == seal
                                 for path, seal in pinned.items()))))
        except (OSError, ValueError, KeyError):
            return False

    if not valid():
        raise ValueError("Review authorization unavailable")

    def actor(action: str) -> str | None:
        return "owner" if valid() and action in grant else None

    def observe() -> dict:
        media.confirm(target)
        if pair:
            media.confirm(private/"first", os.environ["REVIEW_FIRST"])
        if any(digest(path.read_bytes()) != seal for path, seal in pinned.items()):
            raise ValueError("Session changed")
        checked = set()
        if archive:
            for root, group in ((target, "captures"), (private/"first", "baseline")):
                for session, pin in view["review"]["results"].get(group, {}).values():
                    checked_inventory(root, session, pin)
                    checked.add(root/(session+".json"))
        if view["review"]["ready"]:
            for path, seal in pinned.items():
                if len(path.stem) == 32 and path not in checked:
                    checked_inventory(path.parent, path.stem, seal)
        return view

    @contextmanager
    def claim():
        pool = Pool(private, lambda: {"slots": 1}, {})
        lease = pool.acquire("review", {"slots": 1}, ("Study/Assets/Study.unity",))
        try:
            if (target/"execute.txt").exists():
                raise ValueError("Active probe")
            yield
        finally:
            pool.release(lease)

    host = ReviewHost(private, observe, actor, target/"build", claim, lambda *_: False, archive=archive)
    def authorize(key: str):
        if key in files and actor("inspect"):
            name, expected = files[key]
            root, session, image = name.split("/")
            if root not in ("first", target.name):
                return None
            source = private/root
            group = "captures" if source == target else "baseline"
            for ident, pin in view["review"]["results"][group].values():
                if ident != session:
                    continue
                if archive:
                    inventory = checked_inventory(source, session, pin)
                    if inventory.get(image) == expected and actor("inspect"):
                        return name, pin, expected
                elif digest((source/(ident+".json")).read_bytes()) == pin:
                    return pin
        return None

    session_root = private.parent/"archive-session" if archive else private
    if session_root.is_symlink() or session_root.is_junction():
        raise ValueError("Linked session directory")
    session_root.mkdir(exist_ok=True)
    with file_guard(session_root, "listener.guard"), Workspace(host, Media(private, files, authorize)) as server:
        server.timeout = .5
        session = dict(token=server.session.token, port=server.server_port)
        atomic_write(session_root, "session.json", json.dumps(session).encode())
        print("Ready", scope["candidate"], flush=True)
        try:
            while valid() and not (session_root/"stop").exists() and server.session.token:
                server.handle_request()
                if not server.session.valid(server.session.host, "http://"+server.session.host, session["token"]):
                    break
        finally:
            atomic_write(session_root, "session.json", b"{}")


def geometry(row: dict) -> dict:
    return dict(height=row["height"], margin=row["margin"], contact=[row["left"], row["right"]],
                left=row["leftAnchor"], right=row["rightAnchor"])


def comparison(private: Path, policy: dict) -> dict:
    import math
    from unity_coder.core.integrated_comparison import cue, timeline
    from unity_coder.core.playable_review import framing, route
    first, after = private/"first", private/"revised"
    profile = json.loads(media.PROFILE.read_bytes())
    graph = {"logic": [], "rig": [], "controls": [], "cue": [],
             "scene": ["logic", "rig", "controls", "cue"], "playtest": ["scene"]}
    impact = route(graph, {"rig"}, {"scene"}, {"playtest"})
    preserved = {}
    for name in ("Journey.cs", "Measure.cs", "PipPanel.cs", "PipCue.cs", "Study.unity", "Pip.asset"):
        a, b = ((folder/"Study/Assets"/name).read_bytes() for folder in (first, after))
        if a != b:
            raise ValueError("Widen impact for "+name)
        preserved[name] = digest(a)
    result = {}
    for host in policy["hosts"]:
        for index, size in enumerate(policy["sizes"]):
            runs = []
            for target, seal in ((first, "REVIEW_FIRST"), (after, "REVIEW_NEXT")):
                receipt = json.loads((target/f"{host}-{index}.json").read_bytes())["receipt"]
                run = media.replay(target, *receipt, os.environ[seal])
                media.pointer(target/run["session"], [profile["controls"]["preview"]]*2)
                runs.append(run)
            for lang in policy["locales"]:
                gain, drift, margin, contact, rows = [], [], [], [], []
                failures = []
                for i in range(len(policy["times"])):
                    (_, a, before), (_, b, observed) = [
                        sample(target, run, dict(profile, resolution=size), lang, i)
                        for target, run in zip((first, after), runs, strict=True)]
                    errors = framing(policy, geometry(a), geometry(b))
                    gain.append(b["height"]/a["height"]-1)
                    drift.append([math.dist(a[k], b[k]) for k in ("leftAnchor", "rightAnchor")])
                    margin.append(b["margin"])
                    contact.extend(abs(b[k]) for k in ("left", "right"))
                    w, h = size
                    start = int(555*w/960)
                    if any(before[(y*w+start)*3:(y+1)*w*3] != observed[(y*w+start)*3:(y+1)*w*3]
                           for y in range(h)):
                        errors.append("control panel changed")
                    if (not b["binding"] or not b["interaction"] or b["label"] != profile["labels"][lang]
                            or a["glyph"] != b["glyph"] or observed == before):
                        errors.append("binding or unchanged frame")
                    if errors:
                        failures.append([i, errors])
                    rows.append(b)
                sound = rows[-1]["audio"]
                if not cue(profile, sound["onset"], sound["duration"]) or not sound["peak"] > 0:
                    failures.append("sound")
                motion = timeline(profile, rows)
                if motion:
                    failures.append(motion)
                result[f"{host}/{size[0]}/{lang}"] = dict(gain=[min(gain),max(gain)],
                    drift=list(map(max,zip(*drift))), margin=min(margin), contact=max(contact),
                    onset=sound["onset"], failures=failures)
    return dict(profiles=result, impact=impact, preserved=preserved, redispatches=0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, epilog=(
        "For read-only serve set REVIEW_ARCHIVE to the exact dated change name, "
        "REVIEW_ARCHIVE_GRANT to inspect and supply REVIEW_SPEC and REVIEW_HISTORY pins."))
    parser.add_argument("op", choices=("preflight", "stage", "capture", "report", "serve", "revise", "renew", "exercise", "compare"))
    args = parser.parse_args()
    if "REVIEW_ARCHIVE" in os.environ and args.op != "serve":
        parser.error("Archived sessions support serve only")
    root, private, policy = preflight()
    if args.op == "preflight":
        print(digest(PROFILE.read_bytes()), policy["source"], policy["build"], policy["review"])
        return
    if args.op == "compare":
        report = comparison(private, policy)
        print(json.dumps(report))
        return
    if args.op == "report":
        print((paired if (private/"revised").exists() else projection)(private, policy)[0]["review"]["scope"])
        return
    if args.op == "serve":
        serve(private, policy)
        return
    private.mkdir(exist_ok=True)
    pool = Pool(private, lambda: {"slots": 1}, {})
    target = private/"first"
    if args.op == "revise":
        scope = projection(private, policy)[0]["review"]["scope"]
        rows = json.loads((private/"decisions.json").read_bytes())
        if (scope["evidence"] != os.environ["REVIEW_EVIDENCE"] or len(rows) != 1
                or rows[0]["actor"] != "owner" or rows[0]["scope"] != scope
                or rows[0]["operation"] != "larger-pip" or rows[0]["action"] != "request_changes"):
            raise ValueError("Missing revision request")
        original = media.prior.successor(root)
        data = (original/"Study/Assets/Pip.prefab").read_bytes()
        prefix, bone = data.split(b"m_Name: Root")
        larger = prefix+b"m_Name: Root"+bone.replace(b"m_LocalScale: {x: 1, y: 1, z: 1}",
                              b"m_LocalScale: {x: 1.06, y: 1.06, z: 1.06}", 1)
        if larger == data or larger.count(b"0.31, y: 0.37") != 2:
            raise ValueError("Unexpected rig")
        larger = larger.replace(b"0.31, y: 0.37", b"0.29245283, y: 0.37")
        expected = target/"Study/Assets"
        for name in ("Journey.cs", "Measure.cs"):
            text = (private/"probes"/name).read_text().replace("trial=int.Parse(args[4]);", "trial=0;")
            if text != (expected/name).read_text():
                raise ValueError("Probe changed")
        media.stage(root, private/"revised", original, pool, False, private/"probes", larger)
    elif args.op == "stage":
        media.stage(root, target, media.prior.successor(root), pool, False, probes(private))
    elif args.op in ("capture", "renew", "exercise"):
        if args.op != "capture":
            target = private/"revised"
            os.environ["MEDIA_HOST"] = os.environ["REVIEW_NEXT"]
        else:
            os.environ["MEDIA_HOST"] = os.environ["REVIEW_FIRST"]
        claim = pool.acquire("review", {"slots": 1}, ("Study/Assets/Study.unity",))
        try:
            if args.op == "exercise":
                profile = json.loads(media.PROFILE.read_bytes())
                for host in policy["hosts"]:
                    for index, size in enumerate(policy["sizes"]):
                        path = target/f"timing-{host}-{index}.json"
                        if not path.exists():
                            report = media.timing(target, host, dict(profile, resolution=size,
                                                  performance=policy["performance"]), 0, index)
                            print(path.name, put(path, report), report.get("p95"), flush=True)
                    path = target/f"journey-{host}.json"
                    if not path.exists():
                        report = media.journey(target, host, profile)
                        print(path.name, put(path, report), report["failures"], flush=True)
            else:
                capture(target, policy)
        finally:
            pool.release(claim)


if __name__ == "__main__":
    main()
