"""One canonical scene claim around one published dependency closure."""
from collections.abc import Callable
from hashlib import sha256

from .core.production_artifacts import Artifact, Pin, Registry
from .core.resource_admission import Pool


def integrate(registry: Registry, pool: Pool, scene: str, bundle: Pin,
              approved: Callable[[Pin], bool], write: Callable[[Artifact, bytes], bytes],
              verify: Callable[[bytes], bool]) -> str:
    """The host supplies a canonical scene key and a private staging writer."""
    claim = pool.acquire(scene, {"slots": 1}, (scene,))
    started = False

    def stage(item: Artifact, data: bytes) -> str:
        nonlocal started
        pool.check(claim)
        if approved(bundle) is not True:
            raise ValueError("Replacement denied")
        started = True
        candidate = write(item, data)
        if not candidate or verify(candidate) is not True or approved(bundle) is not True:
            raise ValueError("Withhold staged candidate")
        pool.check(claim)
        return sha256(candidate).hexdigest()

    try:
        result = registry.use(bundle, "integrator", stage)
    except BaseException:
        if not started:
            pool.release(claim)
        raise
    pool.release(claim)
    return result
