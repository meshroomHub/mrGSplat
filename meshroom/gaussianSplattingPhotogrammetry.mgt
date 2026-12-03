{
    "header": {
        "releaseVersion": "2026.1.0+develop",
        "fileVersion": "2.1",
        "nodesVersions": {
            "CameraInit": "12.1",
            "ExportImages": "1.1",
            "FeatureExtraction": "1.3",
            "FeatureMatching": "2.1",
            "GaussianSplattingOptim": "1.1",
            "GaussianSplattingRender": "1.0",
            "ImageMatching": "2.0",
            "IntrinsicsTransforming": "1.1",
            "RelativePoseEstimating": "3.1",
            "SfMBootStrapping": "4.2",
            "SfMColorizing": "1.0",
            "SfMExpanding": "2.4",
            "SfMTransform": "3.2",
            "TracksBuilding": "1.0"
        },
        "template": true,
        "templateInfo": {
            "category": "Gaussian Splattings",
            "icon": "blur_on"
        }
    },
    "graph": {
        "CameraInit_1": {
            "nodeType": "CameraInit",
            "position": [
                0,
                0
            ],
            "inputs": {}
        },
        "ConvertGSplatModel_1": {
            "nodeType": "ConvertGSplatModel",
            "position": [
                3072,
                198
            ],
            "inputs": {
                "input": "{GaussianSplattingOptim_3.model}"
            }
        },
        "ExportImages_1": {
            "nodeType": "ExportImages",
            "position": [
                2208.5,
                -10.0
            ],
            "inputs": {
                "input": "{IntrinsicsTransforming_1.input}",
                "target": "{IntrinsicsTransforming_1.output}",
                "maskExtension": "exr"
            }
        },
        "ExportImages_2": {
            "nodeType": "ExportImages",
            "position": [
                2208.5,
                154.0
            ],
            "inputs": {
                "input": "{IntrinsicsTransforming_2.input}",
                "target": "{IntrinsicsTransforming_2.output}",
                "maskExtension": "exr"
            }
        },
        "ExportImages_3": {
            "nodeType": "ExportImages",
            "position": [
                2208.5,
                318.0
            ],
            "inputs": {
                "input": "{IntrinsicsTransforming_3.input}",
                "target": "{IntrinsicsTransforming_3.output}",
                "maskExtension": "exr"
            }
        },
        "FeatureExtraction_1": {
            "nodeType": "FeatureExtraction",
            "position": [
                200,
                0
            ],
            "inputs": {
                "input": "{CameraInit_1.output}"
            }
        },
        "FeatureMatching_1": {
            "nodeType": "FeatureMatching",
            "position": [
                600,
                0
            ],
            "inputs": {
                "input": "{ImageMatching_1.input}",
                "featuresFolders": "{ImageMatching_1.featuresFolders}",
                "imagePairsList": "{ImageMatching_1.output}",
                "describerTypes": "{FeatureExtraction_1.describerTypes}"
            }
        },
        "GaussianSplattingOptim_1": {
            "nodeType": "GaussianSplattingOptim",
            "position": [
                2404,
                -14
            ],
            "inputs": {
                "sfm_file": "{ExportImages_1.outputSfMData}",
                "image_alpha": true,
                "max_epochs": 100
            }
        },
        "GaussianSplattingOptim_2": {
            "nodeType": "GaussianSplattingOptim",
            "position": [
                2603,
                150.0
            ],
            "inputs": {
                "sfm_file": "{ExportImages_2.outputSfMData}",
                "image_alpha": "{GaussianSplattingOptim_1.image_alpha}",
                "resume_ckpt": "{GaussianSplattingOptim_1.model}",
                "strategy": "{GaussianSplattingOptim_1.strategy}",
                "max_epochs": 100,
                "refine_start_iter": "{GaussianSplattingOptim_1.refine_start_iter}",
                "refine_stop_iter": "{GaussianSplattingOptim_1.refine_stop_iter}",
                "reset_every": "{GaussianSplattingOptim_1.reset_every}",
                "refine_every": "{GaussianSplattingOptim_1.refine_every}"
            }
        },
        "GaussianSplattingOptim_3": {
            "nodeType": "GaussianSplattingOptim",
            "position": [
                2822,
                303.0
            ],
            "inputs": {
                "sfm_file": "{ExportImages_3.outputSfMData}",
                "image_alpha": "{GaussianSplattingOptim_2.image_alpha}",
                "resume_ckpt": "{GaussianSplattingOptim_2.model}",
                "strategy": "{GaussianSplattingOptim_2.strategy}",
                "max_epochs": 100,
                "refine_start_iter": "{GaussianSplattingOptim_2.refine_start_iter}",
                "refine_stop_iter": "{GaussianSplattingOptim_2.refine_stop_iter}",
                "reset_every": "{GaussianSplattingOptim_2.reset_every}",
                "refine_every": "{GaussianSplattingOptim_2.refine_every}"
            }
        },
        "GaussianSplattingRender_1": {
            "nodeType": "GaussianSplattingRender",
            "position": [
                3072,
                299
            ],
            "inputs": {
                "cameras": "{GaussianSplattingOptim_3.sfm_file}",
                "model": "{GaussianSplattingOptim_3.model}"
            }
        },
        "ImageMatching_1": {
            "nodeType": "ImageMatching",
            "position": [
                400,
                0
            ],
            "inputs": {
                "input": "{FeatureExtraction_1.input}",
                "featuresFolders": [
                    "{FeatureExtraction_1.output}"
                ]
            }
        },
        "IntrinsicsTransforming_1": {
            "nodeType": "IntrinsicsTransforming",
            "position": [
                2007.5,
                -10.0
            ],
            "inputs": {
                "input": "{SfMColorizing_2.output}",
                "scaleFactor": 0.25
            }
        },
        "IntrinsicsTransforming_2": {
            "nodeType": "IntrinsicsTransforming",
            "position": [
                2007.5,
                154.0
            ],
            "inputs": {
                "input": "{SfMColorizing_2.output}",
                "scaleFactor": 0.5
            }
        },
        "IntrinsicsTransforming_3": {
            "nodeType": "IntrinsicsTransforming",
            "position": [
                2007.5,
                318.0
            ],
            "inputs": {
                "input": "{SfMColorizing_2.output}"
            }
        },
        "RelativePoseEstimating_1": {
            "nodeType": "RelativePoseEstimating",
            "position": [
                1000,
                0
            ],
            "inputs": {
                "input": "{TracksBuilding_1.input}",
                "tracksFilename": "{TracksBuilding_1.output}",
                "minInliers": 100,
                "imagePairsList": "{FeatureMatching_1.imagePairsList}"
            }
        },
        "SfMBootStrapping_1": {
            "nodeType": "SfMBootStrapping",
            "position": [
                1200,
                0
            ],
            "inputs": {
                "input": "{RelativePoseEstimating_1.input}",
                "tracksFilename": "{RelativePoseEstimating_1.tracksFilename}",
                "pairs": "{RelativePoseEstimating_1.output}"
            }
        },
        "SfMColorizing_2": {
            "nodeType": "SfMColorizing",
            "position": [
                1800,
                0
            ],
            "inputs": {
                "input": "{SfMTransform_1.output}"
            }
        },
        "SfMExpanding_1": {
            "nodeType": "SfMExpanding",
            "position": [
                1400,
                0
            ],
            "inputs": {
                "input": "{SfMBootStrapping_1.output}",
                "tracksFilename": "{SfMBootStrapping_1.tracksFilename}",
                "meshFilename": "{SfMBootStrapping_1.meshFilename}"
            }
        },
        "SfMTransform_1": {
            "nodeType": "SfMTransform",
            "position": [
                1600,
                0
            ],
            "inputs": {
                "input": "{SfMExpanding_1.output}"
            }
        },
        "TracksBuilding_1": {
            "nodeType": "TracksBuilding",
            "position": [
                800,
                0
            ],
            "inputs": {
                "input": "{FeatureMatching_1.input}",
                "featuresFolders": "{FeatureMatching_1.featuresFolders}",
                "matchesFolders": [
                    "{FeatureMatching_1.output}"
                ],
                "describerTypes": "{FeatureMatching_1.describerTypes}"
            }
        }
    }
}
