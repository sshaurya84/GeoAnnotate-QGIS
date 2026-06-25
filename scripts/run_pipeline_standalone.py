"""
Standalone runner: initialize a headless QGIS application, then run the
generate -> QA -> export pipeline without opening the QGIS GUI.

Usage (from a normal terminal, not the QGIS console):
    & "C:\\Program Files\\QGIS 3.44.11\\bin\\python-qgis-ltr.bat" scripts\\run_pipeline_standalone.py

Inside the QGIS Python Console you do NOT need this file; just run the individual
scripts (generate_sample_data.py, qa_check.py, export_geojson.py) directly.
"""

import os
import sys

from qgis.core import QgsApplication

HERE = os.path.dirname(os.path.abspath(__file__))


def run_script(filename):
    path = os.path.join(HERE, filename)
    print("\n" + "=" * 70)
    print(f"RUN {filename}")
    print("=" * 70)
    g = {"__file__": path, "__name__": "__main__"}
    with open(path, "r", encoding="utf-8") as fh:
        code = fh.read()
    exec(compile(code, path, "exec"), g)


def main():
    QgsApplication.setPrefixPath(sys.prefix, True)
    qgs = QgsApplication([], False)
    qgs.initQgis()
    try:
        run_script("generate_sample_data.py")
        run_script("qa_check.py")
        run_script("export_geojson.py")
    finally:
        qgs.exitQgis()


if __name__ == "__main__":
    main()
