from __future__ import annotations

from modules import ui_loadsave

import aspect_ratio_helper._constants as _constants

# Forge Neo's Width and Height sliders stop at 4096 (txt2img) and 2048
# (img2img), and ui-config.json keeps the maximum it saved first. The aspect
# ratio presets cap Width and Height at the sliders' maximum, so 16:9 at a
# Side of 4096 (16 MP, 5440x3072) could not be set. After ui-config.json is
# applied, these four sliders get a maximum of MAX_DIMENSION; a higher
# configured maximum is kept.
SLIDERS = (
    'txt2img_width', 'txt2img_height', 'img2img_width', 'img2img_height',
)


def install(*_args, **_kwargs):
    """on_before_ui: Reload UI may reload modules.ui_loadsave, so patch the
    class as it is before every UI build."""
    loadsave = ui_loadsave.UiLoadsave
    original = loadsave.add_component
    if getattr(original, 'arh_raises_maximum', False):
        return

    def add_component(self, path, x):
        original(self, path, x)
        if getattr(x, 'elem_id', None) in SLIDERS:
            maximum = getattr(x, 'maximum', None) or 0
            if maximum < _constants.MAX_DIMENSION:
                x.maximum = _constants.MAX_DIMENSION

    add_component.arh_raises_maximum = True
    loadsave.add_component = add_component
