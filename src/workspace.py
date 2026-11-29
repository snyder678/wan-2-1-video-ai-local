# -*- coding: utf-8 -*-
"""Wan 2.1 Video AI Local ComfyUI Installer (v3.6.1) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "Wan 2.1 Video AI Local ComfyUI Installer"
    version: str = "v3.6.1"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
