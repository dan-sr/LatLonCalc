# -*- coding: utf-8 -*-
"""
/***************************************************************************
 LatLonCalc
                                 A QGIS plugin
 Convierte coordenadas entre grados, minutos y segundos y grados decimales.
                             -------------------
        begin                : 2026-12-07
        copyright            : (C) 2026 by Daniel Sierra
        email                : desierrar@unah.hn
 ***************************************************************************/
 This script initializes the plugin, making it known to QGIS.
"""


# noinspection PyPep8Naming
def classFactory(iface):  # pylint: disable=invalid-name
    """Carga la clase LatLonCalc del archivo latloncalc.

    :param iface: Una instancia de la interfaz de QGIS.
    :type iface: QgsInterface
    """
    from .latloncalc import LatLonCalc
    return LatLonCalc(iface)
