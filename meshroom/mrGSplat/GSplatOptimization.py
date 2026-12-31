__version__ = "1.2"

import shlex
from pathlib import Path

from meshroom.core import desc

# Meshroom splits the command line with shlex, which drops unquoted backslashes and splits on spaces.
exe_path = shlex.quote((Path(__file__).resolve().parents[2] / "gsplatInterface" / "trainer.py").as_posix())


class GSplatOptimization(desc.CommandLineNode):
    """This node creates and optimizes a GSplat model based on SfMData and images."""

    category = "Gaussian Splatting/GSplat"
    commandLine = "python " + exe_path + " {allParams}"

    gpu = desc.Level.INTENSIVE
    cpu = desc.Level.NORMAL
    ram = desc.Level.INTENSIVE

    def buildCommandLine(self, chunk):

        node = chunk.node

        cmdLine = "python " + exe_path
        cmdLine += f" {node.strategy.value} "
        cmdLine += "{allParams}"

        saveEpochs = str(node.max_epochs.value)
        if node.custom_ckpts.value:
            saveEpochs = " ".join([str(e.value) for e in node.save_epochs.value])

        cmdLine += f" --save_epochs {saveEpochs}"

        if node.mask_views.value and len(node.masked_views.value) > 0:
            maskedViews = " ".join([str(e.value) for e in node.masked_views.value])
            cmdLine += f" --mask_views {maskedViews}"

        if node.patchSize.value > 0:
            cmdLine += f" --patch_size {node.patchSize.value}"

        if node.image_alpha.value:
            cmdLine += f" --image_alpha"

        if node.sparseGradient.value:
            cmdLine += " --sparse_grad --packed"

        if node.visibleAdam.value:
            cmdLine += " --visible_adam"

        if node.randomBkgd.value:
            cmdLine += " --random_bkgd"

        if node.poseOpt.value:
            cmdLine += " --pose_opt"

        # if node.appOpt.value:
        #     cmdLine += " --app_opt"

        if node.useBilateralGrid.value:
            cmdLine += " --use_bilateral_grid"

        if node.useFusedBilagrid.value:
            cmdLine += " --use_fused_bilagrid"

        if node.useDepthLoss.value:
            cmdLine += " --depth_loss"

        if node.use3DGut.value:
            cmdLine += " --with_ut --with_eval3d"

        if node.absGrad.value:
            cmdLine += " --absgrad"

        if node.revisedOpacity.value:
            cmdLine += " --revised_opacity"

        if not node.retrieveOptimState.value:
            cmdLine += " --no-retrieve_optimizer_state"

        if node.useProgressBar.value:
            cmdLine += f" --use_progress_bar"

        node.nodeDesc.commandLine = cmdLine

        return super().buildCommandLine(chunk)

    inputs = [
        desc.File(
            name="sfm_file",
            label="SfMData",
            description="SfMData with the views, poses and intrinsics to use.",
            value="",
        ),
        desc.BoolParam(
            name="image_alpha",
            label="Alpha Channel",
            description="Set to True if images have an alpha channel.",
            value=False,
            commandLineGroup=None
        ),
        desc.File(
            name="resume_ckpt",
            label="Resume From Model",
            description="Resume from model.",
            value="",
        ),
        desc.BoolParam(
            name="retrieveOptimState",
            label="Retrieve Optimizer State",
            description="Whether to retrieve optimizer state from the checkpoint.",
            value=True,
            commandLineGroup=None,
            enabled=lambda node: node.resume_ckpt.value != ""
        ),
        desc.ChoiceParam(
            name="strategy",
            label="Densification Strategy",
            description="Densification Strategy to use (Default or Mcmc).",
            value="default",
            values=["default", "mcmc"],
            exclusive=True,
            commandLineGroup=None
        ),
        desc.IntParam(
            name="max_epochs",
            label="Number Of Epochs",
            description="The number of epochs performed by the optimization.\n"
                        "60 for quick debug, 600 for good quality.",
            value=600,
        ),
        desc.IntParam(
            name="patchSize",
            description="Size of randomly cropped patches\n"
                        "Use a value of 0 to disable random crop.",
            value=0,
            commandLineGroup=None,
        ),
        desc.IntParam(
            name="sh_degree",
            label="Degrees Of Spherical Harmonics",
            description="How many degrees are we using to describe texture in a splat.",
            value=3,
            range=[0, 6, 1],
        ),
        desc.IntParam(
            name="sh_degree_interval",
            label="Steps For Spherical Harmonics",
            description="One degree is activate at a time.\n"
            "We start with 0 degree and activate a new harmonic degree each sh_degree_interval steps.",
            value=1000,
            range=[100, 100000, 100],
        ),
        desc.FloatParam(
            name="init_opa",
            label="Initial Opacity",
            description="A gaussian splat is initialized with an opacity between 0 and 1",
            value=0.1,
            range=[0.0, 1.0, 0.1],
        ),
        desc.FloatParam(
            name="init_scale",
            label="Initial Scale",
            description="A gaussian splat is initialized with a scale",
            value=1.0,
            range=[0.0, 1.0, 0.1],
        ),
        desc.FloatParam(
            name="ssim_lambda",
            label="Weight SSIM",
            description="Weight of the SSIM loss in the total loss",
            value=0.2,
        ),
        desc.IntParam(
            name="tile_size",
            label="Tile Size",
            description="Size of a GPU tile for rendering.",
            value=16,
        ),
        desc.FloatParam(
            name="near_plane",
            label="Rendering Near Plane",
            description="Near plane used for rendering frustum.",
            value=0.01,
        ),
        desc.FloatParam(
            name="far_plane",
            label="Rendering Far Plane",
            description="Far plane used for rendering frustum.",
            value=1e10,
        ),
        desc.FloatParam(
            name="means_lr",
            label="Gaussian Centers LR",
            description="Gaussian Centers Learning Rate.",
            value=1.6e-4,
        ),
        desc.FloatParam(
            name="scales_lr",
            label="Gaussian Scales LR",
            description="Gaussian Scales Learning Rate.",
            value=5e-3,
        ),
        desc.FloatParam(
            name="opacities_lr",
            label="Gaussian Opacities LR",
            description="Gaussian Opacities Learning Rate.",
            value=5e-2,
        ),
        desc.FloatParam(
            name="quats_lr",
            label="Gaussian Orientation LR",
            description="Gaussian Orientation Learning Rate.",
            value=1e-3,
        ),
        desc.FloatParam(
            name="sh0_lr",
            label="Gaussian Brightness LR",
            description="Gaussian Brightness Learning Rate (spherical harmonics 1st degree).",
            value=2.5e-3,
        ),
        desc.FloatParam(
            name="opacity_reg",
            label="Opacity Regularization",
            description="Opacity regularization weight.",
            value=0.0,
        ),
        desc.FloatParam(
            name="scale_reg",
            label="Scale Regularization",
            description="Scale regularization weight.",
            value=0.0,
        ),
        desc.BoolParam(
            name="sparseGradient",
            label="Use Sparse Gradients",
            description="Use sparse gradients for optimization.",
            value=False,
            commandLineGroup=None
        ),
        desc.BoolParam(
            name="visibleAdam",
            label="Use Visible Adam",
            description="Use visible adam from Taming 3DGS.",
            value=False,
            commandLineGroup=None
        ),
        desc.BoolParam(
            name="randomBkgd",
            label="Use Random Background",
            description="Use random background for training to discourage transparency.",
            value=False,
            commandLineGroup=None
        ),
        desc.BoolParam(
            name="poseOpt",
            label="Use Pose Optimization",
            description="Use pose optimization.",
            value=False,
            commandLineGroup=None
        ),
        desc.FloatParam(
            name="pose_opt_lr",
            label="Pose Optimization LR",
            description="Pose Optimization Learning Rate.",
            value=1e-5,
            enabled=lambda node: node.poseOpt.value
        ),
        desc.FloatParam(
            name="pose_opt_reg",
            label="Pose Optimization Regularization",
            description="Regularization for camera optimization as weight decay.",
            value=1e-6,
            enabled=lambda node: node.poseOpt.value
        ),
        # Rendering doesn't work for the moment with that ?
        # desc.BoolParam(
        #     name="appOpt",
        #     label="Use Appearance Optimization",
        #     description="Use appearance optimization.",
        #     value=False,
        #     commandLineGroup=None
        # ),
        # desc.FloatParam(
        #     name="app_opt_lr",
        #     label="Appearance optimization LR",
        #     description="Appearance Optimization Learning Rate",
        #     value=1e-3,
        #     enabled=lambda node: node.appOpt.value
        # ),
        # desc.FloatParam(
        #     name="app_opt_reg",
        #     label="Appearance optimization regularization",
        #     description="Regularization for Appearance optimization as weight decay",
        #     value=1e-6,
        #     enabled=lambda node: node.appOpt.value
        # ),
        desc.BoolParam(
            name="useBilateralGrid",
            label="Use Bilateral Grid",
            description="Use bilateral grid.",
            value=False,
            commandLineGroup=None
        ),
        desc.BoolParam(
            name="useFusedBilagrid",
            label="Use Fused Bilateral Grid",
            description="Use fused bilateral grid.",
            value=False,
            commandLineGroup=None
        ),
        desc.BoolParam(
            name="useDepthLoss",
            label="Use Depth Loss",
            description="Use depth loss in optimization.",
            value=False,
            commandLineGroup=None
        ),
        desc.FloatParam(
            name="depth_lambda",
            label="Depth Weight",
            description="Depth weight in optimization.",
            value=1e-2,
            enabled=lambda node: node.useDepthLoss.value
        ),
        desc.BoolParam(
            name="use3DGut",
            label="Use 3DGut Method",
            description="Use 3DGut method.",
            value=False,
            commandLineGroup=None
        ),
        desc.FloatParam(
            name="prune_opa",
            label="Prune Opacity",
            description="GSs with opacity below this value will be pruned.",
            value=0.005,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.FloatParam(
            name="grow_grad2d",
            label="Max Plane Gradient",
            description="GSs with image plane gradient above this value will be split/duplicated.",
            value=0.0002,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.FloatParam(
            name="grow_scale3d",
            label="Min 3D Scale Duplicating",
            description="GSs with 3D scale (normalized by scene_scale) below this value will be duplicated. Above will be split.",
            value=0.01,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.FloatParam(
            name="grow_scale2d",
            label="Max 2D Scale Splitting",
            description="GSs with 2D scale (normalized by image resolution) above this value will be split.",
            value=0.05,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.FloatParam(
            name="prune_scale3d",
            label="Max 3D Scale Pruning",
            description="GSs with 3D scale (normalized by scene_scale) above this value will be pruned.",
            value=0.1,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.FloatParam(
            name="prune_scale2d",
            label="Max 2D Scale Pruning",
            description="GSs with 2D scale (normalized by image resolution) above this value will be pruned.",
            value=0.15,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.IntParam(
            name="refine_scale2d_stop_iter",
            label="Last 2D Scale Refining",
            description="Stop refining GSs based on 2D scale after this iteration.",
            value=0,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.IntParam(
            name="refine_start_iter",
            label="First Refining Iteration",
            description="Start refining GSs after this iteration.",
            value=500,
        ),
        desc.IntParam(
            name="refine_stop_iter",
            label="Last Refining Iteration",
            description="Stop refining GSs after this iteration.",
            value=15000,
        ),
        desc.IntParam(
            name="reset_every",
            label="Opacity Reset Step",
            description="Reset opacities every this steps.",
            value=3000,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.IntParam(
            name="refine_every",
            label="Refinement Step",
            description=" Refine GSs every this steps.",
            value=100,
        ),
        desc.IntParam(
            name="pause_refine_after_reset",
            label="Pause Refine After Reset",
            description="Pause refining GSs until this number of steps after reset, Default is 0 (no pause at all) and one might want to set this number to the number of images in training set.",
            value=0,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.BoolParam(
            name="absGrad",
            label="Absolute Gradients",
            description="Use absolute gradients for GS splitting.",
            value=False,
            commandLineGroup=None,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.BoolParam(
            name="revisedOpacity",
            description="Whether to use revised opacity heuristic from arXiv:2404.06109 (experimental).",
            value=False,
            commandLineGroup=None,
            enabled=lambda node: node.strategy.value == "default"
        ),
        desc.IntParam(
            name="cap_max",
            label="Max GS Number",
            description="Maximum number of GS.",
            value=1000000,
            enabled=lambda node: node.strategy.value == "mcmc"
        ),
        desc.FloatParam(
            name="noise_lr",
            label="Noise Learning Rate",
            description="MCMC sampling noise learning rate.",
            value=5e5,
            enabled=lambda node: node.strategy.value == "mcmc"
        ),
        desc.FloatParam(
            name="min_opacity",
            label="Minimum Opacity",
            description="GSs with opacity below this value will be pruned.",
            value=0.005,
            range=(0.0, 1.0, 0.001),
            enabled=lambda node: node.strategy.value == "mcmc"
        ),
        desc.BoolParam(
            name="custom_ckpts",
            label="Use Custom Checkpoints",
            description="Set to True to provide custom checkpoints; default behavior is to save the model once, at the end of the optimization.",
            value=False,
            commandLineGroup=None
        ),
        desc.ListAttribute(
            desc.IntParam(
                name="save_epoch",
                label="Saving Epoch",
                description="Epoch at which the model will be saved as checkpoint.",
                value=600,
            ),
            name="save_epochs",
            label="Saving Epochs",
            description="All the epochs at which the model will be saved as a check point.",
            commandLineGroup=None,
            enabled=lambda node: node.custom_ckpts.value
        ),
        desc.BoolParam(
            name="useProgressBar",
            label="Use Progress Bar",
            description="Use progress bar in the logging.",
            value=False,
            commandLineGroup=None,
        ),
        desc.BoolParam(
            name="mask_views",
            label="Mask Views",
            description="Activae to specify which views to remove from the training set (e.g. to use them for evaluation only).",
            value=False,
            commandLineGroup=None
        ),
        desc.ListAttribute(
            desc.IntParam(
                name="masked_view",
                label="Masked View",
                description="View to remove from the training set.",
                value=0,
            ),
            name="masked_views",
            label="Masked Views",
            description="All the views to remove from the training set.",
            commandLineGroup=None,
            enabled=lambda node: node.mask_views.value
        )
    ]

    outputs = [
        desc.File(
            name="result_dir",
            label="Output",
            description="Output folder.",
            value="{nodeCacheFolder}",
        ),
        desc.File(
            name="model",
            description="Optimized Gaussian Splatting model.",
            value = lambda attr: "{nodeCacheFolder}" + f"/ckpts/ckpt_{attr.node.max_epochs.value-1}_rank0.pt",
            commandLineGroup=""
        )
    ]
