#!/usr/bin/env python3
"""Build the release zip of the plugin and refresh repo.xml.

    python3 build.py

Reads the version from UPnPRenderer/install.xml, creates UPnPRenderer-<version>.zip (files at the zip root, as LMS
expects), and writes the version, download URL and SHA-1 into repo.xml.
"""
import hashlib, os, re, zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "UPnPRenderer")

version = re.search(r"<version>(.*?)</version>", open(os.path.join(SRC, "install.xml")).read()).group(1)
zip_name = "UPnPRenderer-%s.zip" % version
zip_path = os.path.join(ROOT, zip_name)

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for folder, _, files in os.walk(SRC):
        for f in sorted(files):
            if f == ".DS_Store" or f.endswith(".pyc"):
                continue
            p = os.path.join(folder, f)
            z.write(p, os.path.relpath(p, SRC))

sha = hashlib.sha1(open(zip_path, "rb").read()).hexdigest()

repo = open(os.path.join(ROOT, "repo.xml")).read()
repo = re.sub(r'(<plugin name="UPnPRenderer" version=")[^"]*"', r'\g<1>%s"' % version, repo)
repo = re.sub(r"(releases/download/)v[^/]*/UPnPRenderer-[^<]*\.zip", r"\g<1>v%s/%s" % (version, zip_name), repo)
repo = re.sub(r"<sha>.*?</sha>", "<sha>%s</sha>" % sha, repo)
open(os.path.join(ROOT, "repo.xml"), "w").write(repo)

print("built", zip_name)
print("sha1 ", sha)
print("next : create a GitHub release tagged v%s and attach %s; commit the updated repo.xml" % (version, zip_name))
