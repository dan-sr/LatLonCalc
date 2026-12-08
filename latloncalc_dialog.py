# -*- coding: utf-8 -*-
"""
/***************************************************************************
 LatLonCalcDialog
                                 A QGIS plugin
 Convierte coordenadas entre grados, minutos y segundos y grados decimales.
                             -------------------
        begin                : 2026-12-07
        copyright            : (C) 2026 by Daniel Sierra
        email                : desierrar@unah.hn
 ***************************************************************************/
"""

import os

from qgis.PyQt import uic
from qgis.PyQt import QtWidgets

# Carga el diseño creado en Qt Designer
FORM_CLASS, _ = uic.loadUiType(os.path.join(
    os.path.dirname(__file__), 'latloncalc_dialog_base.ui'))


def dmsToDD(iDeg, iMin, dSeg):
    """Grados, minutos y segundos -> grados decimales (siempre positivo)."""
    return iDeg + iMin / 60 + dSeg / 3600


def ddToDMS(dd):
    """Grados decimales -> (grados, minutos, segundos), sin signo.

    Se trabaja con el total de segundos redondeado a 2 decimales para que
    nunca aparezcan 60 segundos ni 60 minutos por errores de redondeo.
    """
    totalSeg = round(abs(dd) * 3600, 2)
    iDeg = int(totalSeg // 3600)
    iMin = int((totalSeg - iDeg * 3600) // 60)
    dSeg = round(totalSeg - iDeg * 3600 - iMin * 60, 2)
    return iDeg, iMin, dSeg


class LatLonCalcDialog(QtWidgets.QDialog, FORM_CLASS):
    def __init__(self, parent=None):
        """Constructor."""
        super(LatLonCalcDialog, self).__init__(parent)
        # Construye la interfaz a partir del archivo .ui
        self.setupUi(self)

        # Disparadores de latitud
        self.spbLatD.valueChanged.connect(self.latDMStoDD)
        self.spbLatM.valueChanged.connect(self.latDMStoDD)
        self.spbLatS.valueChanged.connect(self.latDMStoDD)
        self.cmbLatH.currentTextChanged.connect(self.latDMStoDD)
        self.spbLatDD.editingFinished.connect(self.latDDtoDMS)

        # Disparadores de longitud
        self.spbLonD.valueChanged.connect(self.lonDMStoDD)
        self.spbLonM.valueChanged.connect(self.lonDMStoDD)
        self.spbLonS.valueChanged.connect(self.lonDMStoDD)
        self.cmbLonH.currentTextChanged.connect(self.lonDMStoDD)
        self.spbLonDD.editingFinished.connect(self.lonDDtoDMS)

        # Al abrir la ventana, los grados decimales coinciden con los GMS
        self.latDMStoDD()
        self.lonDMStoDD()

    # ------------------------------------------------------------------
    # Latitud
    # ------------------------------------------------------------------
    def latDMStoDD(self):
        """Latitud: grados, minutos y segundos -> grados decimales."""
        self.limitarMaximo(self.spbLatD, self.spbLatM, self.spbLatS)
        iDeg = self.spbLatD.value()
        iMin = self.spbLatM.value()
        dSeg = self.spbLatS.value()
        latH = self.cmbLatH.currentText()

        dDD = dmsToDD(iDeg, iMin, dSeg)
        if latH == 'S':
            dDD = dDD * -1

        self.spbLatDD.setValue(dDD)

    def latDDtoDMS(self):
        """Latitud: grados decimales -> grados, minutos y segundos."""
        dDD = self.spbLatDD.value()
        iDeg, iMin, dSeg = ddToDMS(dDD)
        latH = 'S' if dDD < 0 else 'N'
        self.escribirDMS(self.spbLatD, self.spbLatM, self.spbLatS,
                         self.cmbLatH, iDeg, iMin, dSeg, latH)

    # ------------------------------------------------------------------
    # Longitud
    # ------------------------------------------------------------------
    def lonDMStoDD(self):
        """Longitud: grados, minutos y segundos -> grados decimales."""
        self.limitarMaximo(self.spbLonD, self.spbLonM, self.spbLonS)
        iDeg = self.spbLonD.value()
        iMin = self.spbLonM.value()
        dSeg = self.spbLonS.value()
        lonH = self.cmbLonH.currentText()

        dDD = dmsToDD(iDeg, iMin, dSeg)
        if lonH == 'W':
            dDD = dDD * -1

        self.spbLonDD.setValue(dDD)

    def lonDDtoDMS(self):
        """Longitud: grados decimales -> grados, minutos y segundos."""
        dDD = self.spbLonDD.value()
        iDeg, iMin, dSeg = ddToDMS(dDD)
        lonH = 'W' if dDD < 0 else 'E'
        self.escribirDMS(self.spbLonD, self.spbLonM, self.spbLonS,
                         self.cmbLonH, iDeg, iMin, dSeg, lonH)

    # ------------------------------------------------------------------
    # Funciones de apoyo
    # ------------------------------------------------------------------
    def limitarMaximo(self, spbD, spbM, spbS):
        """Si los grados llegan al máximo (90° o 180°), minutos y segundos
        tienen que ser 0, porque no existe una latitud de 90° 30'."""
        if spbD.value() == spbD.maximum():
            for spb in (spbM, spbS):
                spb.blockSignals(True)
                spb.setValue(0)
                spb.blockSignals(False)

    def escribirDMS(self, spbD, spbM, spbS, cmbH, iDeg, iMin, dSeg, hemisferio):
        """Escribe grados, minutos, segundos y hemisferio sin disparar la
        conversión inversa, así se respeta el valor decimal que escribió el
        usuario y no se forma un ciclo entre las dos funciones."""
        widgets = (spbD, spbM, spbS, cmbH)
        for w in widgets:
            w.blockSignals(True)
        spbD.setValue(iDeg)
        spbM.setValue(iMin)
        spbS.setValue(dSeg)
        cmbH.setCurrentText(hemisferio)
        for w in widgets:
            w.blockSignals(False)
