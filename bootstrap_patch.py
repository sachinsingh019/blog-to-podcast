# bootstrap_patch.py  (temporary)
# Purpose: translate any incoming 'proxies' kwarg into httpx's 'proxy' kwarg
# so OpenAI's internal wrapper doesn't forward an unsupported 'proxies' name into httpx.
import importlib, functools, sys, traceback

print("[bootstrap_patch] starting proxy-translation patch", file=sys.stderr)

try:
    openai = importlib.import_module("openai")
    print("[bootstrap_patch] openai module:", getattr(openai, "__file__", "<unknown>"), file=sys.stderr)

    # Patch SyncHttpxClientWrapper (used internally by openai._base_client)
    _base = importlib.import_module("openai._base_client")
    if hasattr(_base, "SyncHttpxClientWrapper"):
        _cls = getattr(_base, "SyncHttpxClientWrapper")
        _orig_init = _cls.__init__

        @functools.wraps(_orig_init)
        def _new_init(self, *args, __orig_init=_orig_init, **kwargs):
            # If someone passed 'proxies', convert to 'proxy' expected by httpx
            if "proxies" in kwargs:
                val = kwargs.pop("proxies")
                print(f"[bootstrap_patch] translating 'proxies' -> 'proxy' (repr: {repr(val)})", file=sys.stderr)
                # httpx expects 'proxy' param (singular). Use the same value.
                kwargs.setdefault("proxy", val)
            # Also handle any nested call that might try to pass proxies as kwarg further down.
            kwargs.pop("proxies", None)
            return __orig_init(self, *args, **kwargs)

        _cls.__init__ = _new_init
        print("[bootstrap_patch] patched SyncHttpxClientWrapper.__init__", file=sys.stderr)
    else:
        print("[bootstrap_patch] SyncHttpxClientWrapper NOT found in openai._base_client", file=sys.stderr)

    # As a fallback, also patch any httpx wrapper classes inside openai that may forward kwargs
    for name in ("SyncHttpxClientWrapper", "DefaultHttpxClient"):
        if hasattr(_base, name):
            print(f"[bootstrap_patch] verified presence of {_base}.{name}", file=sys.stderr)

except Exception as e:
    print("[bootstrap_patch] failed to install patch:", e, file=sys.stderr)
    traceback.print_exc(file=sys.stderr)
