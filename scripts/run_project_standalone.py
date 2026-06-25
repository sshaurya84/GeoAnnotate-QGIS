"""Headless runner for create_project.py (builds project.qgz without the GUI)."""

import os
import sys

from qgis.core import QgsApplication

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    QgsApplication.setPrefixPath(sys.prefix, True)
    qgs = QgsApplication([], False)
    qgs.initQgis()
    try:
        path = os.path.join(HERE, "create_project.py")
        g = {"__file__": path, "__name__": "__main__"}
        with open(path, "r", encoding="utf-8") as fh:
            exec(compile(fh.read(), path, "exec"), g)
    finally:
        qgs.exitQgis()


if __name__ == "__main__":
    main()
