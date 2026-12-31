__version__ = "1.1"

import shlex
from pathlib import Path

from meshroom.core import desc

# Meshroom splits the command line with shlex, which drops unquoted backslashes and splits on spaces.
exe_path = shlex.quote((Path(__file__).resolve().parents[2] / "gsplatInterface" / "viewer.py").as_posix())

COLOR_SPACES = [
    "AUTO", "LINEAR", "SRGB", "ACES2065_1", "ACEScg", "REC709", "Linear_ARRI_Wide_Gamut_3", 
    "ARRI_LogC3_EI800", "Linear_ARRI_Wide_Gamut_4", "ARRI_LogC4", "Linear_BMD_WideGamut_Gen5", 
    "BMDFilm_WideGamut_Gen5", "CanonLog2_CinemaGamut_D55", "CanonLog3_CinemaGamut_D55", 
    "Linear_CinemaGamut_D55", "Linear_V_Gamut", "V_Log_V_Gamut", "Linear_REDWideGamutRGB", 
    "Log3G10_REDWideGamutRGB", "Linear_Venice_S_Gamut3_Cine", "S_Log3_Venice_S_Gamut3_Cine", 
    "LAB", "XYZ", "NO_CONVERSION"
]

class GSplatRender(desc.CommandLineNode):
    """This node computes the rasterization of a given GSplat model from given viewpoints."""

    category = "Gaussian Splatting/GSplat"
    commandLine = "python " + exe_path + " {allParams}"

    gpu = desc.Level.INTENSIVE
    cpu = desc.Level.NORMAL
    ram = desc.Level.INTENSIVE

    inputs = [
        desc.File(
            name="cameras",
            description="SfMData with the views, poses and intrinsics to use (in JSON format).",
            value="",
        ),
        desc.File(
            name="model",
            description="Gaussian splats (.ckpt) to render.",
            value="",
        ),
        desc.ChoiceParam(
            name="output_format",
            label="Output Format",
            description="'auto' will try to find the extension from views in the SfM (cameras) input.",
            value="auto",
            values=["auto", ".jpg", ".png", ".exr"],
            exclusive=True,
        ),
        desc.ChoiceParam(
            name="output_colorspace",
            label="Output Colorspace",
            description="Colorspace to write the rendered frames in.",
            value="AUTO",
            values=COLOR_SPACES,
            exclusive=True,
        ),
    ]

    outputs = [
        desc.File(
            name="output_dir",
            label="Output",
            description="Output folder.",
            value="{nodeCacheFolder}",
        ),
        desc.File(
            name="frames",
            description="Frames rendered using gaussian splatting.",
            semantic="image", # use "image" for <VIEW_ID> logic
            value="{nodeCacheFolder}/renders/<VIEW_ID>.exr",  # _<FILESTEM>
            commandLineGroup="",
        ),
        desc.File(
            name="render_folder",
            label="Render Folder",
            description="Output folder containing the rendered frames.",
            value="{nodeCacheFolder}/renders",
            commandLineGroup="",
        ),
    ]
