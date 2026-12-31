__version__ = "1.0"

import shlex
from pathlib import Path

from meshroom.core import desc

# Meshroom splits the command line with shlex, which drops unquoted backslashes and splits on spaces.
exe_path = shlex.quote((Path(__file__).resolve().parents[2] / "scripts" / "convertGSplatModel.py").as_posix())


class ConvertGSplatModel(desc.CommandLineNode):
    """
Converts a GSplat model to a model that can be used outside of Meshroom.
The PLY format can be used with GSOPs in Houdini.
"""

    category = "Gaussian Splatting/GSplat"
    commandLine = "python " + exe_path + ' "{inputValue}" {formatValue} "{outputValue}"'

    inputs = [
        desc.File(
            name="input",
            label="Input Model",
            description="Gaussian splats (.ckpt) to render.",
            value="",
        ),
        
        desc.ChoiceParam(
            name="format",
            description="Output format.",
            value=".ply",
            values=[".ply"],
            exclusive=True,
        )
    ]
    
    outputs = [
        desc.File(
            name="output",
            label="Output Model",
            description="Output model.",
            value="{nodeCacheFolder}/gsplat_model{formatValue}"
        )
    ]
