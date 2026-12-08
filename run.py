#!/usr/bin/env python3
"""Run a BIDS App on brainlife.io (generated from the brainlife BIDS App template).

1. Stage the inputs as a BIDS folder (`bids/`) with brainlife's `bl2bids`.
2. Run the BIDS App container at participant level for the subjects in
   config._derivatives.subjects, writing to `derivatives/`. brainlife copies that folder to
   the project's storage at config._derivatives.path.
3. List the outputs that match brainlife datatypes (bidsapp.json "outputs") in product.json
   ("derivatives_datasets"), with the BIDS walker from pybrainlife (bids_walker.py, a pinned
   copy); brainlife registers them as data objects pointing into the copied folder. Everything
   else stays in the project's file system.

Python standard library only.
"""
import json
import os
import pathlib
import subprocess
import sys

import bids_walker

DESCRIPTION = {"Name": "brainlife.io inputs", "BIDSVersion": "1.11.2", "DatasetType": "raw",
               "GeneratedBy": [{"Name": "brainlife.io bl2bids"}]}


def fail(message):
    print(message, file=sys.stderr)
    sys.exit(1)


def stage_inputs():
    if not pathlib.Path("bids").is_dir():
        subprocess.run(["bl2bids"], check=True)
    description = pathlib.Path("bids/dataset_description.json")
    if not description.exists():
        description.parent.mkdir(parents=True, exist_ok=True)
        description.write_text(json.dumps(DESCRIPTION, indent=1))


def run_app(spec, subjects):
    os.makedirs("derivatives", exist_ok=True)
    os.makedirs("work", exist_ok=True)
    cmd = ["singularity", "exec", "-e", f"docker://{spec['image']}:{spec['tag']}", spec["command"],
           "bids", "derivatives", "participant", "--participant-label", *subjects, "-w", "work",
           *spec.get("extra_args", [])]
    print("running:", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def write_product(entries):
    path = pathlib.Path("product.json")
    product = json.loads(path.read_text()) if path.exists() else {}
    product["derivatives_datasets"] = entries
    path.write_text(json.dumps(product, indent=1))


def main():
    config = json.loads(pathlib.Path("config.json").read_text())
    spec = json.loads(pathlib.Path(__file__).with_name("bidsapp.json").read_text())
    d = config.get("_derivatives")
    if not d or not d.get("subjects"):
        fail("This App needs config._derivatives with the subjects to process (set by brainlife.io).")
    stage_inputs()
    run_app(spec, d["subjects"])
    entries = bids_walker.to_product(bids_walker.walk_derivatives("derivatives", spec.get("outputs", [])))
    write_product(entries)
    print(f"{len(entries)} outputs mapped to brainlife datatypes; the rest stays in derivatives/")


if __name__ == "__main__":
    main()
