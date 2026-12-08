"""Optional exact native cross-check of the authoritative sequence.
The trusted Lean command decides acceptance. Native cannot authorize or return
unverified data. Run in the cgroup envelope with operator-controlled commands."""
import dataclasses, os, subprocess, tempfile
from authority_guard import (run_authority,snapshot_file,PRODUCTION,Outcome,
                             AuthorityError,AuthorityResult,parse_authority_output,
                             local_platform_supported,PLATFORM_DENIAL)

def decode_native_checked_file(path, lean_command, native_command, profile=PRODUCTION):
    if not local_platform_supported():
        raise AuthorityError(AuthorityResult(Outcome.UNAVAILABLE,reason=PLATFORM_DENIAL))
    with tempfile.TemporaryDirectory(prefix="prmc-native-gate-") as work:
        os.chmod(work,0o700)
        try:
            snap,_=snapshot_file(path,profile,work)
        except OverflowError as e:
            raise AuthorityError(AuthorityResult(Outcome.RESOURCE_LIMIT,reason=str(e))) from e
        except (OSError,ValueError) as e:
            raise AuthorityError(AuthorityResult(Outcome.UNAVAILABLE,reason=str(e))) from e
        r=run_authority(snap,lean_command,profile)
        if not r.accepted:raise AuthorityError(r)
        # Native command is trusted, file is already authorized. This optional
        # comparison uses a bounded on-disk stream and the worker's cgroup.
        try:
            import resource
            def limit():
                resource.setrlimit(resource.RLIMIT_FSIZE,(profile.max_stdout(),profile.max_stdout()))
                resource.setrlimit(resource.RLIMIT_CORE,(0,0))
            with tempfile.TemporaryFile() as output:
                p=subprocess.run([*native_command,"decode",snap],stdout=output,stderr=subprocess.DEVNULL,
                                 timeout=profile.wall_seconds,preexec_fn=limit,check=False)
                output.seek(0)
                data=output.read(profile.max_stdout()+1)
            if p.returncode!=0 or len(data)>profile.max_stdout():
                raise ValueError("native failed or output exceeded profile")
            N,xs=parse_authority_output(data)
            if N!=r.N or xs!=r.values:raise ValueError("native disagrees with Lean")
        except (OSError,ValueError,subprocess.TimeoutExpired) as e:
            raise AuthorityError(dataclasses.replace(r,outcome=Outcome.UNAVAILABLE,N=None,values=(),reason=str(e))) from e
        return r.N,r.values
