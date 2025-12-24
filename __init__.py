# -*- coding: utf-8 -*-
"""
Advanced Map Downloader
A QGIS plugin for downloading georeferenced maps with multiple coordinate input types.
Part of MAS Raster Processing tools.
"""

def classFactory(iface):
    from .advanced_map_downloader import AdvancedMapDownloader
    return AdvancedMapDownloader(iface)
