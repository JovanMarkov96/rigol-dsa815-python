"""
Launch the PyQt5 spectrum viewer.

With optional peak-lock detection: set lock_freq_Hz to the frequency you want
to monitor (Hz). The lock indicator turns green when the peak inside the
detection window exceeds lock_threshold_dBm.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt5 import QtWidgets
from Rigol_GUI import SpectrumViewer

app = QtWidgets.QApplication(sys.argv)

# No lock detection (default):
viewer = SpectrumViewer()

# With lock detection at 100 MHz, +-10 kHz window, -30 dBm threshold:
# viewer = SpectrumViewer(lock_freq_Hz=100e6, lock_bw_Hz=10e3, lock_threshold_dBm=-30)

viewer.show()
sys.exit(app.exec_())
