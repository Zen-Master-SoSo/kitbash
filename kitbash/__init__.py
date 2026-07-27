#  kitbash/kitbash/__init__.py
#
#  Copyright 2025-2026 Leon Dionne <ldionne@dridesign.sh.cn>
#
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software
#  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#  MA 02110-1301, USA.
#
"""
Provides universal settings, styles, cached icons, and pixmaps, and the base
class of windows which save and restore their own geometry.
"""
import logging
from os.path import dirname, basename, splitext, join
from glob import glob
from functools import lru_cache
from PyQt5.QtCore import QSettings
from PyQt5.QtWidgets import QApplication, QSplitter
from qt_extras import DevilBox
from qt_extras.settings import get_setting
from xdg_soso import XDGSetup

__version__ = "1.12.0"

VENDOR_NAME					= 'ZenSoSo'
APPLICATION_NAME			= 'KitBash'
PACKAGE_NAME				= 'kitbash'
PACKAGE_DIR					= dirname(__file__)
DEFAULT_STYLE				= 'system'
AUDIO_ICON_SIZE				= 16
KEY_PREVIEW_VELOCITY		= 'PreviewVelocity'
KEY_STYLE					= 'Style'
KEY_SAMPLES_MODE			= 'KitSaveDialog/SamplesMode'
KEY_RECENT_DRUMKIT_FOLDER	= 'RecentDrumkitFolder'
KEY_RECENT_DRUMKITS			= 'RecentDrumkits'
KEY_RECENT_PROJECT_FOLDER	= 'RecentProjectFolder'
KEY_RECENT_PROJECTS			= 'RecentProjects'
KEY_SAMPLE_XPLORE_ROOT		= 'SampleExplorer/Root'
KEY_SAMPLE_XPLORE_CURR		= 'SampleExplorer/Current'
KEY_MIDI_SOURCE				= 'MIDISource'
KEY_AUDIO_SINK				= 'AudioSink'


def audio():
	if not hasattr(audio, 'instance'):
		from kitbash.jack_audio import Audio
		audio.instance = Audio()
	return audio.instance

@lru_cache
def styles():
	return {
		splitext(basename(path))[0] : path \
		for path in glob(join(PACKAGE_DIR, 'styles', '*.css'))
	}

def set_application_style():
	style = get_setting(KEY_STYLE, DEFAULT_STYLE)
	with open(styles()[style], 'r', encoding = 'utf-8') as cssfile:
		QApplication.instance().setStyleSheet(cssfile.read())


class KitbashSetup(XDGSetup):

	def __init__(self):
		super().__init__(PACKAGE_NAME, APPLICATION_NAME)
		self.vendor_name = VENDOR_NAME
		self.comment = "Bash together new .SFZ drumkits from pieces of existing ones."
		self.application_icon = join(dirname(__file__), 'res', 'kitbash-icon.svg')
		self.categories = ['AudioVideo', 'Audio']
		self.keywords = ['Audio', 'Sound', 'midi', 'SFZ', 'Drumkit']


#  end kitbash/kitbash/__init__.py
