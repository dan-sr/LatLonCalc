# -*- coding: utf-8 -*-
"""
/***************************************************************************
 LatLonCalc
                                 A QGIS plugin
 Convierte coordenadas entre grados, minutos y segundos y grados decimales.
                              -------------------
        begin                : 2026-12-07
        git sha              : $Format:%H$
        copyright            : (C) 2026 by Daniel Sierra
        email                : desierrar@unah.hn
 ***************************************************************************/
"""
import os.path

from qgis.PyQt.QtCore import QSettings, QTranslator, QCoreApplication
from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import QAction

# Inicializa los recursos de Qt (icono) desde resources.py
from .resources import *
# Importa el código del diálogo
from .latloncalc_dialog import LatLonCalcDialog


class LatLonCalc:
    """Implementación del plugin para QGIS."""

    def __init__(self, iface):
        """Constructor.

        :param iface: Interfaz de QGIS que permite manipular la aplicación.
        :type iface: QgsInterface
        """
        self.iface = iface
        self.plugin_dir = os.path.dirname(__file__)

        # Traducciones (opcional)
        locale = (QSettings().value('locale/userLocale') or '')[0:2]
        locale_path = os.path.join(
            self.plugin_dir,
            'i18n',
            'LatLonCalc_{}.qm'.format(locale))
        if os.path.exists(locale_path):
            self.translator = QTranslator()
            self.translator.load(locale_path)
            QCoreApplication.installTranslator(self.translator)

        self.actions = []
        self.menu = self.tr(u'&Calculadora Lat/Lon')

        # Se usa para crear el diálogo solo la primera vez que se abre
        self.first_start = None

    def tr(self, message):
        """Obtiene la traducción de un texto usando la API de Qt."""
        return QCoreApplication.translate('LatLonCalc', message)

    def add_action(
            self,
            icon_path,
            text,
            callback,
            enabled_flag=True,
            add_to_menu=True,
            add_to_toolbar=True,
            status_tip=None,
            whats_this=None,
            parent=None):
        """Agrega un botón a la barra de herramientas y al menú."""
        icon = QIcon(icon_path)
        action = QAction(icon, text, parent)
        action.triggered.connect(callback)
        action.setEnabled(enabled_flag)

        if status_tip is not None:
            action.setStatusTip(status_tip)

        if whats_this is not None:
            action.setWhatsThis(whats_this)

        if add_to_toolbar:
            self.iface.addToolBarIcon(action)

        if add_to_menu:
            self.iface.addPluginToMenu(self.menu, action)

        self.actions.append(action)
        return action

    def initGui(self):
        """Crea el menú y el botón del plugin dentro de QGIS."""
        icon_path = ':/plugins/latloncalc/icon.png'
        self.add_action(
            icon_path,
            text=self.tr(u'Calculadora Lat/Lon'),
            callback=self.run,
            parent=self.iface.mainWindow())

        self.first_start = True

    def unload(self):
        """Quita el menú y el botón del plugin de QGIS."""
        for action in self.actions:
            self.iface.removePluginMenu(self.menu, action)
            self.iface.removeToolBarIcon(action)

    def run(self):
        """Abre la ventana de la calculadora."""
        if self.first_start:
            self.first_start = False
            self.dlg = LatLonCalcDialog(self.iface.mainWindow())

        # No hay botón OK: las conversiones se hacen al cambiar los valores
        self.dlg.show()
        self.dlg.raise_()
        self.dlg.activateWindow()
