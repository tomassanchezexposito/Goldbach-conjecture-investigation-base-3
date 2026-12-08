"""Fail-closed authority interface (06.1c). Python optimization never decides acceptance.

Every public function here returns data ONLY when the pinned Lean authority accepted the
exact snapshot bytes, under the resource profile of `authority_guard`. Empty, truncated or
malformed output, a non-zero exit status, a signal, a timeout, a budget violation, or any
disagreement with the optimized Python decoder raise `AuthorityError`.

The historical `prmc.Archive` API is NOT an authority: values it returns without passing
through these functions are unauthenticated, uncertified Python results.
"""
import os
import tempfile

import authority_guard as _g
from authority_guard import (AuthorityError, AuthorityResult, Outcome, PRODUCTION, DEVELOPMENT,
                             Profile, run_authority, decode_authorized_file, decode_checked_file)

__all__ = ["AuthorityError", "AuthorityResult", "Outcome", "Profile", "PRODUCTION", "DEVELOPMENT",
           "run_authority", "decode_authorized", "decode_checked",
           "decode_authorized_file", "decode_checked_file"]


def _with_blob(blob, fn, command, profile):
    # Reject unsupported platforms before copying bytes or creating scratch files.
    if not _g.local_platform_supported():
        raise AuthorityError(AuthorityResult(Outcome.UNAVAILABLE, reason=_g.PLATFORM_DENIAL))
    if not isinstance(blob, (bytes, bytearray, memoryview)):
        raise AuthorityError(AuthorityResult(Outcome.UNAVAILABLE, reason="expected bytes-like archive"))
    try:
        # nbytes is the buffer length, including non-byte element sizes. Do not
        # invoke arbitrary __bytes__ methods or allocate from an integer argument.
        with memoryview(blob) as view:
            if view.nbytes > profile.max_file:
                raise AuthorityError(AuthorityResult(Outcome.RESOURCE_LIMIT,
                                                     reason="archive exceeds profile before copying"))
            data = view.tobytes()
        with tempfile.TemporaryDirectory(prefix="prmc-blob-") as d:
            os.chmod(d, 0o700)
            p = os.path.join(d, "blob.prmc")
            fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o400)
            with os.fdopen(fd, "wb") as f:
                f.write(data)
            return fn(p, command, profile)
    except (OSError, ValueError, BufferError) as e:
        raise AuthorityError(AuthorityResult(Outcome.UNAVAILABLE, reason=str(e))) from e

def decode_authorized(blob, command, profile=PRODUCTION):
    """Return Lean's decoded (N, values) for in-memory bytes, or raise AuthorityError."""
    return _with_blob(blob, decode_authorized_file, command, profile)


def decode_checked(blob, command, profile=PRODUCTION):
    """Lean result, additionally compared in full (N and every value) with Python."""
    return _with_blob(blob, decode_checked_file, command, profile)
