"""
Setup para criar aplicativo .app no macOS usando py2app
"""
from setuptools import setup

APP = ['src/main.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': False,
    'packages': ['PyQt5'],
    'iconfile': None,
    'plist': {
        'CFBundleName': 'Agenda Tarefas',
        'CFBundleDisplayName': 'Agenda Tarefas',
        'CFBundleIdentifier': 'com.agendatarefas.app',
        'CFBundleVersion': '1.0.0',
        'CFBundleShortVersionString': '1.0.0',
        'NSHighResolutionCapable': True,
    }
}

setup(
    name='Agenda Tarefas',
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)

