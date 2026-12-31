# mrGSplat

Meshroom plugin to train, render and convert Gaussian Splatting models with
[gsplat](https://github.com/nerfstudio-project/gsplat).

It provides three nodes and the **GSplat Photogrammetry** pipeline template.

## Requirements

- An NVIDIA GPU with CUDA.
- The AliceVision Python bindings (`pyalicevision`).
- The Python packages listed in [pyproject.toml](pyproject.toml).
- On Linux only: the CUDA toolkit (`nvcc`) matching the PyTorch version, and a C++ compiler it supports (e.g. GCC 14), to
  compile the `gsplat` and `fused-ssim` extensions. On Windows, they are installed from
  [prebuilt wheels](https://github.com/meshroomHubWarehouse/wheels).

## Installation

The recommended way to install the plugin is Meshroom's **Plugin Manager**, which downloads it and installs its Python
dependencies.

### Manual installation

If the Plugin Manager does not work for you, or if you prefer to manage the installation yourself, clone this repository
and run the following commands.

From the root of the plugin, install the dependencies in a `venv` folder with [uv](https://docs.astral.sh/uv/), using the
same Python version as Meshroom:

```
UV_PROJECT_ENVIRONMENT=venv uv sync --no-install-project --python <version>
```

Then add the plugin to Meshroom's plugin paths before starting it:

```
export MESHROOM_PLUGINS_PATH=/path/to/mrGSplat:$MESHROOM_PLUGINS_PATH
```

## Pipeline template

**GSplat Photogrammetry** goes from a set of images to a trained model:

1. Structure-from-Motion computes the cameras and a colored point cloud.
2. The images are exported at 1/4, 1/2 and full resolution.
3. Three chained **GSplatOptimization** nodes train the model from the lowest to the highest resolution, each one
   resuming from the model of the previous one.
4. **GSplatRender** renders the final model from the input cameras, and **ConvertGSplatModel** converts it to `.ply`.

## Nodes

### GSplatOptimization

Creates and optimizes a model from an SfMData file and its images. The main parameters are:

- **SfMData**: the views, poses and intrinsics to use.
- **Number Of Epochs**: 60 for a quick debug, 600 for good quality. One epoch goes through all the training images.
- **Alpha Channel**: enable it if the images have an alpha channel. It is used as a mask: transparent pixels are ignored
  by the optimization.
- **Resume From Model**: a model from a previous **GSplatOptimization**, to continue its training. The images can have a
  different resolution, as in the pipeline template.
- **Densification Strategy**: `default` or `mcmc`. With `mcmc`, **Max GS Number** limits the number of splats.
- **Use Custom Checkpoints**: also saves the model at the given epochs, instead of only at the end.
- **Mask Views**: removes the given views from the training set, e.g. to use them for evaluation only.
- **Use Pose Optimization**: refines the camera poses during the training. In our tests on randomly perturbed poses, the
  optimized poses were not closer to the original ones.

The model is saved as a `.pt` checkpoint in the `ckpts` folder of the node.

### GSplatRender

Renders a model from the cameras of an SfMData file.

- **Cameras**: the SfMData file with the views, poses and intrinsics to render.
- **Model**: the model to render, from **GSplatOptimization**.
- **Output Format**: `.jpg`, `.png`, `.exr`, or `auto` to use the extension of the input views.
- **Output Colorspace**: the colorspace of the rendered images.

The images are written in the `renders` folder of the node.

### ConvertGSplatModel

Converts a model to a format that can be used outside of Meshroom. Only `.ply` is supported for now, which can be used
in Houdini with [GSOPs](https://github.com/cgnomads/GSOPs).
