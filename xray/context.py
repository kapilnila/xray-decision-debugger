# xray/context.py
from contextlib import contextmanager
from .recorder import XRayRecorder

@contextmanager
def xray_context():
    recorder = XRayRecorder()
    yield recorder
