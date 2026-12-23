"""Trusted synthetic host. No provider, workstation or editor probes."""
from dataclasses import replace


LIMITS = dict(cpu=4, gpu=2, memory=10, storage=12, seconds=40, slots=2, quota=2, queue=2)
WORK = dict(cpu=1, memory=2, slots=1, quota=1, seconds=4, storage=1, queue=1)
HEAVY = dict(memory=5, gpu=1, slots=1, cpu=1, seconds=8, storage=2, queue=1)
RESPONSE_LIMIT = 2


class Host:
    def __init__(self, root):
        from unity_coder.core.production_scheduling import Job
        from unity_coder.core.resource_admission import Pool
        from unity_coder.core.tool_sessions import Session, Tool
        self.time = 0
        self.free = LIMITS.copy()
        self.pool = Pool(root, lambda: self.free.copy(), dict(memory=2))
        self.peer = Pool(root, lambda: self.free.copy(), dict(memory=2))
        self.session = Session("framework", "project", "editor", "pid@start", "rev")
        self.tool = Tool("editor", (2, 1), "live", ("verify",), ("inspect",), 100)
        self.jobs = {k: Job(k, WORK) for k in ("A", "B", "C")}
        self.jobs["I"] = Job("I", WORK, needs=("A", "B"))
        self.trace = []
        self.models = []
        self.denials = {}
        self.passed = {}

    def schedule(self, run="run", revision="contract"):
        from unity_coder.core.production_scheduling import Job, Schedule

        def describe(unit, stage, candidate):
            self.trace.append((unit, stage, candidate))
            if stage == "verify":
                return Job(unit, HEAVY, session=replace(self.session, revision=candidate))
            return self.jobs.get(unit, Job(unit, WORK))

        return Schedule(self.pool, run, revision, describe,
                        lambda job: self.denials.get(job.unit),
                        lambda key: self.passed.get(key),
                        lambda job: self.tool.problem("editor", (2, 0), "live", "verify",
                                                      "inspect", self.time) if job.session else None)

    def interactive(self):
        self.time += 1 if self.pool.used().get("memory", 0) <= self.free["memory"] - 2 else 5
        return self.time
