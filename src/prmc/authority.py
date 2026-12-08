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
    blob = bytes(blob)
    with tempfile.TemporaryDirectory(prefix="prmc-blob-") as d:
        os.chmod(d, 0o700)
        p = os.path.join(d, "blob.prmc")
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o400)
        with os.fdopen(fd, "wb") as f:
            f.write(blob)
        return fn(p, command, profile)


def decode_authorized(blob, command, profile=PRODUCTION):
    """Return Lean's decoded (N, values) for in-memory bytes, or raise AuthorityError."""
    return _with_blob(blob, decode_authorized_file, command, profile)


def decode_checked(blob, command, profile=PRODUCTION):
    """Lean result, additionally compared in full (N and every value) with Python."""
    return _with_blob(blob, decode_checked_file, command, profile)
