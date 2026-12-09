"""Shared helpers: versions line, base URL, and a small printer."""
import os
import sys

import requests
import urllib3

BASE = os.environ.get("LAB_API", "http://127.0.0.1:8123")


def versions():
    print("python %s · requests %s · urllib3 %s"
          % (sys.version.split()[0], requests.__version__, urllib3.__version__))


def reset():
    requests.get(BASE + "/reset", timeout=5).raise_for_status()


def rule(title):
    print("\n== %s" % title)
