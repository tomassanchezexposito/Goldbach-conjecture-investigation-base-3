/* PRMC 06.1c trusted external primitives (SHA-256, one standard Zstd frame).
 * No PRMC parsing. Windows experimental port; unchanged SHA/Zstd checks.
 *
 * usage: prmc-helper MODE LIMIT SRC DST
 *   MODE  = sha | zstd
 *   LIMIT = decimal, no sign, <= 1 GiB (sha requires exactly 32)
 *   SRC   = regular file, read through O_NOFOLLOW, size <= 1 GiB
 *   DST   = must NOT exist; created with O_CREAT|O_EXCL|O_NOFOLLOW, mode 0600
 *
 * Exit status contract (classified by the Lean shell, see PrimeIORefinement.Resp):
 *   0  success: DST holds exactly the answer to this request
 *   3  INVALID: the request bytes are rejected by the format contract
 *      (not a single standard frame, bad magic, trailing data, unknown or
 *       oversized content size, dictionary required, corrupt data)
 *   4  PROFILE: the frame is well formed but exceeds the deployment window profile
 *   2  ENVIRONMENT: usage, I/O, allocation, or any other operational failure
 * Any other status, a signal, or a timeout is treated as ENVIRONMENT by the caller.
 * On any non-zero status DST is removed (best effort) so no residual data survives.
 */
#include <openssl/sha.h>
#include <zstd.h>
#include <errno.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <windows.h>
#include <wchar.h>

#define MAX_IO (1ULL << 30)
#ifndef PRMC_MAX_WINDOW
#define PRMC_MAX_WINDOW (8ULL << 20)
#endif
enum { OK = 0, ENV = 2, INVALID = 3, PROFILE = 4 };

static const wchar_t *g_dst = NULL;
static int fail(int code) { if (g_dst) DeleteFileW(g_dst); return code; }

static int parse_limit(const wchar_t *s, unsigned long long *out) {
  if (!*s || wcslen(s) > 10) return 0;
  unsigned long long v = 0;
  for (const wchar_t *p = s; *p; ++p) {
    if (*p < '0' || *p > '9') return 0;
    v = v * 10 + (unsigned)(*p - '0');
  }
  if (s[0] == '0' && s[1]) return 0; /* canonical decimal only */
  if (v > MAX_IO) return 0;
  *out = v;
  return 1;
}

static int read_regular(const wchar_t *path, unsigned char **buf, size_t *len) {
  HANDLE f = CreateFileW(path, GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING,
    FILE_FLAG_OPEN_REPARSE_POINT | FILE_FLAG_SEQUENTIAL_SCAN, NULL);
  if (f == INVALID_HANDLE_VALUE) return 0;
  BY_HANDLE_FILE_INFORMATION info;
  LARGE_INTEGER sz;
  if (GetFileType(f) != FILE_TYPE_DISK || !GetFileInformationByHandle(f, &info) ||
      (info.dwFileAttributes & (FILE_ATTRIBUTE_DIRECTORY | FILE_ATTRIBUTE_REPARSE_POINT)) ||
      !GetFileSizeEx(f, &sz) || sz.QuadPart < 0 || (unsigned long long)sz.QuadPart > MAX_IO) {
    CloseHandle(f); return 0;
  }
  size_t n = (size_t)sz.QuadPart;
  unsigned char *b = malloc(n ? n : 1);
  if (!b) { CloseHandle(f); return 0; }
  size_t got = 0;
  while (got < n) {
    DWORD r = 0, want = (DWORD)((n-got) > 1048576 ? 1048576 : (n-got));
    if (!ReadFile(f, b+got, want, &r, NULL) || r == 0) {free(b); CloseHandle(f); return 0;}
    got += r;
  }
  unsigned char extra; DWORD r=0;
  BOOL ok=ReadFile(f,&extra,1,&r,NULL);
  CloseHandle(f);
  if (!ok || r != 0) { free(b); return 0; }
  *buf=b; *len=n; return 1;
}

/* RFC 8878 3.1.1.1: window size of a non-single-segment frame. */
static int window_ok(const unsigned char *src, size_t n) {
  if (n < 6) return 0;
  unsigned char fhd = src[4];
  if (fhd & 0x20) return 1; /* single segment: window = content size, bounded by LIMIT */
  unsigned char wd = src[5];
  unsigned long long base = 1ULL << (10 + (wd >> 3));
  unsigned long long window = base + (base / 8) * (wd & 7);
  return window <= PRMC_MAX_WINDOW;
}

int wmain(int argc, wchar_t **argv) {
  if (argc != 5) return ENV;
  unsigned long long limit;
  if (!parse_limit(argv[2], &limit)) return ENV;
  int sha = !wcscmp(argv[1], L"sha"), zst = !wcscmp(argv[1], L"zstd");
  if (!sha && !zst) return ENV;
  if (sha && limit != 32) return ENV;
  unsigned char *src = NULL; size_t n = 0;
  if (!read_regular(argv[3], &src, &n)) return ENV;
  unsigned char digest[32], *out = NULL; size_t outlen = 0; int allocated = 0;
  if (sha) {
    if (!SHA256(src, n, digest)) { free(src); return ENV; }
    out = digest; outlen = 32;
  } else {
    if (n < 4 || memcmp(src, "\x28\xb5\x2f\xfd", 4) != 0) { free(src); return INVALID; }
    size_t frame = ZSTD_findFrameCompressedSize(src, n);
    if (ZSTD_isError(frame) || frame != n) { free(src); return INVALID; }   /* trailing/concatenated */
    unsigned long long size = ZSTD_getFrameContentSize(src, n);
    if (size == ZSTD_CONTENTSIZE_UNKNOWN || size == ZSTD_CONTENTSIZE_ERROR || size > limit) {
      free(src); return INVALID;
    }
    if (ZSTD_getDictID_fromFrame(src, n) != 0) { free(src); return INVALID; }
    if (!window_ok(src, n)) { free(src); return PROFILE; }
    outlen = (size_t)size;
    out = malloc(outlen ? outlen : 1); allocated = 1;
    if (!out) { free(src); return ENV; }
    size_t got = ZSTD_decompress(out, outlen, src, n);
    if (ZSTD_isError(got) || got != outlen) { free(out); free(src); return INVALID; }
  }
  free(src);
  g_dst = argv[4];
  HANDLE f = CreateFileW(argv[4], GENERIC_WRITE, 0, NULL, CREATE_NEW, FILE_ATTRIBUTE_NORMAL, NULL);
  if (f == INVALID_HANDLE_VALUE) { g_dst = NULL; if (allocated) free(out); return ENV; }
  size_t put=0; int ok=1;
  while (put < outlen) {
    DWORD w=0, want=(DWORD)((outlen-put)>1048576?1048576:(outlen-put));
    if (!WriteFile(f,out+put,want,&w,NULL)||!w) {ok=0;break;}
    put+=w;
  }
  if (!FlushFileBuffers(f)) ok=0;
  if (!CloseHandle(f)) ok=0;
  if (allocated) free(out);
  return ok ? OK : fail(ENV);
}
