# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import platform
import re
from glob import glob

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *

# FIXME Remove hack for polymorphic versions
# This package uses a ugly hack to be able to dispatch, given the same
# version, to different binary packages based on the platform that is
# running spack. See #13827 for context.
# If you need to add a new version, please be aware that:
#  - versions in the following dict are automatically added to the package
#  - version tuple must be in the form (checksum, url)
#  - checksum must be sha256
#  - package key must be in the form '{os}-{arch}' where 'os' is in the
#    format returned by platform.system() and 'arch' by platform.machine()

_versions = {
    "12.9.1": {
        "Linux-aarch64": (
            "64f47ab791a76b6889702425e0755385f5fa216c5a9f061875c7deed5f08cdb6",
            "https://developer.download.nvidia.com/compute/cuda/12.9.1/local_installers/cuda_12.9.1_575.57.08_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "0f6d806ddd87230d2adbe8a6006a9d20144fdbda9de2d6acc677daa5d036417a",
            "https://developer.download.nvidia.com/compute/cuda/12.9.1/local_installers/cuda_12.9.1_575.57.08_linux.run",
        ),
    },
    "12.9.0": {
        "Linux-aarch64": (
            "f3b7ae71f95d11de0a03ccfa1c0aff7be336d2199b50b1a15b03695fd15a6409",
            "https://developer.download.nvidia.com/compute/cuda/12.9.0/local_installers/cuda_12.9.0_575.51.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "bbce2b760fe2096ca1c86f729e03bf377c1519add7b2755ecc4e9b0a9e07ee43",
            "https://developer.download.nvidia.com/compute/cuda/12.9.0/local_installers/cuda_12.9.0_575.51.03_linux.run",
        ),
    },
    "12.8.1": {
        "Linux-aarch64": (
            "353cbab1b57282a1001071796efd95c1e40ec27a3375e854d12637eaa1c6107c",
            "https://developer.download.nvidia.com/compute/cuda/12.8.1/local_installers/cuda_12.8.1_570.124.06_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "228f6bcaf5b7618d032939f431914fc92d0e5ed39ebe37098a24502f26a19797",
            "https://developer.download.nvidia.com/compute/cuda/12.8.1/local_installers/cuda_12.8.1_570.124.06_linux.run",
        ),
    },
    "12.8.0": {
        "Linux-aarch64": (
            "5bc211f00c4f544da6e3fc3a549b3eb0a7e038439f5f3de71caa688f2f6b132c",
            "https://developer.download.nvidia.com/compute/cuda/12.8.0/local_installers/cuda_12.8.0_570.86.10_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "610867dcd6d94c4e36c4924f1d01b9db28ec08164e8af6c764f21b84200695f8",
            "https://developer.download.nvidia.com/compute/cuda/12.8.0/local_installers/cuda_12.8.0_570.86.10_linux.run",
        ),
    },
    "12.6.3": {
        "Linux-aarch64": (
            "213ea63a6357020978a8b0a79a8c9d12a2a5941afa1cdc69d5a3f933fa8bed04",
            "https://developer.download.nvidia.com/compute/cuda/12.6.3/local_installers/cuda_12.6.3_560.35.05_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "81d60e48044796d7883aa8a049afe6501b843f2c45639b3703b2378de30d55d3",
            "https://developer.download.nvidia.com/compute/cuda/12.6.3/local_installers/cuda_12.6.3_560.35.05_linux.run",
        ),
    },
    "12.6.2": {
        "Linux-aarch64": (
            "2249408848b705c18b9eadfb5161b52e4e36fcc5753647329cce93db141e5466",
            "https://developer.download.nvidia.com/compute/cuda/12.6.2/local_installers/cuda_12.6.2_560.35.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "3729a89cb58f7ca6a46719cff110d6292aec7577585a8d71340f0dbac54fb237",
            "https://developer.download.nvidia.com/compute/cuda/12.6.2/local_installers/cuda_12.6.2_560.35.03_linux.run",
        ),
    },
    "12.6.1": {
        "Linux-aarch64": (
            "b39ac88184798e8c313e6ced23dd128f13ab30c199b96bd9c0bee07dbdd31400",
            "https://developer.download.nvidia.com/compute/cuda/12.6.1/local_installers/cuda_12.6.1_560.35.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "73acce7243519625f259509f5dcff6dc8fbd23dca53b852aa9ce382009e92e9d",
            "https://developer.download.nvidia.com/compute/cuda/12.6.1/local_installers/cuda_12.6.1_560.35.03_linux.run",
        ),
    },
    "12.6.0": {
        "Linux-aarch64": (
            "398db7baca17d51ad5035c606714c96380c965fd1742478c743bc6bbb1d8f63c",
            "https://developer.download.nvidia.com/compute/cuda/12.6.0/local_installers/cuda_12.6.0_560.28.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "31ab04394e69b14dd8656e2b44c2877db1a0e898dff8a7546a4c628438101b94",
            "https://developer.download.nvidia.com/compute/cuda/12.6.0/local_installers/cuda_12.6.0_560.28.03_linux.run",
        ),
    },
    "12.5.1": {
        "Linux-aarch64": (
            "353e8abc52ca80adf05002b775c7b3a2d2feefcf1c25ae13f8757f9a11efba3e",
            "https://developer.download.nvidia.com/compute/cuda/12.5.1/local_installers/cuda_12.5.1_555.42.06_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "b5e0a779e089c86610051141c4cf498beef431858ec63398107391727ecbdb04",
            "https://developer.download.nvidia.com/compute/cuda/12.5.1/local_installers/cuda_12.5.1_555.42.06_linux.run",
        ),
    },
    "12.5.0": {
        "Linux-aarch64": (
            "e7b864c9ae27cef77cafc78614ec33cbb0a27606af9375deffa09c4269a07f04",
            "https://developer.download.nvidia.com/compute/cuda/12.5.0/local_installers/cuda_12.5.0_555.42.02_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "90fcc7df48226434065ff12a4372136b40b9a4cbf0c8602bb763b745f22b7a99",
            "https://developer.download.nvidia.com/compute/cuda/12.5.0/local_installers/cuda_12.5.0_555.42.02_linux.run",
        ),
    },
    "12.4.1": {
        "Linux-aarch64": (
            "b0fbc77effa225498974625b6b08b3f6eff4a37e379f5b60f1d3827b215ad19b",
            "https://developer.download.nvidia.com/compute/cuda/12.4.1/local_installers/cuda_12.4.1_550.54.15_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "367d2299b3a4588ab487a6d27276ca5d9ead6e394904f18bccb9e12433b9c4fb",
            "https://developer.download.nvidia.com/compute/cuda/12.4.1/local_installers/cuda_12.4.1_550.54.15_linux.run",
        ),
        "Linux-ppc64le": (
            "677f44da10dd81396cb53a32c4e26eccdc24912063cb2e3beb3bbcb1658ef451",
            "https://developer.download.nvidia.com/compute/cuda/12.4.1/local_installers/cuda_12.4.1_550.54.15_linux_ppc64le.run",
        ),
    },
    "12.4.0": {
        "Linux-aarch64": (
            "b12bfe6c36d32ecf009a6efb0024325c5fc389fca1143f5f377ae2555936e803",
            "https://developer.download.nvidia.com/compute/cuda/12.4.0/local_installers/cuda_12.4.0_550.54.14_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "e6a842f4eca9490575cdb68b6b1bb78d47b95a897de48dee292c431892e57d17",
            "https://developer.download.nvidia.com/compute/cuda/12.4.0/local_installers/cuda_12.4.0_550.54.14_linux.run",
        ),
        "Linux-ppc64le": (
            "ef9a712daccf2805b4422f2301ff0eaa5c3ad41ef5d64b8626773bce7d1f41fe",
            "https://developer.download.nvidia.com/compute/cuda/12.4.0/local_installers/cuda_12.4.0_550.54.14_linux_ppc64le.run",
        ),
    },
    "12.3.2": {
        "Linux-aarch64": (
            "761b84e292b94c4d330f445d36326dfff90a418e909fb0baf3d6f03e24106d08",
            "https://developer.download.nvidia.com/compute/cuda/12.3.2/local_installers/cuda_12.3.2_545.23.08_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "24b2afc9f770d8cf43d6fa7adc2ebfd47c4084db01bdda1ce3ce0a4d493ba65b",
            "https://developer.download.nvidia.com/compute/cuda/12.3.2/local_installers/cuda_12.3.2_545.23.08_linux.run",
        ),
        "Linux-ppc64le": (
            "b876936fc80de10653523eadd846065db346b38ba6296f2d365772259cb2f198",
            "https://developer.download.nvidia.com/compute/cuda/12.3.2/local_installers/cuda_12.3.2_545.23.08_linux_ppc64le.run",
        ),
    },
    "12.3.1": {
        "Linux-aarch64": (
            "bce6bb8b293c33c3ed0c1b65120c70587cc29e1b94ea8679ebb14c32b3858b5e",
            "https://developer.download.nvidia.com/compute/cuda/12.3.1/local_installers/cuda_12.3.1_545.23.08_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "b73d18ccd5ff85bbae32b425dfb82729612ede65b07a37cd5e2b574190614038",
            "https://developer.download.nvidia.com/compute/cuda/12.3.1/local_installers/cuda_12.3.1_545.23.08_linux.run",
        ),
        "Linux-ppc64le": (
            "9da7e6e2beadc933aab73de79a84e133ddf03226371d3d7af83502748a978568",
            "https://developer.download.nvidia.com/compute/cuda/12.3.1/local_installers/cuda_12.3.1_545.23.08_linux_ppc64le.run",
        ),
    },
    "12.3.0": {
        "Linux-aarch64": (
            "9a8fb8acf46b88faf0d711bda3149e1706efbbae02fcb40ab72addfd0e9ce5df",
            "https://developer.download.nvidia.com/compute/cuda/12.3.0/local_installers/cuda_12.3.0_545.23.06_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "7c13face3af64d6e1648d6e3101d31c8111e747143acb0077d973c1690820422",
            "https://developer.download.nvidia.com/compute/cuda/12.3.0/local_installers/cuda_12.3.0_545.23.06_linux.run",
        ),
        "Linux-ppc64le": (
            "de15c04380ec35b194c07503bf434837bac5b427cf77b19a63962b1653d195d5",
            "https://developer.download.nvidia.com/compute/cuda/12.3.0/local_installers/cuda_12.3.0_545.23.06_linux_ppc64le.run",
        ),
    },
    "12.2.2": {
        "Linux-aarch64": (
            "4113a15e6b27a02638c72edeb5f89de4c9ea312febba12fc4cefff2edc882268",
            "https://developer.download.nvidia.com/compute/cuda/12.2.2/local_installers/cuda_12.2.2_535.104.05_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "2b39aae3e7618d9f59a3c8fa1f1bc61f29c0b0e0df75fb05076badb352952ef2",
            "https://developer.download.nvidia.com/compute/cuda/12.2.2/local_installers/cuda_12.2.2_535.104.05_linux.run",
        ),
        "Linux-ppc64le": (
            "18848278e7f2bd4b4481f5665633d7e3d46e9a562d175d5ff278218188b01342",
            "https://developer.download.nvidia.com/compute/cuda/12.2.2/local_installers/cuda_12.2.2_535.104.05_linux_ppc64le.run",
        ),
    },
    "12.2.1": {
        "Linux-aarch64": (
            "a9ae6bd02684c7acfb229484368bf2691d592767ce1aed10ae9aed92c81b9f09",
            "https://developer.download.nvidia.com/compute/cuda/12.2.1/local_installers/cuda_12.2.1_535.86.10_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "c51e814eaa756160a73289b1f35880cc38c18e1ddedc87f46f7ff0d1696bdb95",
            "https://developer.download.nvidia.com/compute/cuda/12.2.1/local_installers/cuda_12.2.1_535.86.10_linux.run",
        ),
        "Linux-ppc64le": (
            "8f1aa60cc1e14fd7853eeecd53a78b7dfb2b2da0512a312cc35e4f5b79454f94",
            "https://developer.download.nvidia.com/compute/cuda/12.2.1/local_installers/cuda_12.2.1_535.86.10_linux_ppc64le.run",
        ),
    },
    "12.2.0": {
        "Linux-aarch64": (
            "9c90d79bb63952cd30f1f57f9f8fe11e7a8967bba6f824df45d3464b5d37e5d8",
            "https://developer.download.nvidia.com/compute/cuda/12.2.0/local_installers/cuda_12.2.0_535.54.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "ecf3d2afadcbac029f0f4505785810d52d006e4b87ba79ff3f984336a2bbf518",
            "https://developer.download.nvidia.com/compute/cuda/12.2.0/local_installers/cuda_12.2.0_535.54.03_linux.run",
        ),
        "Linux-ppc64le": (
            "f7b5fde5f727b51c380c6199200d0525e8585475944ff8ad2791d06734f54230",
            "https://developer.download.nvidia.com/compute/cuda/12.2.0/local_installers/cuda_12.2.0_535.54.03_linux_ppc64le.run",
        ),
    },
    "12.1.1": {
        "Linux-aarch64": (
            "45ea4cd860f0a26d3db8ce032530f2ee0b55abdd587545213d395a73623b4278",
            "https://developer.download.nvidia.com/compute/cuda/12.1.1/local_installers/cuda_12.1.1_530.30.02_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "d74022d41d80105319dfa21beea39b77a5b9919539c0487a05caaf2446d6a70e",
            "https://developer.download.nvidia.com/compute/cuda/12.1.1/local_installers/cuda_12.1.1_530.30.02_linux.run",
        ),
        "Linux-ppc64le": (
            "c5950381f2c01fd52692372fc8e51d599e940ada2af2c82c3cc854ecff933eae",
            "https://developer.download.nvidia.com/compute/cuda/12.1.1/local_installers/cuda_12.1.1_530.30.02_linux_ppc64le.run",
        ),
    },
    "12.1.0": {
        "Linux-aarch64": (
            "1d0dd884f5257c12471dc455dc1a4aee8d620191737c0b2e40f016d8adc9d009",
            "https://developer.download.nvidia.com/compute/cuda/12.1.0/local_installers/cuda_12.1.0_530.30.02_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "68699036c12d71adb9ad2799dce2ff070270fab4488b90920b9756ab3f52c41c",
            "https://developer.download.nvidia.com/compute/cuda/12.1.0/local_installers/cuda_12.1.0_530.30.02_linux.run",
        ),
        "Linux-ppc64le": (
            "8d75bd9da953a51062b89b8c752cffcf02b02c85cb461291d354ac2cffb2da48",
            "https://developer.download.nvidia.com/compute/cuda/12.1.0/local_installers/cuda_12.1.0_530.30.02_linux_ppc64le.run",
        ),
    },
    "12.0.1": {
        "Linux-aarch64": (
            "835270a8db419b9dbaefc1bab8fe5caf6f2caf381975c4b0d35cc0718c26074a",
            "https://developer.download.nvidia.com/compute/cuda/12.0.1/local_installers/cuda_12.0.1_525.85.12_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "1b205a06272f1463f477276fdab903f3f666917c068e520738001e69c7a1875b",
            "https://developer.download.nvidia.com/compute/cuda/12.0.1/local_installers/cuda_12.0.1_525.85.12_linux.run",
        ),
        "Linux-ppc64le": (
            "1e81040223c25fd72895a1348e32463d7d0f5a7e74b5d2ace897220cb6d4d849",
            "https://developer.download.nvidia.com/compute/cuda/12.0.1/local_installers/cuda_12.0.1_525.85.12_linux_ppc64le.run",
        ),
    },
    "12.0.0": {
        "Linux-aarch64": (
            "cd13e9c65d4c8f895a968706f46064d536be09f9706bce081cc864b7e4fa4544",
            "https://developer.download.nvidia.com/compute/cuda/12.0.0/local_installers/cuda_12.0.0_525.60.13_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "905e9b9516900839fb76064719db752439f38b8cb730b49335d8bd53ddfad392",
            "https://developer.download.nvidia.com/compute/cuda/12.0.0/local_installers/cuda_12.0.0_525.60.13_linux.run",
        ),
        "Linux-ppc64le": (
            "117fe045c71668e45d41c6119b6f27875370c78e33fc56795b6fe014c796ec60",
            "https://developer.download.nvidia.com/compute/cuda/12.0.0/local_installers/cuda_12.0.0_525.60.13_linux_ppc64le.run",
        ),
    },
    "11.8.0": {
        "Linux-aarch64": (
            "e6e9a8d31163c9776b5e313fd7590877c5684e1ecddee741154f95704d4ed27c",
            "https://developer.download.nvidia.com/compute/cuda/11.8.0/local_installers/cuda_11.8.0_520.61.05_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "9223c4af3aebe4a7bbed9abd9b163b03a1b34b855fbc2b4a0d1b706ac09a5a16",
            "https://developer.download.nvidia.com/compute/cuda/11.8.0/local_installers/cuda_11.8.0_520.61.05_linux.run",
        ),
        "Linux-ppc64le": (
            "f917fb7617033223938543ad3ae923190d99507acc08a399d752a2868e87349d",
            "https://developer.download.nvidia.com/compute/cuda/11.8.0/local_installers/cuda_11.8.0_520.61.05_linux_ppc64le.run",
        ),
    },
    "11.7.1": {
        "Linux-aarch64": (
            "1607b98c30cb8efa52b9c8f564ec92d26ee1922cb677740aafacce313e544ecd",
            "https://developer.download.nvidia.com/compute/cuda/11.7.1/local_installers/cuda_11.7.1_515.65.01_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "52286a29706549b7d0feeb0e7e3eca1b15287c436a69fa880ad385b1be3e04db",
            "https://developer.download.nvidia.com/compute/cuda/11.7.1/local_installers/cuda_11.7.1_515.65.01_linux.run",
        ),
        "Linux-ppc64le": (
            "f59fc381cbd903da55bfea9f81534bd4d20e3db716c332be3d2c4804efc2ec6b",
            "https://developer.download.nvidia.com/compute/cuda/11.7.1/local_installers/cuda_11.7.1_515.65.01_linux_ppc64le.run",
        ),
    },
    "11.7.0": {
        "Linux-aarch64": (
            "e777839a618ca9a3d5ad42ded43a1b6392af2321a7327635a4afcc986876a21b",
            "https://developer.download.nvidia.com/compute/cuda/11.7.0/local_installers/cuda_11.7.0_515.43.04_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "087fdfcbba1f79543b1f78e43a8dfdac5f6db242d042dde820e16dc185892f26",
            "https://developer.download.nvidia.com/compute/cuda/11.7.0/local_installers/cuda_11.7.0_515.43.04_linux.run",
        ),
        "Linux-ppc64le": (
            "74a507ac54067c258e6b7c9063c98d411116ecc5c5397b1f6e6a999e86dff08a",
            "https://developer.download.nvidia.com/compute/cuda/11.7.0/local_installers/cuda_11.7.0_515.43.04_linux_ppc64le.run",
        ),
    },
    "11.6.2": {
        "Linux-aarch64": (
            "b20c014c6bba36b13c50da167ad42e9bd1cea24f3b6297b495ea129c0889f36e",
            "https://developer.download.nvidia.com/compute/cuda/11.6.2/local_installers/cuda_11.6.2_510.47.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "99b7a73dcc52a52cef4c1fceb4a60c3015ac9b6404082c1677d9efdaba1d4593",
            "https://developer.download.nvidia.com/compute/cuda/11.6.2/local_installers/cuda_11.6.2_510.47.03_linux.run",
        ),
        "Linux-ppc64le": (
            "869232ff8dbf295a71609738ac9e1b0079ca75597b427f1c026f42b36896afe8",
            "https://developer.download.nvidia.com/compute/cuda/11.6.2/local_installers/cuda_11.6.2_510.47.03_linux_ppc64le.run",
        ),
    },
    "11.6.1": {
        "Linux-aarch64": (
            "80586b003d58030004d465f5331dc69ee26c95a29516fb2488ff10f034139cb2",
            "https://developer.download.nvidia.com/compute/cuda/11.6.1/local_installers/cuda_11.6.1_510.47.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "ab219afce00b74200113269866fbff75ead037bcfc23551a8338c2684c984d7e",
            "https://developer.download.nvidia.com/compute/cuda/11.6.1/local_installers/cuda_11.6.1_510.47.03_linux.run",
        ),
        "Linux-ppc64le": (
            "ef762efbc00b67d572823c6ec338cc2c0cf0c096f41e6bce18e8d4501f260956",
            "https://developer.download.nvidia.com/compute/cuda/11.6.1/local_installers/cuda_11.6.1_510.47.03_linux_ppc64le.run",
        ),
    },
    "11.6.0": {
        "Linux-aarch64": (
            "5898579f5e59b708520883cb161089f5e4f3426158d1e9f973c49d224085d1d2",
            "https://developer.download.nvidia.com/compute/cuda/11.6.0/local_installers/cuda_11.6.0_510.39.01_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "1783da6d63970786040980b57fa3cb6420142159fc7d0e66f8f05c4905d98c83",
            "https://developer.download.nvidia.com/compute/cuda/11.6.0/local_installers/cuda_11.6.0_510.39.01_linux.run",
        ),
        "Linux-ppc64le": (
            "c86b866a42baf59ddc6f1f4a79e6d77213c90749e77e574f0e0d796a749ab7d0",
            "https://developer.download.nvidia.com/compute/cuda/11.6.0/local_installers/cuda_11.6.0_510.39.01_linux_ppc64le.run",
        ),
    },
    "11.5.2": {
        "Linux-aarch64": (
            "31337c8bdc224fa1bd07bc4b6a745798392428118cc8ea0fa4446ee4ad47dd30",
            "https://developer.download.nvidia.com/compute/cuda/11.5.2/local_installers/cuda_11.5.2_495.29.05_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "74959abf02bcba526f0a3aae322c7641b25da040ccd6236d07038f81997b73a6",
            "https://developer.download.nvidia.com/compute/cuda/11.5.2/local_installers/cuda_11.5.2_495.29.05_linux.run",
        ),
        "Linux-ppc64le": (
            "45c468f430436b3e95d5e485a6ba0ec1fa2b23dc6c551c1307b79996ecf0a7ed",
            "https://developer.download.nvidia.com/compute/cuda/11.5.2/local_installers/cuda_11.5.2_495.29.05_linux_ppc64le.run",
        ),
    },
    "11.5.1": {
        "Linux-aarch64": (
            "73e1d0e97c7fa686efe7e00fb1e5f179372c4eec8e14d4f44ab58d5f6cf57f63",
            "https://developer.download.nvidia.com/compute/cuda/11.5.1/local_installers/cuda_11.5.1_495.29.05_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "60bea2fc0fac95574015f865355afbf599422ec2c85554f5f052b292711a4bca",
            "https://developer.download.nvidia.com/compute/cuda/11.5.1/local_installers/cuda_11.5.1_495.29.05_linux.run",
        ),
        "Linux-ppc64le": (
            "9e0e494d945634fe8ad3e12d7b91806aa4220ed27487bb211030d651b27c67a9",
            "https://developer.download.nvidia.com/compute/cuda/11.5.1/local_installers/cuda_11.5.1_495.29.05_linux_ppc64le.run",
        ),
    },
    "11.5.0": {
        "Linux-aarch64": (
            "6ea9d520cc956cc751a5ac54f4acc39109627f4e614dd0b1a82cc86f2aa7d8c4",
            "https://developer.download.nvidia.com/compute/cuda/11.5.0/local_installers/cuda_11.5.0_495.29.05_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "ae0a1693d9497cf3d81e6948943e3794636900db71c98d58eefdacaf7f1a1e4c",
            "https://developer.download.nvidia.com/compute/cuda/11.5.0/local_installers/cuda_11.5.0_495.29.05_linux.run",
        ),
        "Linux-ppc64le": (
            "95baefdc5adf165189407b119861ffb2e9800fd94d7fc81d10fb81ed36dc12db",
            "https://developer.download.nvidia.com/compute/cuda/11.5.0/local_installers/cuda_11.5.0_495.29.05_linux_ppc64le.run",
        ),
    },
    "11.4.4": {
        "Linux-aarch64": (
            "c5c08531e48e8fdc2704fa1c1f7195f2c7edd2ee10a466d0e24d05b77d109435",
            "https://developer.download.nvidia.com/compute/cuda/11.4.4/local_installers/cuda_11.4.4_470.82.01_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "44545a7abb4b66dfc201dcad787b5e8352e5b7ddf3e3cc5b2e9177af419c25c8",
            "https://developer.download.nvidia.com/compute/cuda/11.4.4/local_installers/cuda_11.4.4_470.82.01_linux.run",
        ),
        "Linux-ppc64le": (
            "c71cd4e6c05fde11c0485369a73e7f356080e7a18f0e3ad7244e8fc03a9dd3e2",
            "https://developer.download.nvidia.com/compute/cuda/11.4.4/local_installers/cuda_11.4.4_470.82.01_linux_ppc64le.run",
        ),
    },
    "11.4.3": {
        "Linux-aarch64": (
            "e02db34a487ea3de3eec9db80efd09f12eb69d55aca686cecaeae96a9747b1d4",
            "https://developer.download.nvidia.com/compute/cuda/11.4.3/local_installers/cuda_11.4.3_470.82.01_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "749183821ffc051e123f12ebdeb171b263d55b86f0dd7c8f23611db1802d6c37",
            "https://developer.download.nvidia.com/compute/cuda/11.4.3/local_installers/cuda_11.4.3_470.82.01_linux.run",
        ),
        "Linux-ppc64le": (
            "08f29cc3ed0b3b82dd9b007186237be2352bb552f99230c450a25e768f5754ee",
            "https://developer.download.nvidia.com/compute/cuda/11.4.3/local_installers/cuda_11.4.3_470.82.01_linux_ppc64le.run",
        ),
    },
    "11.4.2": {
        "Linux-aarch64": (
            "f2c4a52e06329606c8dfb7c5ea3f4cb4c0b28f9d3fdffeeb734fcc98daf580d8",
            "https://developer.download.nvidia.com/compute/cuda/11.4.2/local_installers/cuda_11.4.2_470.57.02_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "bbd87ca0e913f837454a796367473513cddef555082e4d86ed9a38659cc81f0a",
            "https://developer.download.nvidia.com/compute/cuda/11.4.2/local_installers/cuda_11.4.2_470.57.02_linux.run",
        ),
        "Linux-ppc64le": (
            "a917c2e53dc13fdda7def71fd40920bf3809d5a2caa3e9acfe377fb9fb22f12d",
            "https://developer.download.nvidia.com/compute/cuda/11.4.2/local_installers/cuda_11.4.2_470.57.02_linux_ppc64le.run",
        ),
    },
    "11.4.1": {
        "Linux-aarch64": (
            "8efa725a41dfd3c0c0f453c2dd535d149154102bf2b791718859417b4f84f922",
            "https://developer.download.nvidia.com/compute/cuda/11.4.1/local_installers/cuda_11.4.1_470.57.02_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "dd6c339a719989d2518f5d54eeac1ed707d0673f8664ba0c4d4b2af7c3ba0005",
            "https://developer.download.nvidia.com/compute/cuda/11.4.1/local_installers/cuda_11.4.1_470.57.02_linux.run",
        ),
        "Linux-ppc64le": (
            "dd92ca04f76ad938da3480e2901c0e52dbff6028ada63c09071ed9e3055dc361",
            "https://developer.download.nvidia.com/compute/cuda/11.4.1/local_installers/cuda_11.4.1_470.57.02_linux_ppc64le.run",
        ),
    },
    "11.4.0": {
        "Linux-aarch64": (
            "f0c8e80d98a601ddca031b6764459984366008c7d3847e7c7f99b36bd4438e3c",
            "https://developer.download.nvidia.com/compute/cuda/11.4.0/local_installers/cuda_11.4.0_470.42.01_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "d219db30f7415a115a4ea22bdbb5984b0a18f7f891cad6074c5da45d223aaa4b",
            "https://developer.download.nvidia.com/compute/cuda/11.4.0/local_installers/cuda_11.4.0_470.42.01_linux.run",
        ),
        "Linux-ppc64le": (
            "6eb2fd0d9d5bc39fb243b5e1789ff827f325d098cd1fbb828a0499552b9544cc",
            "https://developer.download.nvidia.com/compute/cuda/11.4.0/local_installers/cuda_11.4.0_470.42.01_linux_ppc64le.run",
        ),
    },
    "11.3.1": {
        "Linux-aarch64": (
            "39990d3da88b21289ac20850bc183f0b66275f32e1f562b551c05843bf506e4c",
            "https://developer.download.nvidia.com/compute/cuda/11.3.1/local_installers/cuda_11.3.1_465.19.01_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "ad93ea98efced35855c58d3a0fc326377c60917cb3e8c017d3e6d88819bf2934",
            "https://developer.download.nvidia.com/compute/cuda/11.3.1/local_installers/cuda_11.3.1_465.19.01_linux.run",
        ),
        "Linux-ppc64le": (
            "220f2c10a21500d62b03c6848c1659ebb3a8e10dc0915ab87b86b397058407c5",
            "https://developer.download.nvidia.com/compute/cuda/11.3.1/local_installers/cuda_11.3.1_465.19.01_linux_ppc64le.run",
        ),
    },
    "11.3.0": {
        "Linux-aarch64": (
            "f7b284cf055fcf18be9a9aa216e3c7968d3e011446eb0c7200a3353c223ce718",
            "https://developer.download.nvidia.com/compute/cuda/11.3.0/local_installers/cuda_11.3.0_465.19.01_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "262da7f77db177b153a6b70b5812210f3f72f00eb608ab9cf2a4582328c4bf5c",
            "https://developer.download.nvidia.com/compute/cuda/11.3.0/local_installers/cuda_11.3.0_465.19.01_linux.run",
        ),
        "Linux-ppc64le": (
            "c0010107933b575a87e27b1293e5dc32b74201486f4ae2f4c8695ea727d22857",
            "https://developer.download.nvidia.com/compute/cuda/11.3.0/local_installers/cuda_11.3.0_465.19.01_linux_ppc64le.run",
        ),
    },
    "11.2.2": {
        "Linux-aarch64": (
            "2f915ad631331eebdafaabd971723a60290ae8bb090d771075b9e6a0b28cbae6",
            "https://developer.download.nvidia.com/compute/cuda/11.2.2/local_installers/cuda_11.2.2_460.32.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "0a2e477224af7f6003b49edfd2bfee07667a8148fe3627cfd2765f6ad72fa19d",
            "https://developer.download.nvidia.com/compute/cuda/11.2.2/local_installers/cuda_11.2.2_460.32.03_linux.run",
        ),
        "Linux-ppc64le": (
            "2304ec235fe5d1f8bf75f00dc2c2d11473759dc23428dbbd5fb5040bc8c757e3",
            "https://developer.download.nvidia.com/compute/cuda/11.2.2/local_installers/cuda_11.2.2_460.32.03_linux_ppc64le.run",
        ),
    },
    "11.2.1": {
        "Linux-aarch64": (
            "4b322fa6477d1a2cd2f2f526fa520c0f90bef2c264ef8435cb016bebb5456c5e",
            "https://developer.download.nvidia.com/compute/cuda/11.2.1/local_installers/cuda_11.2.1_460.32.03_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "1da98cb897cc5f58a7445a4a66ca4f6926867706cb3af58a669cdcd8dc3d17c8",
            "https://developer.download.nvidia.com/compute/cuda/11.2.1/local_installers/cuda_11.2.1_460.32.03_linux.run",
        ),
        "Linux-ppc64le": (
            "b3e8b6cd76872deb3acd050d32e197bc1c655e142b169070f0f9753680461a3f",
            "https://developer.download.nvidia.com/compute/cuda/11.2.1/local_installers/cuda_11.2.1_460.32.03_linux_ppc64le.run",
        ),
    },
    "11.2.0": {
        "Linux-aarch64": (
            "c11dc274660e9b47b0f25ca66861a7406246a7191f1b04d0710515fcac0fa6cd",
            "https://developer.download.nvidia.com/compute/cuda/11.2.0/local_installers/cuda_11.2.0_460.27.04_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "9c50283241ac325d3085289ed9b9c170531369de41165ce271352d4a898cbdce",
            "https://developer.download.nvidia.com/compute/cuda/11.2.0/local_installers/cuda_11.2.0_460.27.04_linux.run",
        ),
        "Linux-ppc64le": (
            "adc3267df5dbfdaf51cb4c9b227ba6bfd979a39d9b4136bba0eba6b1dd2a2731",
            "https://developer.download.nvidia.com/compute/cuda/11.2.0/local_installers/cuda_11.2.0_460.27.04_linux_ppc64le.run",
        ),
    },
    "11.1.1": {
        "Linux-aarch64": (
            "9ab1dbafba205c06bea8c88e38cdadb3038af19cb56e7b3ba734d3d7a84b8f02",
            "https://developer.download.nvidia.com/compute/cuda/11.1.1/local_installers/cuda_11.1.1_455.32.00_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "3eae6727086024925ebbcef3e9a45ad379d8490768fd00f9c2d8b6fd9cd8dd8f",
            "https://developer.download.nvidia.com/compute/cuda/11.1.1/local_installers/cuda_11.1.1_455.32.00_linux.run",
        ),
        "Linux-ppc64le": (
            "023e571fe26ee829c98138dfc305a92279854aac7d184d255fd58c06c6af3c17",
            "https://developer.download.nvidia.com/compute/cuda/11.1.1/local_installers/cuda_11.1.1_455.32.00_linux_ppc64le.run",
        ),
    },
    "11.1.0": {
        "Linux-aarch64": (
            "878cbd36c5897468ef28f02da50b2f546af0434a8a89d1c724a4d2013d6aa993",
            "https://developer.download.nvidia.com/compute/cuda/11.1.0/local_installers/cuda_11.1.0_455.23.05_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "858cbab091fde94556a249b9580fadff55a46eafbcb4d4a741d2dcd358ab94a5",
            "https://developer.download.nvidia.com/compute/cuda/11.1.0/local_installers/cuda_11.1.0_455.23.05_linux.run",
        ),
        "Linux-ppc64le": (
            "a561e6f7f659bc4100e4713523b0b8aad6b36aa77fac847f6423e7780c750064",
            "https://developer.download.nvidia.com/compute/cuda/11.1.0/local_installers/cuda_11.1.0_455.23.05_linux_ppc64le.run",
        ),
    },
    "11.0.3": {
        "Linux-aarch64": (
            "1e24f61f79c1043aa3d1d126ff6158daa03a62a51b5195a2ed5fbe75c3b718f3",
            "https://developer.download.nvidia.com/compute/cuda/11.0.3/local_installers/cuda_11.0.3_450.51.06_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "b079c4e408adf88c3f1ffb8418a97dc4227c37935676b4bf4ca0beec6c328cc0",
            "https://developer.download.nvidia.com/compute/cuda/11.0.3/local_installers/cuda_11.0.3_450.51.06_linux.run",
        ),
        "Linux-ppc64le": (
            "4775b21df004b1433bafff9b48a324075c008509f4c0fe28cd060d042d2e0794",
            "https://developer.download.nvidia.com/compute/cuda/11.0.3/local_installers/cuda_11.0.3_450.51.06_linux_ppc64le.run",
        ),
    },
    "11.0.2": {
        "Linux-aarch64": (
            "23851e30f7c47a1baad92891abde0adbc783de5962c7480b9725198ceacda4a0",
            "https://developer.download.nvidia.com/compute/cuda/11.0.2/local_installers/cuda_11.0.2_450.51.05_linux_sbsa.run",
        ),
        "Linux-x86_64": (
            "48247ada0e3f106051029ae8f70fbd0c238040f58b0880e55026374a959a69c1",
            "https://developer.download.nvidia.com/compute/cuda/11.0.2/local_installers/cuda_11.0.2_450.51.05_linux.run",
        ),
        "Linux-ppc64le": (
            "db06d0f3fbf6f7aa1f106fc921ad1c86162210a26e8cb65b171c5240a3bf75da",
            "https://developer.download.nvidia.com/compute/cuda/11.0.2/local_installers/cuda_11.0.2_450.51.05_linux_ppc64le.run",
        ),
    },
    "10.2.89": {
        "Linux-x86_64": (
            "560d07fdcf4a46717f2242948cd4f92c5f9b6fc7eae10dd996614da913d5ca11",
            "https://developer.download.nvidia.com/compute/cuda/10.2/Prod/local_installers/cuda_10.2.89_440.33.01_linux.run",
        ),
        "Linux-ppc64le": (
            "5227774fcb8b10bd2d8714f0a716a75d7a2df240a9f2a49beb76710b1c0fc619",
            "https://developer.download.nvidia.com/compute/cuda/10.2/Prod/local_installers/cuda_10.2.89_440.33.01_linux_ppc64le.run",
        ),
    },
    "10.1.243": {
        "Linux-x86_64": (
            "e7c22dc21278eb1b82f34a60ad7640b41ad3943d929bebda3008b72536855d31",
            "https://developer.download.nvidia.com/compute/cuda/10.1/Prod/local_installers/cuda_10.1.243_418.87.00_linux.run",
        ),
        "Linux-ppc64le": (
            "b198002eef010bab9e745ae98e47567c955d00cf34cc8f8d2f0a6feb810523bf",
            "https://developer.download.nvidia.com/compute/cuda/10.1/Prod/local_installers/cuda_10.1.243_418.87.00_linux_ppc64le.run",
        ),
    },
    "10.0.130": {
        "Linux-x86_64": (
            "92351f0e4346694d0fcb4ea1539856c9eb82060c25654463bfd8574ec35ee39a",
            "https://developer.nvidia.com/compute/cuda/10.0/Prod/local_installers/cuda_10.0.130_410.48_linux",
        )
    },
    "9.2.88": {
        "Linux-x86_64": (
            "8d02cc2a82f35b456d447df463148ac4cc823891be8820948109ad6186f2667c",
            "https://developer.nvidia.com/compute/cuda/9.2/Prod/local_installers/cuda_9.2.88_396.26_linux",
        )
    },
    "9.1.85": {
        "Linux-x86_64": (
            "8496c72b16fee61889f9281449b5d633d0b358b46579175c275d85c9205fe953",
            "https://developer.nvidia.com/compute/cuda/9.1/Prod/local_installers/cuda_9.1.85_387.26_linux",
        )
    },
    "9.0.176": {
        "Linux-x86_64": (
            "96863423feaa50b5c1c5e1b9ec537ef7ba77576a3986652351ae43e66bcd080c",
            "https://developer.nvidia.com/compute/cuda/9.0/Prod/local_installers/cuda_9.0.176_384.81_linux-run",
        )
    },
    "8.0.61": {
        "Linux-x86_64": (
            "9ceca9c2397f841024e03410bfd6eabfd72b384256fbed1c1e4834b5b0ce9dc4",
            "https://developer.nvidia.com/compute/cuda/8.0/Prod2/local_installers/cuda_8.0.61_375.26_linux-run",
        )
    },
    "8.0.44": {
        "Linux-x86_64": (
            "64dc4ab867261a0d690735c46d7cc9fc60d989da0d69dc04d1714e409cacbdf0",
            "https://developer.nvidia.com/compute/cuda/8.0/prod/local_installers/cuda_8.0.44_linux-run",
        )
    },
    "7.5.18": {
        "Linux-x86_64": (
            "08411d536741075131a1858a68615b8b73c51988e616e83b835e4632eea75eec",
            "https://developer.download.nvidia.com/compute/cuda/7.5/Prod/local_installers/cuda_7.5.18_linux.run",
        )
    },
    "6.5.14": {
        "Linux-x86_64": (
            "f3e527f34f317314fe8fcd8c85f10560729069298c0f73105ba89225db69da48",
            "https://developer.download.nvidia.com/compute/cuda/6_5/rel/installers/cuda_6.5.14_linux_64.run",
        )
    },
    "6.0.37": {
        "Linux-x86_64": (
            "991e436c7a6c94ec67cf44204d136adfef87baa3ded270544fa211179779bc40",
            "https://developer.download.nvidia.com/compute/cuda/6_0/rel/installers/cuda_6.0.37_linux_64.run",
        )
    },
}

# Generated from https://developer.download.nvidia.com/compute/cuda/redist/redistrib_<version>.json
_redist_url = "https://developer.download.nvidia.com/compute/cuda/redist"

_redist_platforms = {"x86_64": "linux-x86_64", "aarch64": "linux-sbsa"}

_redist_optional = {"cuda_gdb": "+gdb", "nsight_compute": "+nsight", "nsight_systems": "+nsight"}

_redist_manifests = {
    "13.4.2": "015b97aa3977d4d0bade1631b226b6d4cbe48751cc841aad9193295df7f9047a",
    "13.4.1": "e24677584a7161a69f370271fc638b252a0e77e48bdf5fccf1862bae028c08d5",
    "13.3.1": "a93703b6d7b8e4847c6640918904c5e7b96726d3eab8fbf8c9a9fce527a65bd0",
    "13.3.0": "507eddaab1360336bc0fe17b77552e0b7dfe1e74da888671c3a2f5fad7775db1",
    "13.2.1": "a4cd46534f04a2be56e57a0300012b584276e8783333663ee56c9e8457a02783",
    "13.2.0": "8ce26ee1cb7ff13286f20dd2c6efbe268776bb13d71108c69cd04453b9d85d2b",
    "13.1.2": "33001778b29e0ad294d97eed123f2aec99a15403e8505eef43a86cdcdd6ef583",
    "13.1.1": "97cf605ccc4751825b1865f4af571c9b50dd29ffd13e9a38b296a9ecb1f0d422",
    "13.1.0": "55304d9d831bb095d9594aab276f96d2f0e30919f4cc1b3f6ca78cdb5f643e11",
    "13.0.2": "fce66717a81c510ffeb89ecc3e79849ab34af3b80139f750876d9033e31d71c2",
    "13.0.1": "9c494bc13b34e8fbcad083a6486d185b0906068b821722502edf9d0e3bd14096",
    "13.0.0": "fe6a86b54450d03ae709123a52717870c49046d65d45303ce585c7aa8a83a217",
}

_redist_components = {
    "13.4.2": {
        "cccl": "13.3.4.3.1",
        "cuda_crt": "13.4.92",
        "cuda_ctadvisor": "13.4.92",
        "cuda_cudart": "13.4.92",
        "cuda_culibos": "13.4.92",
        "cuda_cuobjdump": "13.4.92",
        "cuda_cupti": "13.4.92",
        "cuda_cuxxfilt": "13.4.92",
        "cuda_documentation": "13.4.92",
        "cuda_gdb": "13.4.92",
        "cuda_nvcc": "13.4.92",
        "cuda_nvdisasm": "13.4.92",
        "cuda_nvml_dev": "13.4.92",
        "cuda_nvprune": "13.4.92",
        "cuda_nvrtc": "13.4.92",
        "cuda_nvtx": "13.4.92",
        "cuda_opencl": "13.4.92",
        "cuda_profiler_api": "13.4.92",
        "cuda_sandbox_dev": "13.4.92",
        "cuda_sanitizer_api": "13.4.92",
        "cuda_tileiras": "13.4.92",
        "libcublas": "13.8.0.4",
        "libcufft": "12.4.0.43",
        "libcufile": "1.19.1.55",
        "libcuobjclient": "1.3.1.55",
        "libcurand": "10.4.4.72",
        "libcusolver": "12.3.4.7",
        "libcusparse": "12.8.6.72",
        "libnpp": "13.2.0.58",
        "libnvfatbin": "13.4.92",
        "libnvjitlink": "13.4.92",
        "libnvjpeg": "13.2.3.58",
        "libnvptxcompiler": "13.4.92",
        "libnvvm": "13.4.92",
        "nsight_compute": "2026.3.1.2",
        "nsight_systems": "2026.3.2.476",
    },
    "13.4.1": {
        "cccl": "13.3.4.2.1",
        "cuda_crt": "13.4.59",
        "cuda_ctadvisor": "13.4.49",
        "cuda_cudart": "13.4.49",
        "cuda_culibos": "13.4.49",
        "cuda_cuobjdump": "13.4.49",
        "cuda_cupti": "13.4.58",
        "cuda_cuxxfilt": "13.4.49",
        "cuda_documentation": "13.4.49",
        "cuda_gdb": "13.4.49",
        "cuda_nvcc": "13.4.59",
        "cuda_nvdisasm": "13.4.49",
        "cuda_nvml_dev": "13.4.61",
        "cuda_nvprune": "13.4.49",
        "cuda_nvrtc": "13.4.59",
        "cuda_nvtx": "13.4.49",
        "cuda_opencl": "13.4.49",
        "cuda_profiler_api": "13.4.49",
        "cuda_sandbox_dev": "13.4.49",
        "cuda_sanitizer_api": "13.4.57",
        "cuda_tileiras": "13.4.59",
        "libcublas": "13.7.0.27",
        "libcufft": "12.4.0.34",
        "libcufile": "1.19.0.109",
        "libcuobjclient": "1.3.0.109",
        "libcurand": "10.4.4.49",
        "libcusolver": "12.3.2.15",
        "libcusparse": "12.8.6.49",
        "libnpp": "13.2.0.35",
        "libnvfatbin": "13.4.49",
        "libnvjitlink": "13.4.52",
        "libnvjpeg": "13.2.2.35",
        "libnvptxcompiler": "13.4.59",
        "libnvvm": "13.4.59",
        "nsight_compute": "2026.3.0.13",
        "nsight_systems": "2026.3.2.313",
    },
    "13.3.1": {
        "cccl": "13.3.3.4.1",
        "cuda_crt": "13.3.73",
        "cuda_ctadvisor": "13.3.33",
        "cuda_cudart": "13.3.29",
        "cuda_culibos": "13.3.33",
        "cuda_cuobjdump": "13.3.73",
        "cuda_cupti": "13.3.75",
        "cuda_cuxxfilt": "13.3.29",
        "cuda_documentation": "13.3.73",
        "cuda_gdb": "13.3.73",
        "cuda_nvcc": "13.3.73",
        "cuda_nvdisasm": "13.3.73",
        "cuda_nvml_dev": "13.3.29",
        "cuda_nvprune": "13.3.29",
        "cuda_nvrtc": "13.3.33",
        "cuda_nvtx": "13.3.29",
        "cuda_opencl": "13.3.27",
        "cuda_profiler_api": "13.3.27",
        "cuda_sandbox_dev": "13.3.29",
        "cuda_sanitizer_api": "13.3.75",
        "cuda_tileiras": "13.3.36",
        "libcublas": "13.6.0.2",
        "libcufft": "12.3.0.29",
        "libcufile": "1.18.1.6",
        "libcuobjclient": "1.2.0.68",
        "libcurand": "10.4.3.29",
        "libcusolver": "12.2.6.9",
        "libcusparse": "12.8.2.51",
        "libnpp": "13.1.2.81",
        "libnvfatbin": "13.3.29",
        "libnvjitlink": "13.3.33",
        "libnvjpeg": "13.2.1.68",
        "libnvptxcompiler": "13.3.73",
        "libnvvm": "13.3.73",
        "nsight_compute": "2026.2.1.5",
        "nsight_systems": "2026.1.3.425",
    },
    "13.3.0": {
        "cccl": "13.3.3.3.1",
        "cuda_crt": "13.3.33",
        "cuda_ctadvisor": "13.3.33",
        "cuda_cudart": "13.3.29",
        "cuda_culibos": "13.3.33",
        "cuda_cuobjdump": "13.3.29",
        "cuda_cupti": "13.3.35",
        "cuda_cuxxfilt": "13.3.29",
        "cuda_documentation": "13.3.40",
        "cuda_gdb": "13.3.27",
        "cuda_nvcc": "13.3.33",
        "cuda_nvdisasm": "13.3.29",
        "cuda_nvml_dev": "13.3.29",
        "cuda_nvprune": "13.3.29",
        "cuda_nvrtc": "13.3.33",
        "cuda_nvtx": "13.3.29",
        "cuda_opencl": "13.3.27",
        "cuda_profiler_api": "13.3.27",
        "cuda_sandbox_dev": "13.3.29",
        "cuda_sanitizer_api": "13.3.27",
        "cuda_tileiras": "13.3.36",
        "libcublas": "13.5.1.27",
        "libcufft": "12.3.0.29",
        "libcufile": "1.18.0.66",
        "libcuobjclient": "1.2.0.59",
        "libcurand": "10.4.3.29",
        "libcusolver": "12.2.2.18",
        "libcusparse": "12.8.1.7",
        "libnpp": "13.1.2.48",
        "libnvfatbin": "13.3.29",
        "libnvjitlink": "13.3.33",
        "libnvjpeg": "13.2.0.21",
        "libnvptxcompiler": "13.3.33",
        "libnvvm": "13.3.33",
        "nsight_compute": "2026.2.0.7",
        "nsight_systems": "2026.1.3.243",
    },
    "13.2.1": {
        "cuda_cccl": "13.2.75",
        "cuda_crt": "13.2.78",
        "cuda_ctadvisor": "13.2.78",
        "cuda_cudart": "13.2.75",
        "cuda_culibos": "13.2.75",
        "cuda_cuobjdump": "13.2.78",
        "cuda_cupti": "13.2.75",
        "cuda_cuxxfilt": "13.2.78",
        "cuda_documentation": "13.2.75",
        "cuda_gdb": "13.2.75",
        "cuda_nvcc": "13.2.78",
        "cuda_nvdisasm": "13.2.78",
        "cuda_nvml_dev": "13.2.82",
        "cuda_nvprune": "13.2.78",
        "cuda_nvrtc": "13.2.78",
        "cuda_nvtx": "13.2.75",
        "cuda_opencl": "13.2.75",
        "cuda_profiler_api": "13.2.75",
        "cuda_sandbox_dev": "13.2.82",
        "cuda_sanitizer_api": "13.2.76",
        "cuda_tileiras": "13.2.78",
        "libcublas": "13.4.0.1",
        "libcufft": "12.2.0.46",
        "libcufile": "1.17.1.22",
        "libcuobjclient": "1.1.1.22",
        "libcurand": "10.4.2.55",
        "libcusolver": "12.2.0.1",
        "libcusparse": "12.7.10.1",
        "libnpp": "13.1.0.48",
        "libnvfatbin": "13.2.78",
        "libnvjitlink": "13.2.78",
        "libnvjpeg": "13.1.0.48",
        "libnvptxcompiler": "13.2.78",
        "libnvvm": "13.2.78",
        "nsight_compute": "2026.1.1.2",
        "nsight_systems": "2025.6.3.541",
    },
    "13.2.0": {
        "cuda_cccl": "13.2.27",
        "cuda_crt": "13.2.51",
        "cuda_ctadvisor": "13.2.51",
        "cuda_cudart": "13.2.51",
        "cuda_culibos": "13.2.51",
        "cuda_cuobjdump": "13.2.51",
        "cuda_cupti": "13.2.23",
        "cuda_cuxxfilt": "13.2.51",
        "cuda_documentation": "13.2.51",
        "cuda_gdb": "13.2.20",
        "cuda_nvcc": "13.2.51",
        "cuda_nvdisasm": "13.2.51",
        "cuda_nvml_dev": "13.2.51",
        "cuda_nvprune": "13.2.51",
        "cuda_nvrtc": "13.2.51",
        "cuda_nvtx": "13.2.20",
        "cuda_opencl": "13.2.51",
        "cuda_profiler_api": "13.2.20",
        "cuda_sandbox_dev": "13.2.51",
        "cuda_sanitizer_api": "13.2.23",
        "cuda_tileiras": "13.2.51",
        "libcublas": "13.3.0.5",
        "libcufft": "12.2.0.37",
        "libcufile": "1.17.0.44",
        "libcuobjclient": "1.1.0.44",
        "libcurand": "10.4.2.51",
        "libcusolver": "12.1.0.51",
        "libcusparse": "12.7.9.17",
        "libnpp": "13.1.0.44",
        "libnvfatbin": "13.2.51",
        "libnvjitlink": "13.2.51",
        "libnvjpeg": "13.0.4.44",
        "libnvptxcompiler": "13.2.51",
        "libnvvm": "13.2.51",
        "nsight_compute": "2026.1.0.9",
        "nsight_systems": "2025.6.3.343",
    },
    "13.1.2": {
        "cuda_cccl": "13.1.115",
        "cuda_crt": "13.1.115",
        "cuda_ctadvisor": "13.1.115",
        "cuda_cudart": "13.1.80",
        "cuda_culibos": "13.1.115",
        "cuda_cuobjdump": "13.1.115",
        "cuda_cupti": "13.1.115",
        "cuda_cuxxfilt": "13.1.115",
        "cuda_documentation": "13.1.115",
        "cuda_gdb": "13.1.115",
        "cuda_nvcc": "13.1.115",
        "cuda_nvdisasm": "13.1.115",
        "cuda_nvml_dev": "13.1.115",
        "cuda_nvprune": "13.1.115",
        "cuda_nvrtc": "13.1.115",
        "cuda_nvtx": "13.1.115",
        "cuda_opencl": "13.1.115",
        "cuda_profiler_api": "13.1.115",
        "cuda_sandbox_dev": "13.1.115",
        "cuda_sanitizer_api": "13.1.118",
        "cuda_tileiras": "13.1.80",
        "libcublas": "13.2.2.2",
        "libcufft": "12.1.0.78",
        "libcufile": "1.16.1.26",
        "libcuobjclient": "1.0.0.26",
        "libcurand": "10.4.1.81",
        "libcusolver": "12.0.9.81",
        "libcusparse": "12.7.3.1",
        "libnpp": "13.0.3.3",
        "libnvfatbin": "13.1.115",
        "libnvjitlink": "13.1.115",
        "libnvjpeg": "13.0.3.75",
        "libnvptxcompiler": "13.1.115",
        "libnvvm": "13.1.115",
        "nsight_compute": "2025.4.1.2",
        "nsight_systems": "2025.5.2.266",
    },
    "13.1.1": {
        "cuda_cccl": "13.1.115",
        "cuda_crt": "13.1.115",
        "cuda_ctadvisor": "13.1.115",
        "cuda_cudart": "13.1.80",
        "cuda_culibos": "13.1.115",
        "cuda_cuobjdump": "13.1.115",
        "cuda_cupti": "13.1.115",
        "cuda_cuxxfilt": "13.1.115",
        "cuda_documentation": "13.1.115",
        "cuda_gdb": "13.1.115",
        "cuda_nvcc": "13.1.115",
        "cuda_nvdisasm": "13.1.115",
        "cuda_nvml_dev": "13.1.115",
        "cuda_nvprune": "13.1.115",
        "cuda_nvrtc": "13.1.115",
        "cuda_nvtx": "13.1.115",
        "cuda_opencl": "13.1.115",
        "cuda_profiler_api": "13.1.115",
        "cuda_sandbox_dev": "13.1.115",
        "cuda_sanitizer_api": "13.1.118",
        "cuda_tileiras": "13.1.80",
        "libcublas": "13.2.1.1",
        "libcufft": "12.1.0.78",
        "libcufile": "1.16.1.26",
        "libcuobjclient": "1.0.0.26",
        "libcurand": "10.4.1.81",
        "libcusolver": "12.0.9.81",
        "libcusparse": "12.7.3.1",
        "libnpp": "13.0.3.3",
        "libnvfatbin": "13.1.115",
        "libnvjitlink": "13.1.115",
        "libnvjpeg": "13.0.3.75",
        "libnvptxcompiler": "13.1.115",
        "libnvvm": "13.1.115",
        "nsight_compute": "2025.4.1.2",
        "nsight_systems": "2025.5.2.266",
    },
    "13.1.0": {
        "cuda_cccl": "13.1.78",
        "cuda_crt": "13.1.80",
        "cuda_ctadvisor": "13.1.80",
        "cuda_cudart": "13.1.80",
        "cuda_culibos": "13.1.68",
        "cuda_cuobjdump": "13.1.80",
        "cuda_cupti": "13.1.75",
        "cuda_cuxxfilt": "13.1.80",
        "cuda_documentation": "13.1.80",
        "cuda_gdb": "13.1.68",
        "cuda_nvcc": "13.1.80",
        "cuda_nvdisasm": "13.1.80",
        "cuda_nvml_dev": "13.1.68",
        "cuda_nvprune": "13.1.80",
        "cuda_nvrtc": "13.1.80",
        "cuda_nvtx": "13.1.68",
        "cuda_opencl": "13.1.80",
        "cuda_profiler_api": "13.1.80",
        "cuda_sandbox_dev": "13.1.68",
        "cuda_sanitizer_api": "13.1.75",
        "cuda_tileiras": "13.1.80",
        "libcublas": "13.2.0.9",
        "libcufft": "12.1.0.31",
        "libcufile": "1.16.0.49",
        "libcurand": "10.4.1.34",
        "libcusolver": "12.0.7.41",
        "libcusparse": "12.7.2.19",
        "libnpp": "13.0.2.21",
        "libnvfatbin": "13.1.80",
        "libnvjitlink": "13.1.80",
        "libnvjpeg": "13.0.2.28",
        "libnvptxcompiler": "13.1.80",
        "libnvvm": "13.1.80",
        "nsight_compute": "2025.4.0.12",
        "nsight_systems": "2025.5.2.266",
    },
    "13.0.2": {
        "cuda_cccl": "13.0.85",
        "cuda_crt": "13.0.88",
        "cuda_ctadvisor": "13.0.85",
        "cuda_cudart": "13.0.96",
        "cuda_culibos": "13.0.85",
        "cuda_cuobjdump": "13.0.85",
        "cuda_cupti": "13.0.85",
        "cuda_cuxxfilt": "13.0.85",
        "cuda_documentation": "13.0.85",
        "cuda_gdb": "13.0.85",
        "cuda_nvcc": "13.0.88",
        "cuda_nvdisasm": "13.0.85",
        "cuda_nvml_dev": "13.0.87",
        "cuda_nvprune": "13.0.85",
        "cuda_nvrtc": "13.0.88",
        "cuda_nvtx": "13.0.85",
        "cuda_opencl": "13.0.85",
        "cuda_profiler_api": "13.0.85",
        "cuda_sandbox_dev": "13.0.85",
        "cuda_sanitizer_api": "13.0.85",
        "libcublas": "13.1.0.3",
        "libcufft": "12.0.0.61",
        "libcufile": "1.15.1.6",
        "libcurand": "10.4.0.35",
        "libcusolver": "12.0.4.66",
        "libcusparse": "12.6.3.3",
        "libnpp": "13.0.1.2",
        "libnvfatbin": "13.0.85",
        "libnvjitlink": "13.0.88",
        "libnvjpeg": "13.0.1.86",
        "libnvptxcompiler": "13.0.88",
        "libnvvm": "13.0.88",
        "nsight_compute": "2025.3.1.4",
        "nsight_systems": "2025.3.2.474",
    },
    "13.0.1": {
        "cuda_cccl": "13.0.85",
        "cuda_crt": "13.0.88",
        "cuda_ctadvisor": "13.0.85",
        "cuda_cudart": "13.0.88",
        "cuda_culibos": "13.0.85",
        "cuda_cuobjdump": "13.0.85",
        "cuda_cupti": "13.0.85",
        "cuda_cuxxfilt": "13.0.85",
        "cuda_documentation": "13.0.85",
        "cuda_gdb": "13.0.85",
        "cuda_nvcc": "13.0.88",
        "cuda_nvdisasm": "13.0.85",
        "cuda_nvml_dev": "13.0.87",
        "cuda_nvprune": "13.0.85",
        "cuda_nvrtc": "13.0.88",
        "cuda_nvtx": "13.0.85",
        "cuda_opencl": "13.0.85",
        "cuda_profiler_api": "13.0.85",
        "cuda_sandbox_dev": "13.0.85",
        "cuda_sanitizer_api": "13.0.85",
        "libcublas": "13.0.2.14",
        "libcufft": "12.0.0.61",
        "libcufile": "1.15.1.6",
        "libcurand": "10.4.0.35",
        "libcusolver": "12.0.4.66",
        "libcusparse": "12.6.3.3",
        "libnpp": "13.0.1.2",
        "libnvfatbin": "13.0.85",
        "libnvjitlink": "13.0.88",
        "libnvjpeg": "13.0.1.86",
        "libnvptxcompiler": "13.0.88",
        "libnvvm": "13.0.88",
        "nsight_compute": "2025.3.1.4",
        "nsight_systems": "2025.3.2.474",
    },
    "13.0.0": {
        "cuda_cccl": "13.0.50",
        "cuda_crt": "13.0.48",
        "cuda_ctadvisor": "13.0.39",
        "cuda_cudart": "13.0.48",
        "cuda_culibos": "13.0.39",
        "cuda_cuobjdump": "13.0.39",
        "cuda_cupti": "13.0.48",
        "cuda_cuxxfilt": "13.0.39",
        "cuda_documentation": "13.0.39",
        "cuda_gdb": "13.0.39",
        "cuda_nvcc": "13.0.48",
        "cuda_nvdisasm": "13.0.39",
        "cuda_nvml_dev": "13.0.39",
        "cuda_nvprune": "13.0.39",
        "cuda_nvrtc": "13.0.48",
        "cuda_nvtx": "13.0.39",
        "cuda_opencl": "13.0.39",
        "cuda_profiler_api": "13.0.39",
        "cuda_sandbox_dev": "13.0.39",
        "cuda_sanitizer_api": "13.0.48",
        "libcublas": "13.0.0.19",
        "libcufft": "12.0.0.15",
        "libcufile": "1.15.0.42",
        "libcurand": "10.4.0.35",
        "libcusolver": "12.0.3.29",
        "libcusparse": "12.6.2.49",
        "libnpp": "13.0.0.50",
        "libnvfatbin": "13.0.39",
        "libnvjitlink": "13.0.39",
        "libnvjpeg": "13.0.0.40",
        "libnvptxcompiler": "13.0.48",
        "libnvvm": "13.0.48",
        "nsight_compute": "2025.3.0.19",
        "nsight_systems": "2025.3.2.367",
    },
}

_redist_sha256 = {
    ("13.4.2", "linux-x86_64"): {
        "cccl": "6b7516074f42f80dd3feb9c11318c8e1c5ab56cdd9f18fff4c5ace2e7e0a8209",
        "cuda_crt": "c969e61ded12dbf0cf20ace72867f1622ec0e8ea1e1d305e27761012025f7aaa",
        "cuda_ctadvisor": "9417387e578a452e40fca1a494fa314b1a7beb1c24b0d5ae138aac3db25fe259",
        "cuda_cudart": "0ac5dbc538d04e9983bc493b410cce4b459e1ee9f5f6654b6464ef7b3e14a8b5",
        "cuda_culibos": "241c618719e0613ce73b781c4e84b5eccf04e5baa3bae57de07980edb68a0e55",
        "cuda_cuobjdump": "6c2e30eaacb8038bd3539c40ebc09427f4678a29b0ab03cb13fa48acaad53dd8",
        "cuda_cupti": "d182ce791affb8cc33e68c773d05f74b1719548d7f24e12b73525cae75d9d51e",
        "cuda_cuxxfilt": "97f0a918a5ba7efb3d128219705fc681cb6852d3d04c02f96fe86dc6dd8887dc",
        "cuda_documentation": "4f2814e56ef2ef64c4b57c361dedc74857fe1083aeec2002608ff2e13a32ee6c",
        "cuda_gdb": "7057f3cff0bed6927316114d281d6b8ea8d92c095be601721639062633da5823",
        "cuda_nvcc": "60998f40cc9df5826b2a846e2dcc328133fbc5ef539398ce0a21cf5dcac7193d",
        "cuda_nvdisasm": "d0af2b49c3ba6b4f64f3e284e0229d234aa88beeba8e033a8a4fe5db7c4cc3b6",
        "cuda_nvml_dev": "3ef4df4c820f56a659883b0a0d5c7d2e2086f87e981a455f16498fedcd3bb9ca",
        "cuda_nvprune": "c88065ce79484828da2eb89bd6882d74e74c05cdd2868d15e566fa719593a20e",
        "cuda_nvrtc": "defc747cfa5953b86f4c67414fc349d21149e9d513c096cb89c64b8ec4c0c932",
        "cuda_nvtx": "d767ac8b8bb40f5d58602ce900e8bf2fe073c1ebb4a7d405ff67674009fa83ce",
        "cuda_opencl": "568810f278003703fd6a8a211c44e53b3298f3ea9cf4a4e9320f868cf39ebdf5",
        "cuda_profiler_api": "9d405e9b0fd9a5c29e680d6f6750b9ca79b7df91e253d4dffea3495057a75f08",
        "cuda_sandbox_dev": "22cf4dbd99f866c2a2f005e2b8dcf02374b0947668944013a22dd74abe581db7",
        "cuda_sanitizer_api": "bf5303fe49d8ab871876213a7a2cf9ebe844406a293dbd05cd327f52c976a726",
        "cuda_tileiras": "4b5f41dc0c99f2cb4dd20090c5a20a7756a6cfbf07c8dd21e960edec2e6ee3be",
        "libcublas": "bd6ffcce561672da6abb928214a6694f392741e7d1e2d7dfde0da4bd651706b6",
        "libcufft": "f7f8ac2cc67714989a3c8140cda39b1b7ed7d462a491e1ad3f53adb777f5070f",
        "libcufile": "8a79272aa67dd952107384a7d0d6f6466c319419ddca156bcfe15d186a23b293",
        "libcuobjclient": "0357af73020977509293a0e19d5ac0b777c834180c7eabe0320136a6c398cc8c",
        "libcurand": "6f725f9187dc5f675308b830f786c163f5b1b499d86986f94fb60aa701c13c0b",
        "libcusolver": "dd89888e75628ada3fece05eb642d8e492667fdf3714c4659104c9636863f6ec",
        "libcusparse": "1c1fe7f04d74878e1cabc6d0161882caac766c2872e469743a1993366572640b",
        "libnpp": "6e219a5472d28d7e038e88c2a5d1ab18f936f3a13cc8dd4c62f08c0e6233780a",
        "libnvfatbin": "6a0658b50662dabaaf45e55dc2938493367767191c0264b0ad1437a7d39e2b6c",
        "libnvjitlink": "e24557473e5e2e1dc591209558523deaca48b32123fe2b822f994b8e691c8ae3",
        "libnvjpeg": "ea46688875d58579f1bac24fa3b2525413843cb7d2e031dffb3d8f89fafd8e5b",
        "libnvptxcompiler": "6b40eb5833c745568f575633381e1fec369f6fa1313b3efe3dd7783f353819cd",
        "libnvvm": "0e619cf3d5b27f7c812665599ca9761fc296e56129b24a85d822a5d8a1a3bd75",
        "nsight_compute": "a0039be47cfe551f89d82087256080a9f33c6257d99a72c1164a87466ab072aa",
        "nsight_systems": "af8daa081e7333e3fb4a7fc3505e379593f05a8014a703f268560cec22338aca",
    },
    ("13.4.2", "linux-sbsa"): {
        "cccl": "e36cc409c7ef4c3da18f0dd7f301b0df826121924cf817a7ff2ae508c944c6a1",
        "cuda_crt": "0358db52257885611664240e030e45528f052aa1360c886f55dbaf2b2d61f87d",
        "cuda_ctadvisor": "cd4009a037ca97e9fd507533e6709763ba9ce778ad00748d26fc39cb2c272633",
        "cuda_cudart": "47e65e60d0f7cf832bff7992bd7a87ba4888195c31210392b5f23c607fe6c2a8",
        "cuda_culibos": "f0a638aed9f073938103f6d3907c811e425fd6703324778e7959f3d9e26fab89",
        "cuda_cuobjdump": "7f04e612ff62539aff20b84369283da3c9f9e618fd5114bddd46ba90ca6e61ab",
        "cuda_cupti": "2cdf083aca9002cf4edacfaae3fee62f21c1f2408c457df81c99b651f119f78f",
        "cuda_cuxxfilt": "559e023494e58add6cf72dff0baa444f0241dfa2f18096f22ecc7102515c5db7",
        "cuda_documentation": "c5dff4fc54d2f9a33d39f9b9d9a2a5a947c47a75c52b1ca5c153a491acd8b7cb",
        "cuda_gdb": "5a0fac55b933dd16630d81c9b9491f4f0a88894dbcddf1efe304797df9d0d20c",
        "cuda_nvcc": "8aebd451afb3984bc0019e803ae8a01a3837b7c69f36db779a7ce77e70831f5f",
        "cuda_nvdisasm": "7959183e0ac67c6089fddc9e5e6c0104f68c7ed66d3d9707b5816ac800d5ea1c",
        "cuda_nvml_dev": "0aff9a7e8f45c4adc2781cf83ed213899a8000158b32ab400106273db3ffa4fc",
        "cuda_nvprune": "0b27d76a16f8e8971c9236616e2fa76b455c0eca737079e26954a9dc80c5a23f",
        "cuda_nvrtc": "8acb2d675715488782aa1f4cb80cc8c77be01def1142fe90d8b5ed1b0b8786a6",
        "cuda_nvtx": "e30e800bdd96d389284fb036a58c9c21a32a5c7060d98db457efded46e43e0ab",
        "cuda_profiler_api": "18f6e7917b9bd6dc93cdd560bcab5c253854e56fb18e26021c5b55f4fa00e385",
        "cuda_sandbox_dev": "f90cb2c5fb6bb685b443b9dbec0c17c615d01941543e3d2383d873aeefb56379",
        "cuda_sanitizer_api": "b422bd263ec671fd3217f8329fa81423befe64e81332773af1a52df7819f63d7",
        "cuda_tileiras": "3c88705c0d4f3fe2bd11d81acfb14f3cc43d6ee79d42767f9a244ba40e866027",
        "libcublas": "34678808ea03c6fa57e62a3c8081dfa2e673da4c3838d1a6bef680a4ce22c88c",
        "libcufft": "c62ea864ae7777e095463d10130d99e6d34995b996cda5f3d013c57bead7a574",
        "libcufile": "90dc3af110fef1c2b81083be357875f9aafdb3f0ebcd5b95dd1da8171ddf54ad",
        "libcuobjclient": "e5645f18c7d7ee065e2d6dbf87dc2c7adef976c8f79c582afd5a8554c1f495e3",
        "libcurand": "2968e2d86dce64896ee3c2ac86c9e0f7decec4a0f157c8d73e3d0f31582e9e0c",
        "libcusolver": "8217d8129f46313d95d6d04acff38f625ddc03f5f377e7d1029b18a3fc37fd59",
        "libcusparse": "dfc3c94bfd0f6b81503d860bd2299cf0a17e0e9819f376c88994f5e2393db074",
        "libnpp": "64deb4d377a3a257bacfbb1aa0141461dcaade53c72ed21eb0b9b412ac7568d5",
        "libnvfatbin": "928c0151ae9c586095788adffc57cc1670797ecdb38d9eeb796c927a60e13e09",
        "libnvjitlink": "e253a1f1a1582e2221737391cccf272bf722e44b05be1ed58ebfaefe6dd79315",
        "libnvjpeg": "077518f58ff9d619b8ac679448d74bdf7be9e3619f9f688c9c6060ed8bc6c13e",
        "libnvptxcompiler": "e19aa8b63d6e6a90eea08e9801e7f0aef0c48bd81377b3e43c604ee84937f4fe",
        "libnvvm": "483085a4f52d272ea2c5a6cb4727b24efc2cecab4c4df99e80dfc6548e5b7929",
        "nsight_compute": "78b4913e91f3542aafd7f91ad3ae2b56bd00c81bf9c0eab130472dae97c4cf7f",
        "nsight_systems": "88f682d10ae874a1ce801ab3dbea9b3d3e49d87b1bfe54c5620e81a192164c33",
    },
    ("13.4.1", "linux-x86_64"): {
        "cccl": "7c973e70d8f8d732f801fe2297c9cb5a541f22824fa6ad64ac4f0e183f9c4397",
        "cuda_crt": "0a62d47788ffc1ec9d85c248d61a0941b8f0c47c6eeba9a26e27c01955094d3c",
        "cuda_ctadvisor": "dbe98b712b3bdc1f24171e5d3d91dac3bcb4208134a393ab68b85376db047961",
        "cuda_cudart": "ec3df9f91560db23a064c6b395d4fde17b2893f5bf954c6bd193dd03a44de522",
        "cuda_culibos": "4fe0ec5e69bb7f46858aaa7c94de68b34de004dac91e88fb4e5217f3866b440a",
        "cuda_cuobjdump": "97375baa5456aba6fd55385d7303acf887bfda0597d8e88c6b5c0db43fb7ee1e",
        "cuda_cupti": "1e449e94b4201d5fca5499040d1c69c33e938e5151ab151375aeee5ba5679a61",
        "cuda_cuxxfilt": "38949b20b4fdbc327a4540370c962c71479f556f70582c17a578225a9b28d1bc",
        "cuda_documentation": "0e40d7b7e3fb4fd7e34c17b8fc99bb4a69621c41dca9972a324151d73caff5c0",
        "cuda_gdb": "39df9b20ab6b6497bc67212577f4947f51e1e31a79516248b1563cd01de926ea",
        "cuda_nvcc": "0c08d1df80b5d0bd081778d392446ab50a6a54b047c0136b39c8dbfdf2cfed3f",
        "cuda_nvdisasm": "622619236e0965fdb7a4407d5899afd1560c6f26e9d06a16cdeb2fe58af2e1f8",
        "cuda_nvml_dev": "20cdc2af7ceefed099c287fe8654a9e9092aabe2ac7c443195aede62a23446a1",
        "cuda_nvprune": "83c404dcdd859bb51f41da419ef4b0cacec3b2d0d534d27bf25c8cb78dba8617",
        "cuda_nvrtc": "fe5de48fa0eb8aaf3f72cb2a86f913c727bf684f9d59072d359285dde32de783",
        "cuda_nvtx": "66569def5423d3a9fd5b48ddd7621c345d26d2a2fe162b27162e8df4b4f036ec",
        "cuda_opencl": "c88bc1f7cb698a68965baa5828be842466cae0924df9cf9b4fde45f6cfce65e3",
        "cuda_profiler_api": "2af05b9bc91b3fb372c686a8ebd00c8f8099d7084e8c673092d3e4f83db873b2",
        "cuda_sandbox_dev": "419c53ec522becc791b972c2991fb1957e074e5592c86876f1d8343bed8d0c35",
        "cuda_sanitizer_api": "443465d4dcb77f45a2eb2c9adf2d1e0d7b4d0966ce84acf6d89b4c555bd55f5b",
        "cuda_tileiras": "50c80f63663d9ba06d1323cef9195397706db23b8e1083f54e218e93071fa673",
        "libcublas": "cc38b57206f5fbfe1f7f510bffde3059c525c0119ff3af8e40a6f90f147c01c3",
        "libcufft": "8c55942458475fb06f0b8592d3080a0cf3d488aa25273771f4dbb674771c14fd",
        "libcufile": "2a595bc0e8e5d5d9b6b468dce508e8ce7e85056425b4e92cb0d060243a3cbd66",
        "libcuobjclient": "721dddf4cd07ab5826a9fa3767736d1087038d73977fbb05b2002963002d2656",
        "libcurand": "f08512d67cf25de22026638127a1635280e594b03a92f0592d33acfacad4c7fc",
        "libcusolver": "436a5a9acd2152a51ca92322f06d9761eb62bb3bf7b93310ee1a59096bea346a",
        "libcusparse": "a6b0e29003dac4aec7507dcfc100383cad53c77164e9cafb0dac7ae42ba9b2bd",
        "libnpp": "94deca82955341613a6f796ccfa8057cf9dc4162203b7c84471407768f655832",
        "libnvfatbin": "83774b25cd54caefae9e9e1e9d7007d18589ee81a11565dc7cafcd12c6114dba",
        "libnvjitlink": "564b6f0c17b119e3f37930aec8d30a2373f39cad3ac1d4c4cae57976734c8c25",
        "libnvjpeg": "4118c80899d3cacf653b4d6b6ca38eb52ec155102bf45decfc4c720f8de65a39",
        "libnvptxcompiler": "a2a48ace110c24515c3862a87f3bc22d2427e06085442c66e3d826d49e7c5d4c",
        "libnvvm": "8966b24692ef664b77a3d3411a0c82b4960a2d6a179e0281dac0752c5c1518c7",
        "nsight_compute": "0565d6d6c2e8425f17245be0a490dd2937443d3410c756667f1e554b6bcd79f6",
        "nsight_systems": "d4581745d8453e23ae940c5cd46a6112823f1a12a5655f6d2f6cf830cb7a9a33",
    },
    ("13.4.1", "linux-sbsa"): {
        "cccl": "36fe2aa9e58a6c924c609e41b466d4ec5c7f66db2f171a7b0ecdd8482274213e",
        "cuda_crt": "157f1a3ee38d1bd690c7461b5db4981414e39025dcc8a0c7dd2076cc48887ff1",
        "cuda_ctadvisor": "e02782527e59ab8dcbb5fbb1dcb7611f61cc1c939dd74c1c0434f43c5e98c5e6",
        "cuda_cudart": "da5ded04df3c0714c26e4c2167cd5ce56f85e7216ffde753ded9f363818aa659",
        "cuda_culibos": "f1a38010ba49088e3177ea4ac0de311732039e10b690425cf8d9431a1638e271",
        "cuda_cuobjdump": "21974630c974aabe9573c4f091d39acaef52f8e0cfd6ed599e56883fe2e0d879",
        "cuda_cupti": "ad6d9a16d83670ca328b6a30fb3f3b2125039d715cf494109ae88a8d7f77018d",
        "cuda_cuxxfilt": "7df3c67dbea9c266b436fa3b892b23539fcaf63ab9c8e7b945c3f8e24be4f507",
        "cuda_documentation": "c6afefe31b8d65ab3eb72b979e05f3cfa98dc29838ed5862cfd41369a3f363c5",
        "cuda_gdb": "8c9ab9056bdb744550b5e9473b2d5d0161d5ce8ac74a7554f2a4f4a8708213b1",
        "cuda_nvcc": "8b98a77f0a4b34bf4eee30154ceb3dc9d4099129f886ed42d7d49c2c969514bc",
        "cuda_nvdisasm": "0b50c279dadd8abdaeae1f98d0ceaf3c3bb2ef4a9e314c287468ab828d35b423",
        "cuda_nvml_dev": "40ab275ff8a339614dc06f8b2b2649c4daec13815174e293fe116b3efcae8edc",
        "cuda_nvprune": "f604e755328a1eeee90579ea364058d46edace6ba5685e5159fefce404ca614a",
        "cuda_nvrtc": "f20e869d3524c7871bea7bab969bfe13084373352efd165216b0bdc771777b9b",
        "cuda_nvtx": "f837ae94e9a24de805b45610340c3dbaf2058c874a2e201dd8b63712d32944c4",
        "cuda_profiler_api": "25ad94ac231cd588ba0c82afa77e687910439f619b97b311176dcc2f32a99ee0",
        "cuda_sandbox_dev": "e531b0922a304e8690357ad764e4da371eeb759112da3979ba1f3b2bf01a9fa5",
        "cuda_sanitizer_api": "275928dee0c2c61316a61faeb7a2930de60a986e005b7d1c25e861a4ecb9fd13",
        "cuda_tileiras": "60f86b368c4fa6cfc4c0f8121258242ddc8a4316d789916f943b2e5b444572dd",
        "libcublas": "30cc7ed94280b0a3e1e4baf0a3ceb9115fd694b39ccdd73dd1a9f0f82aebf4bc",
        "libcufft": "e47734b608f267a5a9d892d12eede9c48c69a47960e859ca23268fc9a86e756e",
        "libcufile": "66a7d2628dc7f911f290c4640dff13f8ffce9b933fef1e95f3b9618863fe199e",
        "libcuobjclient": "440595a82af6cc4f33c4266525d0a0e0211d8c192ee63fdb96f24e7b4c652123",
        "libcurand": "8f7fade9f74a2b83b674d4f967f49f884ac0d81c9e6b32c472b048653acf00c8",
        "libcusolver": "5069d84709c8b6d2f18ce259beedb3f45633a53ff4c0a5b3f50c99023e69aac3",
        "libcusparse": "c74712ed655b2646369983c0a7a244e8000ef4248804a1e4407556353ca2f963",
        "libnpp": "ed2fe3afa54425909db8e24d6171c2e059990e5575071f18f199251147d4bb9e",
        "libnvfatbin": "7c357a4bf4ec67ed76e26957b5fec3ed8908191f4acedd3bdf323b66a093e190",
        "libnvjitlink": "7df6c86848d6c91e7dab374016d8060d18a6f1be65b11639c73eec3f030c82e2",
        "libnvjpeg": "1a995eb33167affd3ef998f619892e94c6c60db07cd91c9c0b8ae7d924d51b53",
        "libnvptxcompiler": "398f1bfd0e0d904b68b74d99878ff3a2561061ec370777eca491d22a1cb401e7",
        "libnvvm": "2f7804334b784f75ddd7f47bb4827e82c1e19c7d2123936178e4c5ec85e16940",
        "nsight_compute": "4ac41519b45f29a4433440fab02f1ecaf0fdc9d807ed9ed995446d815172409c",
        "nsight_systems": "3a6c86755618d2fcc7ef1ff4e2e4df7e06a7a7e1855b7f171b6c88bbec9a3476",
    },
    ("13.3.1", "linux-x86_64"): {
        "cccl": "26957cede74f9341174ecaf0372f3f886e7c46ceccb98d6dc775fe2b68d19268",
        "cuda_crt": "1251aa9d668c607a103489cd2250773701e83a313e355578044622cf36713a9d",
        "cuda_ctadvisor": "b8019e542f109a5b9ac4df969a15c6cb3372b2eafdcb0f31bacf4c7c183d065b",
        "cuda_cudart": "1e59c4888267d27ba1a9bd0f3669a6439db1334a96e754cd9013c7c73e18dc9d",
        "cuda_culibos": "db36b1381bb3105f2f13591393131d93f501958ebd44e9d0d52234cbbaf8cbd0",
        "cuda_cuobjdump": "2f3cd496b9183ca2de9e17dbcd7f992eac3cd4475052b151605d9e8445736b94",
        "cuda_cupti": "5f9df946729a39830ebee4f3467cd28b5bf05740bf753fb780706e66531cc53e",
        "cuda_cuxxfilt": "3f15ed0e6b9673d30c4085e7d3819d1e4c17b09056ba5e8aa8eda351c27f5849",
        "cuda_documentation": "69081896448a80b10be97481ec16763676086dee41b3a83a68e0b42ddd58ca36",
        "cuda_gdb": "122a4f1612670182a8ccb72b1d29936a1dda956bdc60ce8a6e9a2998fea9aa8a",
        "cuda_nvcc": "2ff9f9954060794a1c5134a933ccb45bec723d866b2629dadfe4a1a313f21068",
        "cuda_nvdisasm": "38b2eca90c0ffa2ce815bd392077f68b7fe94992ea0ec0f8e85df30ca01fc4e9",
        "cuda_nvml_dev": "b62508923dadc0ac79fb1846eeb444296813cb077964e0c8348ba051bc0160aa",
        "cuda_nvprune": "b6332053b5101260f08e048664414e09fbb4910238c0087a65d532b95ae9b35d",
        "cuda_nvrtc": "9e8f78278215babd1236b137252424ca7912c185bd093201f5d97f7dd763b74a",
        "cuda_nvtx": "7c7c2567e35de98b5bf92bef06b97ccc90cd472ca44b9b1558b25812a54df64e",
        "cuda_opencl": "37ff303c2ceb712c54b5ef7198df736fa50c934e318164b01493c4621786e860",
        "cuda_profiler_api": "5aa4df91651f19c2c7c3ac0531cdcd96e18f5227a60efb81b18ca282be719780",
        "cuda_sandbox_dev": "8db6e04caf7c9d395564672f50b39ecee96c05a4bd1ec01381f8850f2bf56e93",
        "cuda_sanitizer_api": "f409be1ba58f44a0a1c826933fa6d557659bfb5b29f4d175979d1cf9c530e3cf",
        "cuda_tileiras": "1b055db199f806c746d53331200ccd8480bfdddd14638ed2911f30ee0cc4447b",
        "libcublas": "1794edb653adf48f5fa02d86bb738ed75888dd355aa39dadb6202d84d554c0dc",
        "libcufft": "b2404952a5d630fbbc13e12d36975ef87a9c05c71c321c2cb5b3820789e47462",
        "libcufile": "5c67df2f09fb5538bf1687e0ad03bbda438f816808049ff4975547b91a6a71a6",
        "libcuobjclient": "6cca4342f260a51f9580225db41f7a8d9d5213f4f04674f640bd5ebe9b8fa4fa",
        "libcurand": "0218e62ab413e435dcd0274ec8e63b62214e6aba8519201061d1597e73caadbb",
        "libcusolver": "20f1ae21fcf56b647456edb12afdf424a75e128beb009c82c92c84984514b87d",
        "libcusparse": "291ed8fe182ef19774363ea8194a760098fd24ffd39dae06145f06b5f237d2e2",
        "libnpp": "66cc9bd04f3ae8ad5052851db8a4031aa843b0fe7d83cabd1ca0780d183df983",
        "libnvfatbin": "f3e933b61a26f7b1f8b053bac4a66193e115b006911e2e493623ca01ec8560d4",
        "libnvjitlink": "f79e25bb1ef2f22f26c09897f6cb8719634f38e7330bd4700a1ea9ec9591eaff",
        "libnvjpeg": "22610703f7bc4e57d9b7b2f39ea7055c7495b603ab8fbf107b6d735a16746d4e",
        "libnvptxcompiler": "f92bb1263276341c6a15870548e8f52426b263066a026d469b027263817b281f",
        "libnvvm": "206b1ab4979c09b5c32f8bf907c42bc9e16cd7454cf6036f524c45a58d060f93",
        "nsight_compute": "6d1e789b66b963b2b1d5380cb22efa9d94e2ba9f9c1324280c53fced7cf3e385",
        "nsight_systems": "27aa88db2adc09a4a8ab9ec689e5dec6e4cfa0c7f77359befc685fde679d7251",
    },
    ("13.3.1", "linux-sbsa"): {
        "cccl": "c0dd608d18ff7014c5fe0d3b2c7d1a6b9b855ec6fcad1f379cc3315610d22635",
        "cuda_crt": "d28e00e9455fac2c2defd6459a2dbcf118d13eb950646074290bc0d29e32a239",
        "cuda_ctadvisor": "cf8e667c58c5193e7d72617b2bdb53f1955f13c1e347792e28739021cb3fb762",
        "cuda_cudart": "0cdd73d11885062daf3aa98ad4d7b8bd84f89b398be11f7054edea9ed31f597d",
        "cuda_culibos": "af8e930c3527b8eeddea755b40d77e505691ca389f3135d04f46718aec3f45cb",
        "cuda_cuobjdump": "dfc2b954b540df857a586353d52744f89568e8ca366ef5f2f8890f83da365813",
        "cuda_cupti": "602ac5c3e3d4d21bf918184a37688eec9e883e7468e511b026c3b1d525c46803",
        "cuda_cuxxfilt": "e68d8dcf348e8c8edcedac949f513138d62fb83cfea0a111c2571c602046ab56",
        "cuda_documentation": "f4b2391cda425b8670a1a92339385c60721d7d7e2aa40fc3bc32e67e944a133a",
        "cuda_gdb": "b61d329fedbe714781113c4e117c83e4c1f392fd868211a2e1c07b2b70989fd1",
        "cuda_nvcc": "87044b338bf1cb062512c4bc790dd24d1c61b043119b5743f583128a954474a8",
        "cuda_nvdisasm": "9e707ad0bd95c5525dca32f542ecb26aa6d0537540a5744339a987f7e6512ade",
        "cuda_nvml_dev": "40d290c2fbabc3b559c8f5083a86adbb331a76e556914b2c46a0f0d11ca51494",
        "cuda_nvprune": "bc530696300a966a04752d555f260178ac333c844a77ceff8f43103fe1cfa198",
        "cuda_nvrtc": "d0502b25799be62a50b743c640e94a1722d20b1ee4ab70d697d71750f04d3b8a",
        "cuda_nvtx": "7c5bad2972e8d8fb701fe3f3241bdfd04ea6c78bfdc2c1eff04e03eb8d11153a",
        "cuda_profiler_api": "527d1c76abe450d110af6404da6db18fd507b8e47af69cb2ed69348925b95fa8",
        "cuda_sandbox_dev": "ab4dcd020a4fe2b7d52532217c5de04a74a7ef173194c80aa0572b0748c899da",
        "cuda_sanitizer_api": "2119f246c71e54bffb7b3dd4d379ea94b37c66e8c0128e457366fcdb5a98f4cf",
        "cuda_tileiras": "98d163bd49de3c06fc179e5534fe4d8d5e1ad65800bf8696f79d2aeccafa039e",
        "libcublas": "f4ebaa0a184cd7518300bdf275ecd440b82d70fa6b6cfe8ecb8f00218ab19ca8",
        "libcufft": "59cab9753d0e025b9bfebda843555b1bbf99d9ea2d4a8eaa87a1185610b068e4",
        "libcufile": "495f32e86abba34a3ab77bf6fe811569a30ec5b049d7167b516535f435b78cb2",
        "libcuobjclient": "eb2d4c8465a80f740efa9cfa6e2e78248bfefb5c64d7041a26291630c0a4ad54",
        "libcurand": "3c2245e848ff8948663646ad7870cc8451b7cf1726758bedff7c123011126e4b",
        "libcusolver": "86c0e83e94d59c578d1d413d5b1e0e981d51bf0e154e0152c96310c884ed7b8c",
        "libcusparse": "6ed4779e4ff2fefc403d307b9595ad8ffae26f8528f1def194ba0acac3ecbbaa",
        "libnpp": "38439720bdbefaf6523ccad667dbd998a108e98858bb6da117b64e9d761c1d0b",
        "libnvfatbin": "d53e2c95f6817bfce9b7665ba29f47b5909aab6f3416c3b106e1ed7a575022c7",
        "libnvjitlink": "6ed3a14646bd53e25ccf03a52586cdd12b07ad48cf81fe79deac49b5d64c2ce6",
        "libnvjpeg": "298f946d674de7e35a13535d2a62c8ed19a083b286de0845c7a90cb300e2a702",
        "libnvptxcompiler": "a8b415c6a3f433811bf959a63d7bc003cd8b9dd56904db26b874d30cb9df3ab2",
        "libnvvm": "4bdb28ca53b714ae48887921f462a913b6806dd847978f8eba40434c85d1016f",
        "nsight_compute": "b6a895f80d4573e6023b3bf5b00c653b3f5085d34f43893b2ffed800a9688fbe",
        "nsight_systems": "ce1c92c40b1929a3261de4d640279030f0856e7deaad2e2cf1b4a2a282538281",
    },
    ("13.3.0", "linux-x86_64"): {
        "cccl": "67746da12f16229ac4ebde78ce7895e42b069d1d3e2ae2d2d25f90bc43679d68",
        "cuda_crt": "4755d36d24c6ef7697a2d3e1dbb23c4562c9c0d97d48390d4cbd8ab32dec5b5f",
        "cuda_ctadvisor": "b8019e542f109a5b9ac4df969a15c6cb3372b2eafdcb0f31bacf4c7c183d065b",
        "cuda_cudart": "1e59c4888267d27ba1a9bd0f3669a6439db1334a96e754cd9013c7c73e18dc9d",
        "cuda_culibos": "db36b1381bb3105f2f13591393131d93f501958ebd44e9d0d52234cbbaf8cbd0",
        "cuda_cuobjdump": "9ac891072c4f9c2079cff8fdc3939ac97c5c5bcdf7cb5cca5a351354c7a8ff21",
        "cuda_cupti": "8ec73c3063039a780a45d136329563a5c15e3a034b1b082196cd8d98add053ba",
        "cuda_cuxxfilt": "3f15ed0e6b9673d30c4085e7d3819d1e4c17b09056ba5e8aa8eda351c27f5849",
        "cuda_documentation": "92c7aba36c7d51ed0e8067c4323e7f8dc480313798dbe0082289c6b2e60e3aaf",
        "cuda_gdb": "4dd9e2f93ff27c19a5536e10d73d8b209efd5cb73f59abca9d04de4c6c837ce3",
        "cuda_nvcc": "93b098bda4a562ebf3541523ce82adc43f106a81dcf28bcbf8f0d8e093d1c66f",
        "cuda_nvdisasm": "95b7f617ea11bb983a7150827a14ff4488cba10f0171fa8ae2e845bd58823456",
        "cuda_nvml_dev": "b62508923dadc0ac79fb1846eeb444296813cb077964e0c8348ba051bc0160aa",
        "cuda_nvprune": "b6332053b5101260f08e048664414e09fbb4910238c0087a65d532b95ae9b35d",
        "cuda_nvrtc": "9e8f78278215babd1236b137252424ca7912c185bd093201f5d97f7dd763b74a",
        "cuda_nvtx": "7c7c2567e35de98b5bf92bef06b97ccc90cd472ca44b9b1558b25812a54df64e",
        "cuda_opencl": "37ff303c2ceb712c54b5ef7198df736fa50c934e318164b01493c4621786e860",
        "cuda_profiler_api": "5aa4df91651f19c2c7c3ac0531cdcd96e18f5227a60efb81b18ca282be719780",
        "cuda_sandbox_dev": "8db6e04caf7c9d395564672f50b39ecee96c05a4bd1ec01381f8850f2bf56e93",
        "cuda_sanitizer_api": "bed47e6b465653a8d4138bce412733131536f1a0e8ab306bb2b0a15f92fc68ff",
        "cuda_tileiras": "1b055db199f806c746d53331200ccd8480bfdddd14638ed2911f30ee0cc4447b",
        "libcublas": "35a898360520d6101ffcaf36c0d04496b54d4fc2afb82f7fce44218c54513808",
        "libcufft": "b2404952a5d630fbbc13e12d36975ef87a9c05c71c321c2cb5b3820789e47462",
        "libcufile": "be4b6376f9e407176f5bc1802c873a79ba629bc2b0b928a7b059471ef0d90081",
        "libcuobjclient": "72a07d05c79bedc8b20a6a41e7ecf9ece63908a6ae946219110a6688db9b82a0",
        "libcurand": "0218e62ab413e435dcd0274ec8e63b62214e6aba8519201061d1597e73caadbb",
        "libcusolver": "100b49bc0b6372fe17c1fea3400dbb4cd12313ad326dea516fa26eb1d20c1a32",
        "libcusparse": "c258aab32bd5c3f19eb9e82be368501b8e24c21d5825f2ab86473008a26ba0c7",
        "libnpp": "12fefdcae4c94a7b977b399b87b2a717ce8a11464a7ed55b8b2518c3261c08b4",
        "libnvfatbin": "f3e933b61a26f7b1f8b053bac4a66193e115b006911e2e493623ca01ec8560d4",
        "libnvjitlink": "f79e25bb1ef2f22f26c09897f6cb8719634f38e7330bd4700a1ea9ec9591eaff",
        "libnvjpeg": "2296fcb2b6fbbe6a9dbeca987568e22ed63ccb793f6638bfe14d40e010f76e6f",
        "libnvptxcompiler": "6c362578a8de750d28ae52efe5b3d2927983584293a9be24d40893e0f6ed73dd",
        "libnvvm": "fc9c1fd5844e44c0e5eeb051378c1b13cf0e3bb3fe4966d5103c38885424f802",
        "nsight_compute": "706dec9b2fcf2cda2bc7af9d6f133ea544e6acb2d5b479e3dbe6ef45254d991c",
        "nsight_systems": "eb6849c6b54b816be08db9e57d9e508334322b099a73fa6f038eff8c82b7336f",
    },
    ("13.3.0", "linux-sbsa"): {
        "cccl": "37e9024c5e24a9e9d1618c4fb7b36e74a0a68fac91d589867676952204ecde5b",
        "cuda_crt": "6f6194918c00b980d8fd2111bf0aa004977760855c6e1528e0653bf4c889fbef",
        "cuda_ctadvisor": "cf8e667c58c5193e7d72617b2bdb53f1955f13c1e347792e28739021cb3fb762",
        "cuda_cudart": "0cdd73d11885062daf3aa98ad4d7b8bd84f89b398be11f7054edea9ed31f597d",
        "cuda_culibos": "af8e930c3527b8eeddea755b40d77e505691ca389f3135d04f46718aec3f45cb",
        "cuda_cuobjdump": "622ec73dea88876a6e344b4c6ba432bdc51b50de633355253d32a5ce539f9067",
        "cuda_cupti": "6a83909fe008f84815b39b257fbfb4f698ac777233930677c0deccbb596b26ef",
        "cuda_cuxxfilt": "e68d8dcf348e8c8edcedac949f513138d62fb83cfea0a111c2571c602046ab56",
        "cuda_documentation": "690ed0a1c678bf53450693b8dfd96495b7bc8d8cc748b4d5ac054f0f8c5a7b00",
        "cuda_gdb": "5ca08ce62a5dc1a2c6810e5ab4caeb52eac91a58cc7077e33ed0ce1cfee486fe",
        "cuda_nvcc": "b5dde44aadd52234af3944ae3b2e74e811ad8e71fb600bcc9dfe6d8540353499",
        "cuda_nvdisasm": "cfca0e327c62b3cc5701ee819558f3133312eb47c16118faa0bfe710f435ccc3",
        "cuda_nvml_dev": "40d290c2fbabc3b559c8f5083a86adbb331a76e556914b2c46a0f0d11ca51494",
        "cuda_nvprune": "bc530696300a966a04752d555f260178ac333c844a77ceff8f43103fe1cfa198",
        "cuda_nvrtc": "d0502b25799be62a50b743c640e94a1722d20b1ee4ab70d697d71750f04d3b8a",
        "cuda_nvtx": "7c5bad2972e8d8fb701fe3f3241bdfd04ea6c78bfdc2c1eff04e03eb8d11153a",
        "cuda_profiler_api": "527d1c76abe450d110af6404da6db18fd507b8e47af69cb2ed69348925b95fa8",
        "cuda_sandbox_dev": "ab4dcd020a4fe2b7d52532217c5de04a74a7ef173194c80aa0572b0748c899da",
        "cuda_sanitizer_api": "0624446464032a03f07a786330986b7d9148526258efedb1684ffe3bfa8e3d0d",
        "cuda_tileiras": "98d163bd49de3c06fc179e5534fe4d8d5e1ad65800bf8696f79d2aeccafa039e",
        "libcublas": "cdcfea21e8a68ce90c87aaf2e424883782dafb4792feb4e6ea903b97e9aeb6a7",
        "libcufft": "59cab9753d0e025b9bfebda843555b1bbf99d9ea2d4a8eaa87a1185610b068e4",
        "libcufile": "197ee55e3882016106c6c3007c71a30f01393ec61a2497f1bad0bd411e2edf1a",
        "libcuobjclient": "b78b3e704303f56dfddc9411a43f40adad3951b301180549fe7d9b7809905efb",
        "libcurand": "3c2245e848ff8948663646ad7870cc8451b7cf1726758bedff7c123011126e4b",
        "libcusolver": "d10bee9fe0f521125617a653ce9c5934dd59eabd8459b628b6a3bf80baa1bc3a",
        "libcusparse": "b23a486db30b80cd692e701e3f5eb77a2b96cb88292b1b588eac05100f82f72b",
        "libnpp": "8be40578e204d8c51bfb3f0d16631fd621bb1e7bded513d7f6e9c840afacaf3f",
        "libnvfatbin": "d53e2c95f6817bfce9b7665ba29f47b5909aab6f3416c3b106e1ed7a575022c7",
        "libnvjitlink": "6ed3a14646bd53e25ccf03a52586cdd12b07ad48cf81fe79deac49b5d64c2ce6",
        "libnvjpeg": "dd4a37f1b7caa9ffd81feb5c2e0d3b17f3f1bcf0b13abd5f44083ccd637376f5",
        "libnvptxcompiler": "3d61e77b3c1317bfc8d6807eee1137b232fdd109d5c7c9b91d0d3e1e05ea38c3",
        "libnvvm": "5f8ca5c9a10c3c9804b045960ee6192281efec4c7d83d5f3245ec2de8612118e",
        "nsight_compute": "bda13a2a34ca046f25879afe58abd344708f9139cb6c01771c4f9b4016f8fe3b",
        "nsight_systems": "9d1e541109a0c97575614947000918f21e05953960833d39e19b88ba7e027254",
    },
    ("13.2.1", "linux-x86_64"): {
        "cuda_cccl": "1801f304d92085a327ab46db58264d7f7f48cce80f5825637c405c3a2410dadd",
        "cuda_crt": "17e731ba749765c2e2e325e3bffecee94226c866cf59f13ba3792aa4f2b1bb31",
        "cuda_ctadvisor": "0307e442d433904bf0ae63b752c0463975a579cd5f5c56adb671261574cf1b4e",
        "cuda_cudart": "9502ab2c7824e5ef3b554d290b9f564c5026994f469b99c72451a53578f386b9",
        "cuda_culibos": "1e6acf1fd637272d4eb1706aa68ed9bffd8768eac91bed2d3b376de19c58fa39",
        "cuda_cuobjdump": "85541582eb4689e3012627913468ab14fda6676ee95e01b0247e5bd6a174dc61",
        "cuda_cupti": "302209ad5e44bfdfdd701d035a70d1f9700cdafe46d31c229d31c2c93b906462",
        "cuda_cuxxfilt": "f5cd88bd46fd8ce1af2d0f5c182a70d0c6a0a65934be87e171bdf1cff4c60e28",
        "cuda_documentation": "af411369227274d213194ee5321f270006fbf31aadab29234461c7caba404d3f",
        "cuda_gdb": "4fe02b41f87d11db6fc48f2b0eb799dcdc55c27b1115d0e97d8f2ab733c0314d",
        "cuda_nvcc": "1dc73b03f1d74081866986ca406f7b5981d14306ccbb03127ba45401f36e1862",
        "cuda_nvdisasm": "4a09184fe49bf9825cc21f0e7fa2133a0eeb75a85b125671ac40acb3fe1150d6",
        "cuda_nvml_dev": "3065e63e8c3f0e287a564c83030c65a5f054a792e7d909f14697d6f573f916c6",
        "cuda_nvprune": "2cd07b61c1456ad2dacd378be5ca44391605d8d1dbe327634c72f6f5a601db62",
        "cuda_nvrtc": "99dec7ff38d8540b0cb7bdc7b3c8b12b87db83f0f1023ad5f1ed8b51b4af1272",
        "cuda_nvtx": "731246c65881fa5bab9b48ee66aa44a8f578cafc40b0e6ed706359d260a306e7",
        "cuda_opencl": "c7a7febcac431426c5cf8e4dfcdeb28d1be05fa2eb6572f2abc821d12b20ad6b",
        "cuda_profiler_api": "20039ac36d2a7f5000bd0e2faf9f52358cad42a01710ffb6acdfac3a5746a3d0",
        "cuda_sandbox_dev": "8f3fe31a79c453df85e40a78d7f89942d52969d6fd772312ca5d1858fc7ad0ad",
        "cuda_sanitizer_api": "a2d2f5de80ff60e6c4b147aa527dc2235dc06504fd5211ab5cd04fd180f49d3d",
        "cuda_tileiras": "59dc5682a5bb2ad0068d1661810910c43d6bff37eca1cd7b27eee86423a58195",
        "libcublas": "eda8001ac6b9a6ad862d054aa9b502ff39684147f1e86d02cc0a58a5ce67f62e",
        "libcufft": "ad001666bce5986cf0244d7795b6ba0164f30a5d4b1b82bbcc5a8d60af05a8b5",
        "libcufile": "f34cf7f5c174a210647e06ac63f708e1b16eedcc30ff1396c4fa7a9da4ab010e",
        "libcuobjclient": "fe6eef6dcf684c5897ce9627d87f741704889027d751fbaf5684fd692e228021",
        "libcurand": "78141da80fa96d9e56ff365e402e27d1873068e5e3e0f528e11c7e1a59cf8bc3",
        "libcusolver": "893b5b81527626e96b1adf7d3c6733d39d6e058b250e414bb9ca36c41a8c7081",
        "libcusparse": "b981186fa16f8187c550331182fd719dd88def0527d461059b5ef58c5788fa9e",
        "libnpp": "d95ae34b4ba3a85e87ae3161876032ca6c7e1fc073b87520a1d8269cc818d5fe",
        "libnvfatbin": "187cc7ed6c3d3408a5ef86418e33097edcf3065abfca49b0fc42fd8255dc5689",
        "libnvjitlink": "75fb264ce48651095972ab3aaaefab0809f69245f859aabbf2113f4c5e01d400",
        "libnvjpeg": "dde259ec09f408b6e75ead30d85fe6033778a5681d0c38b48a58b89ea9310566",
        "libnvptxcompiler": "cff8f57330d2b8fe4d9c1c77924b10a1394a8d4b00a04d8ba9b792a24ccc2821",
        "libnvvm": "9c665ebec40d0dec4df1858d5a0129972b00351dd674e783d30405cf712d925d",
        "nsight_compute": "5174e753d25587488cc8f54f01cb182492db824d19653d76bd506472dc3988a9",
        "nsight_systems": "be1d23614a8336f971ac857484690bd9e28f7459b3058089e0a962f14d106d49",
    },
    ("13.2.1", "linux-sbsa"): {
        "cuda_cccl": "296248ed702ea9e1a5e43c367d7a09a9ce2fda8a8c21101c428ea79eecf1a46c",
        "cuda_crt": "5704c8d2123abdfb34dcd19b1728f8ed10a112865e1685d33091f2f4efffecba",
        "cuda_ctadvisor": "3b7d9182e74dfcb9261e26c087dbe82ae0a5e733024cbfc7f534ec07c0a68099",
        "cuda_cudart": "42caf374e4e7e90ebcbb1470c08a51417c5a941e8c04b745d8be0ade759119fb",
        "cuda_culibos": "4d90195b2a6b7d6a4b36583e8dead5f10fe702c4d76d5d1b78abc074bb2ec893",
        "cuda_cuobjdump": "b0414bc750bd5087fa80020e208a0d72e76bfe0eeb201e3d46721fb4f783bda0",
        "cuda_cupti": "ff209d7c391d41141166b11e2235136c41f80b03b042e31de89a67eac1dd3017",
        "cuda_cuxxfilt": "b438609456370de14d6f1634ef9dd56b42c4e301b549913b2d38b815f94b599a",
        "cuda_documentation": "5b2aabc45afb5d4c284ed4c424b577fe191cdb9e53fa6d18869931aa07e915f6",
        "cuda_gdb": "60528458209c5e4c2fd019d65cbaca12cd86e6484d314363e85597b41c69ba1a",
        "cuda_nvcc": "02ae0459399e8ee851150c5489c0193bb699e4b2e8aed8ba58986e4bca9eb799",
        "cuda_nvdisasm": "0917e7291f41b6a32b5350e5c5e6f80ae8ca873a2504a0e9b2233b74bafe5cae",
        "cuda_nvml_dev": "ab67085252164ca56a5ea829ed99c3c15e1f83de646177dec7aea308a0212b73",
        "cuda_nvprune": "c2b0867c904e3c68fdd2e47e09720c290e95dde84a729e983e35deb0ad385bb2",
        "cuda_nvrtc": "a9f4bd677aa1ea9e11e492694080661ca062d165f1ec54ff7b207fa33353a4f4",
        "cuda_nvtx": "5204874402c29651caed2608d2fdad52bc30f954b0bba74b111cb1d0bac78c85",
        "cuda_profiler_api": "85f4bae4d76b293e34570bab3385d2a9f5194457e4ef4016d1d0d5aaa6ddf008",
        "cuda_sandbox_dev": "8969b4b1f0c1b47c2cd9d1e37ca24bb74185400ed09f61529f2c00302a28081c",
        "cuda_sanitizer_api": "68be35579e0508782b4ebc11a501695f4b4100bda64589a8111b8bb809c22b22",
        "cuda_tileiras": "fac4994a68826c0fb79174200c6e8797b2a685203348a34bd5d3b4d8183be0bb",
        "libcublas": "c4d7e9d8f976aa866c48c5e186db61bf617805dafe97f1c32277162e719d7e03",
        "libcufft": "8a7b6c1087e640bb072d91cb31c0f8bb9b5b3e7460230c1ecda64ceed3c65776",
        "libcufile": "bdba10d562831b419d94e52dbac7beec5e2c29b9e2448cb95284b9daa1d362d5",
        "libcuobjclient": "fbaa4db588dacbfaef0b61b18f561866847f48b08570fd4fd7774913d0e7c15c",
        "libcurand": "694f6e67fe63cef8785ab766ce3d29cbe4ce5f1a822a892ad1a6f4e52b44f0c6",
        "libcusolver": "6657f5d0aea0d343498bed32eb0da21bb58ad625a32acb616089c10ad2a73662",
        "libcusparse": "3e7f0fe76b72e1499334fb33afb47b028539ff1bb5a660b50b659b1c3520c4a7",
        "libnpp": "d5cd3c697e5027047879c6722789954d2ffe1cc1c8c0e8f37b23f03c602c4453",
        "libnvfatbin": "4cff02febea57020b22bcb5412b082ba22e687ed968d12d28b42505719d1f111",
        "libnvjitlink": "d47a48d4662842d3c6bdd06aeb65d6a9c597be5dbfdf9ea6aece20ed90957183",
        "libnvjpeg": "5b796f26ec94c2cafadd9e0ce2fb38896e3c2751da26a28a9a49c47184c64e6c",
        "libnvptxcompiler": "00af94c03b9e941978eb14f8e533224a30c01cd43afbd1db24a730e35843688a",
        "libnvvm": "416208460e96932362bb7d703cb174ce819b4bfac4859bc50f54d4f65aba3ff2",
        "nsight_compute": "292ece9264461681fea702f88c25e33b40830c9027f2c36ae7e8f8a9e10e3060",
        "nsight_systems": "a464b1767d2920448cf7836a08b490a0b2c58f631aa05e9d05cd1d44bc79bf06",
    },
    ("13.2.0", "linux-x86_64"): {
        "cuda_cccl": "56e1bafb29faa87375b0484814870046530b88c0a421909096892f027ec1927b",
        "cuda_crt": "fbc31fed55b7255591f3a19f575ca078827f5e6757d317d009f7ec1e69fcde4b",
        "cuda_ctadvisor": "fdf36a3f7004f376c93c046c5c6eddd32a4a1fcec6116efa9b8199737dca6649",
        "cuda_cudart": "539edc1056e44d319f2112e9971c6415d78d4dde04b3f6ffbd20ec808e718526",
        "cuda_culibos": "dece3cdb7954d276e07eb23bee882a24627f431654cdeeef2bcee2d22669d93c",
        "cuda_cuobjdump": "f0fb475dfc5b08a0e77cdcd05e7ea15402756ad8418898f4e93ada8b19661271",
        "cuda_cupti": "799135f851e633ca9f921fe0265f27c55f8bd2a648b86f74df1f5c6367b300fa",
        "cuda_cuxxfilt": "ddffd73117e125808b9011998668e32d4c2f355f04a9a7c49433ec4a054d836d",
        "cuda_documentation": "29efc3ca37a5f80f692fc5bc34d4feae3e730d45cb7a95fb23cc31ffbd96923d",
        "cuda_gdb": "a797e2c952d4e84cbab50656ab0a15954f706b4e24b79523974aaf81a4be8598",
        "cuda_nvcc": "706b996fefc59dc8d64d317fdf48d0aa84c4ae004eff43009dd918f40c5cc66a",
        "cuda_nvdisasm": "0eff70c711a579efa95e141d6e7476a0c041dfb9976a545afca20b555a9fb4a4",
        "cuda_nvml_dev": "aa6f169825e5f5abe4ef69379a01a12fe85208c7f206eb2a1677a1bcaef00059",
        "cuda_nvprune": "5e7d71f3ee9baa9f0e1b6b72e88fa09e2e63722ed68cc870344f21ddeb28da81",
        "cuda_nvrtc": "5a1897196b0276a82969db61ff4b3cd8d91fcf354f616945ed927f7224485083",
        "cuda_nvtx": "db1adf4e636ec3cd9a7723a6d546ec0bc38293deb02fa0956a253d1a05e27eda",
        "cuda_opencl": "2d939c2edf0edc138b3962b2a92793257d723c25cfbe97dfad5b9ad56e2d5868",
        "cuda_profiler_api": "8cfe5c45cd15e0fae00118fc0887938c0c99de7b33f269e783ddc10f35b17e1a",
        "cuda_sandbox_dev": "f76bc19516cc93f12eec3584f9da2fec4ab46801c39935e8e04637595afc3d2c",
        "cuda_sanitizer_api": "cd283331a133e19dd974f7b472c3f5970289b065bbf69c92924189387eefa34a",
        "cuda_tileiras": "76cbbcc4458b6175878c3a1168521ca9ce36263e7e450ff8a1d1988e5b0bf792",
        "libcublas": "9f3c23d55b098d9159c435db59f228df79493152a778d4d367e7d60470d8c64b",
        "libcufft": "2485f3a7be0493d5218b81b6def79abf38e3696c22a95b969d3b4e562d3211d1",
        "libcufile": "b68ea3eaa34f705d661344ddb9a9d8232abadd6898fce4fc6fcd0337b2195bbb",
        "libcuobjclient": "e86b350fbfe36024ce8df8efbbca9e4007e30f5a07432a112433f821751b3854",
        "libcurand": "a089985ac24fff42b719ab42a015c7df39cd721a3d83bfa4af9249b9fca883dc",
        "libcusolver": "81ce34ee5d0ab2f619c2b5108da0a74d15141c9e900c384568aa84a3618109f2",
        "libcusparse": "ccca88501fe9a432b199f489137f6edd76984fb2aa03108dab07fa475b9aa8bd",
        "libnpp": "096a2159b896a722c60e0415a7609a4ec5d32ff1133ca188fd8351082f47c881",
        "libnvfatbin": "a390025fe4c3f54f3a4b45313acdc30de183e61e6189f5c56d2571b1d7411203",
        "libnvjitlink": "da61b98d12fcba818967a39fdd282f42718477f02765515223678c0abdd0ce25",
        "libnvjpeg": "480dfbbc225c32bd54020e94f638379f875e274932594b651583a91e59aec52b",
        "libnvptxcompiler": "52f5aba45e25c3941c38fcae3c4e8c014771c6d9ad73d6427255f9e154bec68d",
        "libnvvm": "e013fce38130d2337ea695aadc5ddd5dcfb78f9107903d72492b9819539749bb",
        "nsight_compute": "b1b66bb1dde0e8216d6761189ab548ed564964f2e9c1e488be2cffc5fd545661",
        "nsight_systems": "83196a94a79100faa09e70dea5e4ddfcabb88a1824de1eea6e84e7c548de1be7",
    },
    ("13.2.0", "linux-sbsa"): {
        "cuda_cccl": "1587f83b92aef54414cd118723ec1e4c118e14c70ac7779e13caa941f8030faf",
        "cuda_crt": "04f8fd03bc5a99507f5d531cc65452881c8949311bc5cc87bc1fe05a7607fd9e",
        "cuda_ctadvisor": "6c1e2f1841ac2cfc7c9a2cfeb2ca046fbee4e3b9105aa0e96133f50ad38a536d",
        "cuda_cudart": "379363621c59c8d6faeea2f7a527eae91fc7db8cb2121cb42fe7972a48462f67",
        "cuda_culibos": "35244c4d90e5b1aa48fb98d655f6dfa3f9e4f7d0ac220266ebf85c0928a7524b",
        "cuda_cuobjdump": "ee308d1e61e7c753d3c2912e0c49fae7e5c2ef5e6be3c8a2ea705b5c673df923",
        "cuda_cupti": "e8dea1048d38577fce8ad0abdd1e9797cdde0ec2b2dbbdcacc5ba1d53e66c8b7",
        "cuda_cuxxfilt": "0055d0cf0cec1ed616dea72a08e8a471242f59ba8ffdfd3079f6d60932155b68",
        "cuda_documentation": "e5e39ea4385efcdda8266768d74984c6e00fae75784c83a3c47889c244750635",
        "cuda_gdb": "40f18e4242f233145a914b11bc0b954a838e88de5add19cf2f414d2891a795e2",
        "cuda_nvcc": "28d201ffc46627abd919d623d85e721f33c92cf02749e023cd66d6fa0f1206a7",
        "cuda_nvdisasm": "7cd36ae5da16c23737b533de4e65d61cca39ca384d18859f5a49f181381dc269",
        "cuda_nvml_dev": "8f773f39e38e50f8102eeecd9dabbf958ecca6733ff8b34b21e42207c8f690a2",
        "cuda_nvprune": "dfcbd98dc57c921616ed1fa56b21d4ac8e934a27c1ebb29fd462b29483b3a4e8",
        "cuda_nvrtc": "fae41bccac873951144119e94ab2ebd50d188d382129110eecb382c8fdefbabf",
        "cuda_nvtx": "1cef2a7c82abdd6bc0148a8c5064f424146b9d842219f0a3d462563ea51c68cf",
        "cuda_profiler_api": "6cc179f6cc49eb48c944e41d630168c0c9a6ffba8c9bc7612c0d3172e8256b61",
        "cuda_sandbox_dev": "fe11ae9e167defe9a952665eb4a6e87d297dda3155c8701d747dbb4f2ac10898",
        "cuda_sanitizer_api": "612280e260d8d1e7846c1990dd16080f8d7247cc629434483ac2f4c086f95c12",
        "cuda_tileiras": "465576e0b49f1e940af28686e295c043f11fb26c2b40bb0f15f8b2e2e4486924",
        "libcublas": "edadce2ec8d997ffb08f5a1c4ee6b1d14a2c883f2aa11e1d3208b4f077d9225f",
        "libcufft": "ce7781d9b1f9c35f9ba4aba190e696c6b1f55d5f752505b6ada53d0508954924",
        "libcufile": "8166196c494dfbc7e078afa2b3d6c02d82e58ea4e3ce2719339dd6225d7e5a72",
        "libcuobjclient": "bab66b1e6a717c088f1e9213b833a8be7bf53a4d95a85482ba1c0cc004bf9680",
        "libcurand": "4808a52a0fe82391b90391e853d7b6e532af91bd01f78822869a17ad9d72e9f8",
        "libcusolver": "9e8a46246ce5b194a4ad67bfe83f39ed1831863360cdd9c5ef2a4182ba8b4640",
        "libcusparse": "8101fb23683820618a84ea90332723ff536a6d6fa6341b953f09066348cdb29e",
        "libnpp": "8bf5267876ec5d65aa9ecc1c5401c9533e56b6a2dd265d6e2955c8d222b7bc11",
        "libnvfatbin": "7acd39d2efc626ab9a3669957015bb1e66dc2559a8bb6cd226991ea06cfc6a65",
        "libnvjitlink": "505bc52ad0596d1486e8d44a260b2db5f02fbe257de4a108ab006d6851084af2",
        "libnvjpeg": "5de450887cd2c8d7a5d5246bf20e47c742e6d8d7ab689b4d580964cb4fc5726e",
        "libnvptxcompiler": "711c065859baf208928eee281c5df83c945baedb35a28a179e25bedd4490d2fd",
        "libnvvm": "366da4383992b8d13df63ffecd3a8315815955f50da0c0288ca5123212f67e02",
        "nsight_compute": "25420c7f12640464cdb47eb408b17263d562f28027b89e4ceec6f405d7606d8c",
        "nsight_systems": "0ea6098fd201eecae071461dda7a4f5358de383109fdaa9ebb5221b06af550c9",
    },
    ("13.1.2", "linux-x86_64"): {
        "cuda_cccl": "b0fff2704e59d4e6f6f4b7b5b64f96a7bf86760a5696fd6cb6936f8f9cd92d4c",
        "cuda_crt": "e2861bbc6400815be6689cdc84afddfedc51103189888c8e51a2e9543e55a5b3",
        "cuda_ctadvisor": "08d9c50c046bb5e71b21951c7f8032003d7997040d9e8adc6a3a5cb172b6f3fb",
        "cuda_cudart": "b626f4790f46bc9324a1047f2fbcc9a42bc4a722b053056e61cc00da54ad6f32",
        "cuda_culibos": "ae2d7c90a9ba6c0606357a59edc8a5d5f048d1ec616094a49a78792a47102b2d",
        "cuda_cuobjdump": "ead244f805ce4616bcc9ecb5b6d993926522b825cfc1dcfff0b1113b6ac656d9",
        "cuda_cupti": "c712f0181a63484d843897e39ced6bb32167e79c96181a3ca3fd33626b6a6b11",
        "cuda_cuxxfilt": "eee0b9426573734c4c4ed38fb186fc10b9df26462d5fc878d0b22f4418400c96",
        "cuda_documentation": "e707cbb23c5af503d2adcdfbe82880e45a3b773807126b3871bce36feaa83e24",
        "cuda_gdb": "bc514f7fae45a91c3d1750bd1e353d237fa4f140a1ebc209c9e3da6d68197248",
        "cuda_nvcc": "858a74e6caa36fc9b4fa1ec5e8d38f568ab8046ef93dca9ba8b3f01dee09f30d",
        "cuda_nvdisasm": "9233ea5446f2ee1220b4ba140d79f7eb8208c7d9d30fab588f7d73a1ffab45ef",
        "cuda_nvml_dev": "88fe69c3b2e73d414eea2101813ae5819b0f7c9a1c5e4e98fb44e1ef88748c7d",
        "cuda_nvprune": "c7149dec758408511950df3a60a7a3831a589fbc27f268b5c46fc219eca0ab31",
        "cuda_nvrtc": "86077f16674ccea3e621ade9678887a37aca8f7500091aee4cabb1915e0c527b",
        "cuda_nvtx": "364b3e77f2c0fa349611585aa8e148942501d924657a6afa05d0bcc4d2f8dc58",
        "cuda_opencl": "e0b8ec9c209035aca8ffe878b92a4b5abf74f093045870fc298440915a98adc5",
        "cuda_profiler_api": "161eeee80142ea174a79fc4a79490f559933a2346095a16004b642b8b1199881",
        "cuda_sandbox_dev": "334c2ba0bca537690e313ea9af55377bef8862f9b5abfbc8b3c64fb48e87a8ed",
        "cuda_sanitizer_api": "b9637777a31cd0f0ffe1e965523e8b0d382019b8496855fd688c886988583cf4",
        "cuda_tileiras": "e3f427f96492956527614c1283760463f7c02319d3e44c4b062fca17429d5951",
        "libcublas": "fd2747cbe678120a5beeb5b2a3a9cb07c1b5b9a820a0f6869ea46e53d03b1af2",
        "libcufft": "336732ded69b9f7f5cdca3e7e942732f1446933f2dccaf563c84b5caf058ad75",
        "libcufile": "f03d7d54aca5b94c679e6d6d078f3804e7115b77780981f73aa66fb208707084",
        "libcuobjclient": "aba19ffc2425b9981020d182f27093a52d150274482645621eefa029f276ef7c",
        "libcurand": "e15c2a59c29a0f3eb2b33c34c06cc1e1abba5b1b9ccf5e34c43d9787e84498dc",
        "libcusolver": "6c2ebd7c8d47bd732988c457f645f3e910a7e44883bcc4220cb0ae4ab2197c42",
        "libcusparse": "ad050ba0a2c43d7ad5e21b500459d9c7efa05d10ca870c0cc3413107ac4a8e73",
        "libnpp": "9c8471e8c12071ca46966301bfff7bf913d8a9c43b33c38384e477fb5f927989",
        "libnvfatbin": "208ddde872520aaf9fe388cff6a92ece1de7c033a9fdd573dbbf9829829bfb51",
        "libnvjitlink": "c1634fd16cd4a011a57c1d07f9cbfb3bc9b9e9259d97f084a316005f30fd0f2e",
        "libnvjpeg": "3cab9b53be22df1f107f8c0d5fc26c76b7d3dd74abee1b2390be81a3a9454065",
        "libnvptxcompiler": "4cf5b5070d0d601224175122c824c6afde4232c5d14e36ecb5063f0a23a330b8",
        "libnvvm": "9038a2bf1237d9decdf99d90c4b43639536c9dbe4b3a40d1e6add5413a02096f",
        "nsight_compute": "5d41301bdfa2bfb958e068f7cfd5de5a465e50aca6903a24ca84c70dd676622c",
        "nsight_systems": "76113b3f75ba620d11242a5b720c9eddd168be41ce879a5fb9d4f198181e19a4",
    },
    ("13.1.2", "linux-sbsa"): {
        "cuda_cccl": "c636c7b427090ff8c5059d2f977506120921c3c750ebf2e90c464b04629a6585",
        "cuda_crt": "520621d632fc99371d21c042dd4c1f43cd5570b57602f2783c93b4f8cb48a0e8",
        "cuda_ctadvisor": "9b11db1e5fcca2431f49a6304b9af452add35185ef9864ba8d51d90246fe93af",
        "cuda_cudart": "b0f50edb6bd7a4a1b6c642167cbb1aab4765dbf94a96f98e48e1ae53243c6011",
        "cuda_culibos": "55ac9994211b290c2013dc7add3c93fa8d4df42a86eed3dd015f182e5f1895bc",
        "cuda_cuobjdump": "65677a220d5ef07c9ddd6c746ef98a2617fbd58eb0e3d045d8d9cd76ee556cce",
        "cuda_cupti": "4d81812c493880b8cff8cb38ac858f5b3769ebec3a94f65148f1936e8282913c",
        "cuda_cuxxfilt": "9240df5956d25f86a2626b45e36e85ecc92cc8c2ed91d4055dcc85c3f7ee36a4",
        "cuda_documentation": "684c94cbd8361c277642b5be5cfd5c1881737b2e0edccece1ec89d11ce8446ed",
        "cuda_gdb": "d00656f12034fc5ed7ceb93d61a6ed6a01fa7118ae65d0a28495f529f9674aaa",
        "cuda_nvcc": "746ffb5d35ebeb13a633f772a435bcb8a1b3b06da9c6aec5f5e709f5aad0e476",
        "cuda_nvdisasm": "743bbc95b6ffcd1997a98013b86400b3aa37da5192653e407ed86d52772eeb57",
        "cuda_nvml_dev": "9e27291f5a70dbb03c102a75c94423b4748e2d05c54134a61ab638d41570d8b7",
        "cuda_nvprune": "a1113c8c70ca66ce10fa15c3794ae4bb3e139a2cffcc5d0223241497b851f70d",
        "cuda_nvrtc": "77ea897622931bbbe5761161454e1eab2cb82f9a8fc1386999415b71e8ff7bed",
        "cuda_nvtx": "2f326478007d636da7e2202db3e3d56b34f510afa7559a896bfe000692e4caa2",
        "cuda_profiler_api": "6eba240b9870496c42b471caa2094ad0666701718994e24255421f9ece084f5c",
        "cuda_sandbox_dev": "c811a538ea9f87dbc6ae4efd0f3e3e1b753e98231bb4dc0387fed152c479949d",
        "cuda_sanitizer_api": "1dc68ccb146032bcdc9d932569c865d68e3966ecf136940ca38fd7d5abfda4ac",
        "cuda_tileiras": "94704a1cc2609d471ac1c157e43cc9d89cc437de3b85ec3b2df45199cf66d1f9",
        "libcublas": "450bb08a97528a553a89291420cc41dba29917e3820dd9440e18e455a663908c",
        "libcufft": "66302c6927af275515c5bd68275250f7c6e47521938c4d77318c7cba1f8715c6",
        "libcufile": "24b83a4002ea78b46b17e5a0205ef70f64ec488baa0fd5fd69c08d81914146e4",
        "libcuobjclient": "bd88f9e3ce8499d94faf444c176fd6d9f461337952a7e9b0ccceba0b77fd4a3e",
        "libcurand": "9df719aebb91bf203c7a1b34f5f4b4406f4347b8be9c3cc7c675fe577441d59d",
        "libcusolver": "9023fcaef2e7e370b6f94a959fee2c3340d73e4a4d38178061a63f064fd9be15",
        "libcusparse": "84e07ed1b3a7399ff5d6db0cf9da91e2d6917717c75160ea4d2d3f2f6bb03444",
        "libnpp": "3ac14047b98627af77fd7900a4b226939f575017e78bf826e2a63861132206d5",
        "libnvfatbin": "0855002a82341e7f69d4306795a6349f08b77ae8382a9f0e5761edcd6d742991",
        "libnvjitlink": "fc34407df1deb6a0c0a2c218788d32a95becad23a72de0bfab12d35d0a0d200c",
        "libnvjpeg": "464f3b0426b64a1f6fbe381f91f1dd9b65527c07fc3f388f4ca584534ab5e782",
        "libnvptxcompiler": "474ab63683458df2bb8beb24d0932e7a3fcb8d7b5b74c77602a94b85c9cbde5b",
        "libnvvm": "ab0aea2c0fa7b283d127128480f007ab725090b1307d45b11b5bc3ee3f339ff8",
        "nsight_compute": "1cdcff91da6f1914cad687db4dff5abab7a69c12b7dea60224268e155408c4a3",
        "nsight_systems": "8f8bb4a9d599dfdc2bab57381d049ac885147fc88eca08c2e920c1edc5416bef",
    },
    ("13.1.1", "linux-x86_64"): {
        "cuda_cccl": "b0fff2704e59d4e6f6f4b7b5b64f96a7bf86760a5696fd6cb6936f8f9cd92d4c",
        "cuda_crt": "e2861bbc6400815be6689cdc84afddfedc51103189888c8e51a2e9543e55a5b3",
        "cuda_ctadvisor": "08d9c50c046bb5e71b21951c7f8032003d7997040d9e8adc6a3a5cb172b6f3fb",
        "cuda_cudart": "b626f4790f46bc9324a1047f2fbcc9a42bc4a722b053056e61cc00da54ad6f32",
        "cuda_culibos": "ae2d7c90a9ba6c0606357a59edc8a5d5f048d1ec616094a49a78792a47102b2d",
        "cuda_cuobjdump": "ead244f805ce4616bcc9ecb5b6d993926522b825cfc1dcfff0b1113b6ac656d9",
        "cuda_cupti": "c712f0181a63484d843897e39ced6bb32167e79c96181a3ca3fd33626b6a6b11",
        "cuda_cuxxfilt": "eee0b9426573734c4c4ed38fb186fc10b9df26462d5fc878d0b22f4418400c96",
        "cuda_documentation": "e707cbb23c5af503d2adcdfbe82880e45a3b773807126b3871bce36feaa83e24",
        "cuda_gdb": "bc514f7fae45a91c3d1750bd1e353d237fa4f140a1ebc209c9e3da6d68197248",
        "cuda_nvcc": "858a74e6caa36fc9b4fa1ec5e8d38f568ab8046ef93dca9ba8b3f01dee09f30d",
        "cuda_nvdisasm": "9233ea5446f2ee1220b4ba140d79f7eb8208c7d9d30fab588f7d73a1ffab45ef",
        "cuda_nvml_dev": "88fe69c3b2e73d414eea2101813ae5819b0f7c9a1c5e4e98fb44e1ef88748c7d",
        "cuda_nvprune": "c7149dec758408511950df3a60a7a3831a589fbc27f268b5c46fc219eca0ab31",
        "cuda_nvrtc": "86077f16674ccea3e621ade9678887a37aca8f7500091aee4cabb1915e0c527b",
        "cuda_nvtx": "364b3e77f2c0fa349611585aa8e148942501d924657a6afa05d0bcc4d2f8dc58",
        "cuda_opencl": "e0b8ec9c209035aca8ffe878b92a4b5abf74f093045870fc298440915a98adc5",
        "cuda_profiler_api": "161eeee80142ea174a79fc4a79490f559933a2346095a16004b642b8b1199881",
        "cuda_sandbox_dev": "334c2ba0bca537690e313ea9af55377bef8862f9b5abfbc8b3c64fb48e87a8ed",
        "cuda_sanitizer_api": "b9637777a31cd0f0ffe1e965523e8b0d382019b8496855fd688c886988583cf4",
        "cuda_tileiras": "e3f427f96492956527614c1283760463f7c02319d3e44c4b062fca17429d5951",
        "libcublas": "b1cde2e14d1547f575f61f9b90dc91e9b80991d114971d50d535dd8bd72b5466",
        "libcufft": "336732ded69b9f7f5cdca3e7e942732f1446933f2dccaf563c84b5caf058ad75",
        "libcufile": "f03d7d54aca5b94c679e6d6d078f3804e7115b77780981f73aa66fb208707084",
        "libcuobjclient": "aba19ffc2425b9981020d182f27093a52d150274482645621eefa029f276ef7c",
        "libcurand": "e15c2a59c29a0f3eb2b33c34c06cc1e1abba5b1b9ccf5e34c43d9787e84498dc",
        "libcusolver": "6c2ebd7c8d47bd732988c457f645f3e910a7e44883bcc4220cb0ae4ab2197c42",
        "libcusparse": "ad050ba0a2c43d7ad5e21b500459d9c7efa05d10ca870c0cc3413107ac4a8e73",
        "libnpp": "9c8471e8c12071ca46966301bfff7bf913d8a9c43b33c38384e477fb5f927989",
        "libnvfatbin": "208ddde872520aaf9fe388cff6a92ece1de7c033a9fdd573dbbf9829829bfb51",
        "libnvjitlink": "c1634fd16cd4a011a57c1d07f9cbfb3bc9b9e9259d97f084a316005f30fd0f2e",
        "libnvjpeg": "3cab9b53be22df1f107f8c0d5fc26c76b7d3dd74abee1b2390be81a3a9454065",
        "libnvptxcompiler": "4cf5b5070d0d601224175122c824c6afde4232c5d14e36ecb5063f0a23a330b8",
        "libnvvm": "9038a2bf1237d9decdf99d90c4b43639536c9dbe4b3a40d1e6add5413a02096f",
        "nsight_compute": "5d41301bdfa2bfb958e068f7cfd5de5a465e50aca6903a24ca84c70dd676622c",
        "nsight_systems": "76113b3f75ba620d11242a5b720c9eddd168be41ce879a5fb9d4f198181e19a4",
    },
    ("13.1.1", "linux-sbsa"): {
        "cuda_cccl": "c636c7b427090ff8c5059d2f977506120921c3c750ebf2e90c464b04629a6585",
        "cuda_crt": "520621d632fc99371d21c042dd4c1f43cd5570b57602f2783c93b4f8cb48a0e8",
        "cuda_ctadvisor": "9b11db1e5fcca2431f49a6304b9af452add35185ef9864ba8d51d90246fe93af",
        "cuda_cudart": "b0f50edb6bd7a4a1b6c642167cbb1aab4765dbf94a96f98e48e1ae53243c6011",
        "cuda_culibos": "55ac9994211b290c2013dc7add3c93fa8d4df42a86eed3dd015f182e5f1895bc",
        "cuda_cuobjdump": "65677a220d5ef07c9ddd6c746ef98a2617fbd58eb0e3d045d8d9cd76ee556cce",
        "cuda_cupti": "4d81812c493880b8cff8cb38ac858f5b3769ebec3a94f65148f1936e8282913c",
        "cuda_cuxxfilt": "9240df5956d25f86a2626b45e36e85ecc92cc8c2ed91d4055dcc85c3f7ee36a4",
        "cuda_documentation": "684c94cbd8361c277642b5be5cfd5c1881737b2e0edccece1ec89d11ce8446ed",
        "cuda_gdb": "d00656f12034fc5ed7ceb93d61a6ed6a01fa7118ae65d0a28495f529f9674aaa",
        "cuda_nvcc": "746ffb5d35ebeb13a633f772a435bcb8a1b3b06da9c6aec5f5e709f5aad0e476",
        "cuda_nvdisasm": "743bbc95b6ffcd1997a98013b86400b3aa37da5192653e407ed86d52772eeb57",
        "cuda_nvml_dev": "9e27291f5a70dbb03c102a75c94423b4748e2d05c54134a61ab638d41570d8b7",
        "cuda_nvprune": "a1113c8c70ca66ce10fa15c3794ae4bb3e139a2cffcc5d0223241497b851f70d",
        "cuda_nvrtc": "77ea897622931bbbe5761161454e1eab2cb82f9a8fc1386999415b71e8ff7bed",
        "cuda_nvtx": "2f326478007d636da7e2202db3e3d56b34f510afa7559a896bfe000692e4caa2",
        "cuda_profiler_api": "6eba240b9870496c42b471caa2094ad0666701718994e24255421f9ece084f5c",
        "cuda_sandbox_dev": "c811a538ea9f87dbc6ae4efd0f3e3e1b753e98231bb4dc0387fed152c479949d",
        "cuda_sanitizer_api": "1dc68ccb146032bcdc9d932569c865d68e3966ecf136940ca38fd7d5abfda4ac",
        "cuda_tileiras": "94704a1cc2609d471ac1c157e43cc9d89cc437de3b85ec3b2df45199cf66d1f9",
        "libcublas": "693cc5b991a374bf28917b4e957248e93d86c2d57c92652de2cb7967d1179a71",
        "libcufft": "66302c6927af275515c5bd68275250f7c6e47521938c4d77318c7cba1f8715c6",
        "libcufile": "24b83a4002ea78b46b17e5a0205ef70f64ec488baa0fd5fd69c08d81914146e4",
        "libcuobjclient": "bd88f9e3ce8499d94faf444c176fd6d9f461337952a7e9b0ccceba0b77fd4a3e",
        "libcurand": "9df719aebb91bf203c7a1b34f5f4b4406f4347b8be9c3cc7c675fe577441d59d",
        "libcusolver": "9023fcaef2e7e370b6f94a959fee2c3340d73e4a4d38178061a63f064fd9be15",
        "libcusparse": "84e07ed1b3a7399ff5d6db0cf9da91e2d6917717c75160ea4d2d3f2f6bb03444",
        "libnpp": "3ac14047b98627af77fd7900a4b226939f575017e78bf826e2a63861132206d5",
        "libnvfatbin": "0855002a82341e7f69d4306795a6349f08b77ae8382a9f0e5761edcd6d742991",
        "libnvjitlink": "fc34407df1deb6a0c0a2c218788d32a95becad23a72de0bfab12d35d0a0d200c",
        "libnvjpeg": "464f3b0426b64a1f6fbe381f91f1dd9b65527c07fc3f388f4ca584534ab5e782",
        "libnvptxcompiler": "474ab63683458df2bb8beb24d0932e7a3fcb8d7b5b74c77602a94b85c9cbde5b",
        "libnvvm": "ab0aea2c0fa7b283d127128480f007ab725090b1307d45b11b5bc3ee3f339ff8",
        "nsight_compute": "1cdcff91da6f1914cad687db4dff5abab7a69c12b7dea60224268e155408c4a3",
        "nsight_systems": "8f8bb4a9d599dfdc2bab57381d049ac885147fc88eca08c2e920c1edc5416bef",
    },
    ("13.1.0", "linux-x86_64"): {
        "cuda_cccl": "e23c8847aa429431d7eb4ccb87ded5eecaa6ba92f7b4bbab90c75c6141e635a2",
        "cuda_crt": "0e7c365d3301a1b486dbee600b833f6bc771b1a7cc660abca0923269023355ed",
        "cuda_ctadvisor": "c1b621767398c53864734239bd44e46e9c7c47c4b49bf203a830333194efcf46",
        "cuda_cudart": "b626f4790f46bc9324a1047f2fbcc9a42bc4a722b053056e61cc00da54ad6f32",
        "cuda_culibos": "0ed07a173e8cf54d26aadd70e851ca03e8aa529d6a09170b54bd2ba98b77c5ec",
        "cuda_cuobjdump": "3de0169fd8d00e8bdd5ec91a6eb89a78229d82e478cb85554f89748107ba928c",
        "cuda_cupti": "8969976d7058adbef34baf57ad8116a70fa9936eb60280637e6304f505c80fea",
        "cuda_cuxxfilt": "949422d0d1c426f50105c08b3f0cc595b0be262f067a07cc34af6020e27c1ddc",
        "cuda_documentation": "bc47b199fa11aad15692526c05819dfb4e50340b8a8631baa7cbf9e9636951a6",
        "cuda_gdb": "79ef594f3c0f57d0b16bb54b270cd045580130761fa3c59376ac002766ae95f7",
        "cuda_nvcc": "5ed3b7cfe7f12557199773e7769445357ee048958ff51e623e15f36d3393ca8b",
        "cuda_nvdisasm": "b169c329bda674e6f9ae5db9845ea09d40f593c96faf11b7f8d4c0a8a2576f17",
        "cuda_nvml_dev": "f6c9f839db48bc1dcb9624a6654afb5de3056334eff80be6df51a3ca8eb9266f",
        "cuda_nvprune": "b459d0342098bc362636ded5a39c5ed5a05b429cb50c5b354e3820e6ea763275",
        "cuda_nvrtc": "e4250fe1b8d02fa324ecae50777ba6d23a74712a2a23eb6233fced170de876af",
        "cuda_nvtx": "632a0d3533f96f81440cda92c33189850694e82833c9aeba9706339476d36642",
        "cuda_opencl": "915b823a26b4da7aaddbf310973ee967fc01dd42380199092e177076de0a86da",
        "cuda_profiler_api": "c59fe08ba129401df21ccee8ad3ad9037fda045963f62a9bc4f5f74d8d69bbf3",
        "cuda_sandbox_dev": "98a9f54cc7e9d1ced9cc6a8d2e43be7822fbb98581f9480fa9c993ede7003366",
        "cuda_sanitizer_api": "98326d9dd647977956ce1f4898dcaca8db549fe9657e1d7a4cd4343990a17887",
        "cuda_tileiras": "e3f427f96492956527614c1283760463f7c02319d3e44c4b062fca17429d5951",
        "libcublas": "e23c85f0d80b0c8af5e76a87dc400a123f455e4a603524ed6219616c33283cda",
        "libcufft": "ae581630570d8446920145d12a560c0b85edd383340b4c56554bb63591b9b960",
        "libcufile": "e2bfa5e9a21257e5909e64f84c6902903d6f96595f15f4b36ee36c4d2cacf8a3",
        "libcurand": "447ed93a372162db3713777c01483bca6b0c6611f40540ac061d6d3b8669d58c",
        "libcusolver": "593c9fa25ccb72b37de40873ee22135a55c441754841983fd43858157f1e3373",
        "libcusparse": "7366b71dd438e06ebc744aa3c272a0423ec4c156bd5254f6cb1a58d5f61c570a",
        "libnpp": "4def01b655e2453bafee2b2bb3ac02843cb5fc5b082a76a5ff4ad4f9833a5c05",
        "libnvfatbin": "b132f7a171dd1a44d88c00416bfa8beacb0182759fdfce8bb96ae1f369085698",
        "libnvjitlink": "850cba213192691046441b5334588daa796c3dbce71253131fbf3c77e29ca18d",
        "libnvjpeg": "4f1d447822b34d57dbe3f9b5e805f1066e08a9d3dea8b3a4c76c3e4b5d39b84c",
        "libnvptxcompiler": "ae18d99b2789be42086a2d621ed75fbe96d74d4489d1c237c7000868d6d3aa21",
        "libnvvm": "1a102f6658b6ecaa7a3aae1aa85a61a9aa6ba197be9f6b185d906deb2a6c5afd",
        "nsight_compute": "75fca7c10a73f76cec6e5d97dd48cd480806c9222632f5df5f53b19154c75e0e",
        "nsight_systems": "76113b3f75ba620d11242a5b720c9eddd168be41ce879a5fb9d4f198181e19a4",
    },
    ("13.1.0", "linux-sbsa"): {
        "cuda_cccl": "413c62583bced2e0f82ed927ac796b14f0bbd0eee47ddfc5c5dfc936fb13048e",
        "cuda_crt": "d7efecd6ef6d1304dd0c5301ae62f108d340ce55a917917ef7f1c0f4ef2a77e4",
        "cuda_ctadvisor": "87d3439d3d197c44a81c5f6e4ab45bc6e628ad2558a8b3d6a6503dd988bc1e51",
        "cuda_cudart": "b0f50edb6bd7a4a1b6c642167cbb1aab4765dbf94a96f98e48e1ae53243c6011",
        "cuda_culibos": "dd80ea18ae0777c296a48b2436460660fe500d408502a9eb3bedc1fef4a1c49e",
        "cuda_cuobjdump": "3bdb14c4933a6460cd83f7ccedcb1e14df830fe79ed057dd378e9df96014d349",
        "cuda_cupti": "f47a6f963b6bf7ecffbf88dae7ab57c6f58fe374f37d632e51e350d506a73ad0",
        "cuda_cuxxfilt": "cf24360d36a1e8c53aeb0ce0760ba23bb23e7db211dd4260f20afbded2627c0c",
        "cuda_documentation": "d4bca4cf414a21dee0f30638acd511a4e57661a8c08b3bdf7c73fa5e9e40b323",
        "cuda_gdb": "52445894aaa274cb8edce1758ad7c5d22fc546cc9f748588f7b04c719accbbeb",
        "cuda_nvcc": "98953234c9d9aa1e927a6ba861a9213f9f1233c777b6120f67fdd42fd470364e",
        "cuda_nvdisasm": "1a3f3a46590e7cc103b367cd03002746cf8d9e491777d9852319b0e55c496f56",
        "cuda_nvml_dev": "dfab48162fdd08a4ca12d406adf1d8fe78cff1e794c3e0e891b20d2c1b321229",
        "cuda_nvprune": "bf2de825d84481fb3d37c2a6718033fd6691ce40e8e480aff4dcc856910e90f3",
        "cuda_nvrtc": "35d93449ab34f758c0de08e50d1513a4de214702e4bb47969a12ca0ffc5e23a5",
        "cuda_nvtx": "0e070f6569f312000ec5a1a1327d12a8925e154f0d9af4486c7a0593bd6214e2",
        "cuda_profiler_api": "d49eb397d0271d60a5768c36ee6867b5206ebb39f857f80251751f0943602977",
        "cuda_sandbox_dev": "a1059ea2d906229a76e7681ac9e64d453ee84d52ae4c315ca5cde73d873b8492",
        "cuda_sanitizer_api": "9d41c04a1318e699bd7b825cbae0c26c9cb0bbe7d9f3588da811c2413c2bf80e",
        "cuda_tileiras": "94704a1cc2609d471ac1c157e43cc9d89cc437de3b85ec3b2df45199cf66d1f9",
        "libcublas": "f694b88cc9703ce5495a77681bad998ab8f09f6fe5e63c1bdeeb8e16c5de3cd3",
        "libcufft": "97b0957b446e8f2e1473a67864051967916794e8a21db8cb4d2c9dd7d06f17eb",
        "libcufile": "d94244a91f7336df7a161126b13569345f85938cc557a5a7bce2cba43de9999b",
        "libcurand": "87d6ae24db9370d519f71faf47ad40ac9f044bde22aa10f9954f4ef8b2d7d7d0",
        "libcusolver": "bf9497ac04ec9d800878255393451581a277851e0fe63cdb381b7fdcd59494c3",
        "libcusparse": "722398cf0585982f4ec2ab0d3d151275a44a1af3acc91b0f4c4c5e3ef3455605",
        "libnpp": "dffd990a5c932cf4d454aea5091c488f5349698ffebbe8b84dab19912ee15b70",
        "libnvfatbin": "8bbf86d5067aa49d8155ffce7d1cf38ea4afdbb2e4ef844a9472e3ed4d4320de",
        "libnvjitlink": "7ac38d1a5ba662a0a6a920068cda8999e51e9c21fc3eb0d89b0edd96202ede75",
        "libnvjpeg": "9da4922171fb707376e86862c9edbe8a694692f91709a6903571b7564d73011b",
        "libnvptxcompiler": "cfecb5736a3e810d63a63772edc345572e50bb8c573f1eec68c36b969fa5654a",
        "libnvvm": "93263b69047b445b83a8fecf2f870b5170606fff6ce1e65c14cc3b360b2af70c",
        "nsight_compute": "e6d378cc697de0733ce9f62fd137233bfc525f5365337e5fd44ac831fe785a5e",
        "nsight_systems": "8f8bb4a9d599dfdc2bab57381d049ac885147fc88eca08c2e920c1edc5416bef",
    },
    ("13.0.2", "linux-x86_64"): {
        "cuda_cccl": "ed845eae8c1767706b6ee91e40c608a03f6f633551a849b63f7346d32d73ee60",
        "cuda_crt": "5a3279a049ffc1cdb951c44cb95206acfdde9e9ae5e87825fc18d7e4a6878bb0",
        "cuda_ctadvisor": "9c82af2dbd2d0db7c8108bc9f150ddb02f36d2b66a5edc552ffb94ab41fda065",
        "cuda_cudart": "25b8071951baba827be1580b841d363464f6ee6c39f48d33a81646f90cc95ed1",
        "cuda_culibos": "98fca11f9ab89be61385a67eee686c1ebf76fad9c7269d0cf9090edfcdb8a8ac",
        "cuda_cuobjdump": "bd624dcb2089842add8f293efab1d21aa076c98b36d8dcb64347fe08fb03315d",
        "cuda_cupti": "92fb7e0430521517174c4c171173b888aaa8d78d8762e59752dea2ed14a0ad7d",
        "cuda_cuxxfilt": "ae1acfe8dca8453e0b243ecde8a45e88a9584bf050b307b96ec9dc286fd8e714",
        "cuda_documentation": "05df885f5b825e51a69da1318ca6713112ec09baf4d3c6262663111255504eae",
        "cuda_gdb": "a6bf87dac5edb64eee36425f6f8a91676966c456c49a213da5b3158581a4432f",
        "cuda_nvcc": "48e35be3cfbf4b4fbc16828eaec8a7048ee789403049dc409f7b643d6259cf7a",
        "cuda_nvdisasm": "0541e0230f724a43d67288ef882c63351d0c302bf567591b7620d40f93c2c93c",
        "cuda_nvml_dev": "92d441fa7ae41bba92e06c928cacdb32f4703763512f68d10c9c230f09ffe6d8",
        "cuda_nvprune": "b182d8b0398ba9ff8ee75fc2ffef3ff1e2069e6bec6938bcf02a6c9e69d40456",
        "cuda_nvrtc": "00038aac08e1dba6f1933237dbfb217ac6452ae24fab970edcac808f103ca64b",
        "cuda_nvtx": "ed150e6fb1b50663ff068cccee3c5e2ca581c3b939b321656afbc9193671137d",
        "cuda_opencl": "f48040e3054d561484e4ba136650cec68eeebaf4ff4d70d1d704dcdc5f38cf90",
        "cuda_profiler_api": "dc233d88a5cafa095b197e6246b4c468a4581c128da8f951d67e063cdd6bca4c",
        "cuda_sandbox_dev": "642d3dccf9c59d3238659687cdb968f85f643b089c946e35ce278ae59288d73e",
        "cuda_sanitizer_api": "8eeba425f66fdd17e78d0dff49baa8b3e4599fc0579984eab7ad9c486a95ebf2",
        "libcublas": "88bc951efd906032a371153ca61975e0d9c4761e4012169169a6b3a47931606e",
        "libcufft": "5cdef1238c270f8f148da18587fdba8b9478c596e40f5490bba2b15c94915dd9",
        "libcufile": "2c1f544ab1b0e215590d943cbd1b0a192a066e9b7592e605c2e28b22e886688f",
        "libcurand": "ee0dbf473998050bda876cb945634bec87d44b90b05a5550e9c2499ab7c1a5c3",
        "libcusolver": "1cd13dcb58c5e4bb0ce47ea8876aba21091c1e67165c616144b2dd6331d252ec",
        "libcusparse": "b9de356c3478329e2589d91284f2a685a36f041060f3cb897441ab46a480a30a",
        "libnpp": "b99e7e145283667728e5fd1bf99c79ed9825c164d3c4a40f6dc549cb0b0e1333",
        "libnvfatbin": "2f23e25c90517aefd0417304a6b428760373bac78a57d0137645b1bd326f754d",
        "libnvjitlink": "25f9763fd60122a4f728eec22ac4e64e46ea8679e140234f15eaec008e6c41a8",
        "libnvjpeg": "ebef16a52d31d2de0e888f0fd9c788bfe99be988ebad4927754e5ccdfdae6360",
        "libnvptxcompiler": "3d2a51c6816278b90167550a7e0e9adfff9c8c919d87ef980565c0eb7fc23830",
        "libnvvm": "17ef1665b63670887eeba7d908da5669fa8c66bb73b5b4c1367f49929c086353",
        "nsight_compute": "d3c0a0402511034c58227b817cbfed599765f32dc662cdcda58922247b52dd7a",
        "nsight_systems": "fa4e9908e9a593383ac7f669472dd52e712cbc426f69b349ada363e80cdebbd5",
    },
    ("13.0.2", "linux-sbsa"): {
        "cuda_cccl": "eca22ded176804a78afcba3fe1909e7d473366ee1cb9f3784080df23bc8e74d5",
        "cuda_crt": "c03b92941ba7bf58a4992231ceb572477784ef450ce678f6545bed02392cae50",
        "cuda_ctadvisor": "7a2b60e949fcce748318bda190ff4c54d6d4b9753a1be44bbeed254b6880b91a",
        "cuda_cudart": "e2c78564330a09d890f98a066a2082a32c78256ffcc6bccca1696bd2abbaf445",
        "cuda_culibos": "ab5ecee37c8adc7efbc2a88ab091de9d978924c4d7f66c3e0c42f23983a1beb3",
        "cuda_cuobjdump": "cd0304f70ff905421da2ca0fe53cfc384baa48d6ff6b34f92a80cf723064e827",
        "cuda_cupti": "f6f34d534cce56f91b1496abf51be3b1559ba879985d34eb89c808004b77513a",
        "cuda_cuxxfilt": "8f0dd0433d2fa4591f7dbdf8169ec4b355fe567657dd28bc8ac2e8ec41fda4f9",
        "cuda_documentation": "f6bdca23da438ce1ce11f557e7a9571e1a81aa49a56d3b9eaaee2419111dae13",
        "cuda_gdb": "48bfce61e6f86661ec12bb65dd97e1607799406de5ceafccba2212962568d40e",
        "cuda_nvcc": "01b01e10aa2662ad1b3aeab3317151d7d6d4a650eeade55ded504f6b7fced18e",
        "cuda_nvdisasm": "77e2ef1494270839829d5608352ba67a278e80fdaf4e3cc3c8ac9cb73e1c463c",
        "cuda_nvml_dev": "71740823e837c2a1a6e314f0fe801f8fa6aef1055220e9a504f6f4c67e21d72b",
        "cuda_nvprune": "956e1f1b282522ff40b331e5cea83b5d7a87bd97cd9c2bea3454bb0c6adf5414",
        "cuda_nvrtc": "decf9977ab114ff195c8cdfce6fbc94aea4a62efdae628092cbb9fd1c31cda1a",
        "cuda_nvtx": "6f50a3729091aa5a0ae61cda979ea020e09aeb7c07cec0c8962949599d2b72c6",
        "cuda_profiler_api": "58c304116de3d184cebcc7d04934bff9d99d2276ff28c46372664bc3fcc32976",
        "cuda_sandbox_dev": "d3aaa63a9fbbee1eb656b10390dd2f0d86c9e9329b578e27c11bbe4fea3cdab6",
        "cuda_sanitizer_api": "68cc7d0144cdf746d4e76565dca86002979ecab5c5674be01bb3fbd3628531e5",
        "libcublas": "18832d4798b0a4fc75fa90d58c1780203713ca2e35751a2492262e58f2620c50",
        "libcufft": "5361f3b22a50923204e07f7ff601150dc67aab6b0fff26c47bd3ac0a50c921a0",
        "libcufile": "e41292a40bb89bb6f64e19972d3d9a209eddcbb96299a777b2edfa6b7d5b8777",
        "libcurand": "12a0afe1ee73e806924fc6c9bdd33a47a970d31967a634ec9ab2f0662a502ed2",
        "libcusolver": "882c480bedd5ec6e416fe0a9edb7bfdd78f6ffa885310870e4a04d8fce8e655d",
        "libcusparse": "50c9fb74e8468af559150f3f072cc2793a5ff70792fa79962146096385cf7346",
        "libnpp": "6d06bd527b3cb17e354a3d25f9334ff9f972f6af7dc1fe0a7e0f5b87ba6e618a",
        "libnvfatbin": "2599efa23bd85d29526bc579ee86c810705bfbfbefd033e4df85b13a2e8e661f",
        "libnvjitlink": "b7c25896af24ea88309301c8325449cd3d4907b3f1db4060f43a8ca8f4738cdc",
        "libnvjpeg": "6132e76ec6064881592b38ef5b2a135237005d8533660ee8f525b120a178d1f4",
        "libnvptxcompiler": "fa47b2045245c5e86d41f9f13d571514f12a9f84eaaf0680087813fd71c3c0bd",
        "libnvvm": "f94feb1a0da0c55ceb5c7f039c1f0ffad5d162e0fedfb565efb87771187ddcfd",
        "nsight_compute": "562acdb72942ba3250fbda1d0a5b45d9d8bebf7295049846d16ffbdb457f9d28",
        "nsight_systems": "547bc5c72df6adc325a761201f4d7e20a2c80c94adf1169f6d365c6995594b4f",
    },
    ("13.0.1", "linux-x86_64"): {
        "cuda_cccl": "ed845eae8c1767706b6ee91e40c608a03f6f633551a849b63f7346d32d73ee60",
        "cuda_crt": "5a3279a049ffc1cdb951c44cb95206acfdde9e9ae5e87825fc18d7e4a6878bb0",
        "cuda_ctadvisor": "9c82af2dbd2d0db7c8108bc9f150ddb02f36d2b66a5edc552ffb94ab41fda065",
        "cuda_cudart": "bc44226f069402ab327bcf9e754660621aa6bc61fb7fc6afe03b794dfaaab658",
        "cuda_culibos": "98fca11f9ab89be61385a67eee686c1ebf76fad9c7269d0cf9090edfcdb8a8ac",
        "cuda_cuobjdump": "bd624dcb2089842add8f293efab1d21aa076c98b36d8dcb64347fe08fb03315d",
        "cuda_cupti": "92fb7e0430521517174c4c171173b888aaa8d78d8762e59752dea2ed14a0ad7d",
        "cuda_cuxxfilt": "ae1acfe8dca8453e0b243ecde8a45e88a9584bf050b307b96ec9dc286fd8e714",
        "cuda_documentation": "05df885f5b825e51a69da1318ca6713112ec09baf4d3c6262663111255504eae",
        "cuda_gdb": "a6bf87dac5edb64eee36425f6f8a91676966c456c49a213da5b3158581a4432f",
        "cuda_nvcc": "48e35be3cfbf4b4fbc16828eaec8a7048ee789403049dc409f7b643d6259cf7a",
        "cuda_nvdisasm": "0541e0230f724a43d67288ef882c63351d0c302bf567591b7620d40f93c2c93c",
        "cuda_nvml_dev": "92d441fa7ae41bba92e06c928cacdb32f4703763512f68d10c9c230f09ffe6d8",
        "cuda_nvprune": "b182d8b0398ba9ff8ee75fc2ffef3ff1e2069e6bec6938bcf02a6c9e69d40456",
        "cuda_nvrtc": "00038aac08e1dba6f1933237dbfb217ac6452ae24fab970edcac808f103ca64b",
        "cuda_nvtx": "ed150e6fb1b50663ff068cccee3c5e2ca581c3b939b321656afbc9193671137d",
        "cuda_opencl": "f48040e3054d561484e4ba136650cec68eeebaf4ff4d70d1d704dcdc5f38cf90",
        "cuda_profiler_api": "dc233d88a5cafa095b197e6246b4c468a4581c128da8f951d67e063cdd6bca4c",
        "cuda_sandbox_dev": "642d3dccf9c59d3238659687cdb968f85f643b089c946e35ce278ae59288d73e",
        "cuda_sanitizer_api": "8eeba425f66fdd17e78d0dff49baa8b3e4599fc0579984eab7ad9c486a95ebf2",
        "libcublas": "158c1d7e862282d5218ed82f173ba14679c0f8afa1fe8cb4a3a34a4c0a9a5ff9",
        "libcufft": "5cdef1238c270f8f148da18587fdba8b9478c596e40f5490bba2b15c94915dd9",
        "libcufile": "2c1f544ab1b0e215590d943cbd1b0a192a066e9b7592e605c2e28b22e886688f",
        "libcurand": "ee0dbf473998050bda876cb945634bec87d44b90b05a5550e9c2499ab7c1a5c3",
        "libcusolver": "1cd13dcb58c5e4bb0ce47ea8876aba21091c1e67165c616144b2dd6331d252ec",
        "libcusparse": "b9de356c3478329e2589d91284f2a685a36f041060f3cb897441ab46a480a30a",
        "libnpp": "b99e7e145283667728e5fd1bf99c79ed9825c164d3c4a40f6dc549cb0b0e1333",
        "libnvfatbin": "2f23e25c90517aefd0417304a6b428760373bac78a57d0137645b1bd326f754d",
        "libnvjitlink": "25f9763fd60122a4f728eec22ac4e64e46ea8679e140234f15eaec008e6c41a8",
        "libnvjpeg": "ebef16a52d31d2de0e888f0fd9c788bfe99be988ebad4927754e5ccdfdae6360",
        "libnvptxcompiler": "3d2a51c6816278b90167550a7e0e9adfff9c8c919d87ef980565c0eb7fc23830",
        "libnvvm": "17ef1665b63670887eeba7d908da5669fa8c66bb73b5b4c1367f49929c086353",
        "nsight_compute": "d3c0a0402511034c58227b817cbfed599765f32dc662cdcda58922247b52dd7a",
        "nsight_systems": "fa4e9908e9a593383ac7f669472dd52e712cbc426f69b349ada363e80cdebbd5",
    },
    ("13.0.1", "linux-sbsa"): {
        "cuda_cccl": "eca22ded176804a78afcba3fe1909e7d473366ee1cb9f3784080df23bc8e74d5",
        "cuda_crt": "c03b92941ba7bf58a4992231ceb572477784ef450ce678f6545bed02392cae50",
        "cuda_ctadvisor": "7a2b60e949fcce748318bda190ff4c54d6d4b9753a1be44bbeed254b6880b91a",
        "cuda_cudart": "0b212ac2e49519f8e3bf49c61fc382bcf325603accc7ef45578175315ab1c059",
        "cuda_culibos": "ab5ecee37c8adc7efbc2a88ab091de9d978924c4d7f66c3e0c42f23983a1beb3",
        "cuda_cuobjdump": "cd0304f70ff905421da2ca0fe53cfc384baa48d6ff6b34f92a80cf723064e827",
        "cuda_cupti": "f6f34d534cce56f91b1496abf51be3b1559ba879985d34eb89c808004b77513a",
        "cuda_cuxxfilt": "8f0dd0433d2fa4591f7dbdf8169ec4b355fe567657dd28bc8ac2e8ec41fda4f9",
        "cuda_documentation": "f6bdca23da438ce1ce11f557e7a9571e1a81aa49a56d3b9eaaee2419111dae13",
        "cuda_gdb": "48bfce61e6f86661ec12bb65dd97e1607799406de5ceafccba2212962568d40e",
        "cuda_nvcc": "01b01e10aa2662ad1b3aeab3317151d7d6d4a650eeade55ded504f6b7fced18e",
        "cuda_nvdisasm": "77e2ef1494270839829d5608352ba67a278e80fdaf4e3cc3c8ac9cb73e1c463c",
        "cuda_nvml_dev": "71740823e837c2a1a6e314f0fe801f8fa6aef1055220e9a504f6f4c67e21d72b",
        "cuda_nvprune": "956e1f1b282522ff40b331e5cea83b5d7a87bd97cd9c2bea3454bb0c6adf5414",
        "cuda_nvrtc": "decf9977ab114ff195c8cdfce6fbc94aea4a62efdae628092cbb9fd1c31cda1a",
        "cuda_nvtx": "6f50a3729091aa5a0ae61cda979ea020e09aeb7c07cec0c8962949599d2b72c6",
        "cuda_profiler_api": "58c304116de3d184cebcc7d04934bff9d99d2276ff28c46372664bc3fcc32976",
        "cuda_sandbox_dev": "d3aaa63a9fbbee1eb656b10390dd2f0d86c9e9329b578e27c11bbe4fea3cdab6",
        "cuda_sanitizer_api": "68cc7d0144cdf746d4e76565dca86002979ecab5c5674be01bb3fbd3628531e5",
        "libcublas": "6eb4bb6b327d08124d5fbd0732169d63da9d169fbca45ef78914a2a05a09e42d",
        "libcufft": "5361f3b22a50923204e07f7ff601150dc67aab6b0fff26c47bd3ac0a50c921a0",
        "libcufile": "e41292a40bb89bb6f64e19972d3d9a209eddcbb96299a777b2edfa6b7d5b8777",
        "libcurand": "12a0afe1ee73e806924fc6c9bdd33a47a970d31967a634ec9ab2f0662a502ed2",
        "libcusolver": "882c480bedd5ec6e416fe0a9edb7bfdd78f6ffa885310870e4a04d8fce8e655d",
        "libcusparse": "50c9fb74e8468af559150f3f072cc2793a5ff70792fa79962146096385cf7346",
        "libnpp": "6d06bd527b3cb17e354a3d25f9334ff9f972f6af7dc1fe0a7e0f5b87ba6e618a",
        "libnvfatbin": "2599efa23bd85d29526bc579ee86c810705bfbfbefd033e4df85b13a2e8e661f",
        "libnvjitlink": "b7c25896af24ea88309301c8325449cd3d4907b3f1db4060f43a8ca8f4738cdc",
        "libnvjpeg": "6132e76ec6064881592b38ef5b2a135237005d8533660ee8f525b120a178d1f4",
        "libnvptxcompiler": "fa47b2045245c5e86d41f9f13d571514f12a9f84eaaf0680087813fd71c3c0bd",
        "libnvvm": "f94feb1a0da0c55ceb5c7f039c1f0ffad5d162e0fedfb565efb87771187ddcfd",
        "nsight_compute": "562acdb72942ba3250fbda1d0a5b45d9d8bebf7295049846d16ffbdb457f9d28",
        "nsight_systems": "547bc5c72df6adc325a761201f4d7e20a2c80c94adf1169f6d365c6995594b4f",
    },
    ("13.0.0", "linux-x86_64"): {
        "cuda_cccl": "1aa6df471ee885f04aa3920d467395b5e5f665a53d206e74b10bb45abe92f3bc",
        "cuda_crt": "ac444278c0f9d72b4a1b26c3bd9c694f07e1dbdc1e309aac9fd668378692e3e4",
        "cuda_ctadvisor": "298fe24fe1a5539c836be1c5b1abb5a10ffb93338a9e6dafd464445039f62e56",
        "cuda_cudart": "30ffafae23833dafc965cf4e4d034f8553805586959328c64e2c47b3ef3bcd55",
        "cuda_culibos": "a31ee11b8bf482d12b35ab9b5e805521a7539b345a45f95aaa32cf02a12e1e27",
        "cuda_cuobjdump": "2385804b0a628b98b3ed96a19c803143d5c2e2fcc5139f633450862cf7755d65",
        "cuda_cupti": "e411ad2f31a9789dcb2c7742ab40cd334f3f1b6176fa3ae1a7958f171dc6b7ae",
        "cuda_cuxxfilt": "4308ef419d8da4553f4816b2fc485c099351fcf186f835d6e8d4795f89aa41ed",
        "cuda_documentation": "a1f6e1979cb98a50c88eefc0d63d3e9bde472efff3eb4ccd01b15773f697d82f",
        "cuda_gdb": "46c315283317407c6c1e5874704600f1ea447596c7aeb6184b6dce41aac2be54",
        "cuda_nvcc": "cc5ff4a00d3be7c6c86ff740de7672e142ec87fea74e7e46b1b142b59fd2ac51",
        "cuda_nvdisasm": "1862b4a54ae2b6c58b2b662de964308a2b01489ca7d19a83d5db46af36d1908c",
        "cuda_nvml_dev": "6c67a9f52a707938a114de85437eacef5a59c33e27f6a895deb8df2ea4bfbd58",
        "cuda_nvprune": "3667f056c8b5955fd22022c36c0492fe4c482daa8d5b1afca3825f413f2b1e91",
        "cuda_nvrtc": "6bc54a946ea52e4eec566556ff3900329ed2e9eb28e0f8057693a826a055ec4d",
        "cuda_nvtx": "a23847a3e82314df7ceb665d2995e6c99d57975d0ab9fe4d523f82e1069b1763",
        "cuda_opencl": "b590a6cd9ec45467c91601f9008f7e36cfcd22ec8153fb351d577d500d673d6a",
        "cuda_profiler_api": "0cc1cb33b95fc53428c27516df38172be74c6e672dbc98b5269ac64e362f8609",
        "cuda_sandbox_dev": "134b2ea8621e22aa8f084d75cfb12fec3645827b0eef8d1cf6664535323c3c2d",
        "cuda_sanitizer_api": "f5f5ebda21f924270cb6603f139fa94497e975d547c2a1dfc80a6ffc053230a9",
        "libcublas": "0abd3f4d4e8104e6cb8364ae0b264bc8b326db6af53e5c1aa0d288b55bc6f181",
        "libcufft": "adf4a9c89f32a149b76d3db77589d89f75f9b009840b8b5d5c4baa20d71c6798",
        "libcufile": "1d568c0955b82828368dd4ec22984f3720bcd98ff0530788e63766feef6e9d7d",
        "libcurand": "ee0dbf473998050bda876cb945634bec87d44b90b05a5550e9c2499ab7c1a5c3",
        "libcusolver": "768e61f3b2448d5f05fa8f5465f9b22d7c186f2ec3418697f507d1b9855e8dbf",
        "libcusparse": "06b1c8da59aaebf87d235e7517e71860358b4eab6afffcdda664dbfb48878864",
        "libnpp": "1aa810533aa12867486310da006497f02f2daaa9d20f4fb4052973cfb9552120",
        "libnvfatbin": "b6d7a46a9092008c4becc1e5f96c343196abc18dc78620818267d2b54eaf3980",
        "libnvjitlink": "8f99847076cb608676dd0bae9ccad350f175f62a55b1db41d65ae219bf0e2ce7",
        "libnvjpeg": "1724f069109e09ad725135ca2961d1c0ee44638993776e8a990fdd1daaf302f5",
        "libnvptxcompiler": "834a9c48d1ea944aa55ab4fac8f364056df03127d61655d5c80d0d5e273ae504",
        "libnvvm": "8c5676a65a2e6d13e3c229f025af18677de46c220d77992fe932200fa798b19b",
        "nsight_compute": "1bd92d4059f5934a4c7c3bce29bd1386530e8506a746d478367bbf14efdf328e",
        "nsight_systems": "3f9efdad576112c17e6e344bb366382027f1c96b0372460dc5453a93354015e8",
    },
    ("13.0.0", "linux-sbsa"): {
        "cuda_cccl": "c132e5656e0aa7cb52b4deeb4195adc15ab0763193fc0a90e35a8329f5c22dd1",
        "cuda_crt": "f50e86885ab56ae1b8ea4d908ede5a7995131d768c4458c2252f96c1c281c7ed",
        "cuda_ctadvisor": "b5c4bc1ac6937045a2d20377f843e015084927eca06d2256ef9338492fc8ddb8",
        "cuda_cudart": "796da98c6868eb8aa0de5c28f4fb7fb77c2250cd91c9a763a2169faec95fc5dc",
        "cuda_culibos": "f91c3b0b12264de81d0c419f7582fe99b3d30ad003f4f5af469216c15c20283d",
        "cuda_cuobjdump": "582f6388a01eb22bc259b557dfcd25fae8bad8b8cf31d64cd1b64748f9caa603",
        "cuda_cupti": "c1cbc0e042b82df75f54d961da3119da61ed62667eacd911e1c3c9f1ab9bb183",
        "cuda_cuxxfilt": "b1fb6e94771224125e6e3e5a2dbd2533a9326e18d771519b6e02accdf9825766",
        "cuda_documentation": "1c0b48658aad62796e1879b3b217006d9ff3cf6ec7da0d705f8f4701ff56208b",
        "cuda_gdb": "2c67eccb9dd5ef05e6597feef65df21155610f3d4fc999eaa1a4d99a88f4a994",
        "cuda_nvcc": "3146cee5148535cb06ea5727b6cc1b0d97a85838d1d98514dc6a589ca38e1495",
        "cuda_nvdisasm": "34f433913e30ec9fb882da4a4d3c89e71d020dc6f71ca865fd62943d1fd32938",
        "cuda_nvml_dev": "1508d13bad46d6d801aafd4f668c76e407b6adc4b7278059eabc80d103b9bb56",
        "cuda_nvprune": "d1ce1496aaef62af1ded7eda8b37b3d08d467f154ffebc23f0d5d8ed39f4ecc9",
        "cuda_nvrtc": "94b92a417236b43eddf9cc800c1c1cdf9859c81133c6de78d2424234a644552d",
        "cuda_nvtx": "233bebe21bca59a3268676efa95784d83ea8a2af9d817b3c89f0ce165aa1cccd",
        "cuda_profiler_api": "1909972ce9c3525c7fa221845e200707c9647a3036eea211dcbdc4730b22846f",
        "cuda_sandbox_dev": "789a1414e8b13376c2680f6be02c0a746328fb16dff03b440ac2af5953416be0",
        "cuda_sanitizer_api": "4317632f9ec8bd253c01937d7513a03a72beb9d52e083a2b45d83f49337ea56c",
        "libcublas": "7bda038435dad7289fd67d25c8a683d139e51eaa7528bfc3bf73bebee45f8c5f",
        "libcufft": "0405aad71ec14eaa42b7b270ef7f020d83b79959670f515b70e600df9ddd7c8f",
        "libcufile": "99aa3d2293a372b9b8ba2519f461e8e40637b0010bbea4a8f80dbcb9d19aa5fd",
        "libcurand": "12a0afe1ee73e806924fc6c9bdd33a47a970d31967a634ec9ab2f0662a502ed2",
        "libcusolver": "4c8450862a909f3c275b903f277b48711fb2c89f027fe8d4b832b3d72a9ecf20",
        "libcusparse": "c6cb4d22d8906e7a8cbe0ef7b7f650ae09213179d5aec1f05c74c64a93e867ce",
        "libnpp": "921142ceeac4c9d3bf371e42663a404048714efdc04b5c1ca629807ae9928b14",
        "libnvfatbin": "bcf1e9d23fe7e50efa26d784be49ac8ec76fe92c06525775f1dfed4957df43e2",
        "libnvjitlink": "6f15f1b1b7ab5325c95941b85ddad0aa30398071d10fe8ad0c6618e5b43c995f",
        "libnvjpeg": "6d3c3feef2b0ccaddf0fd6ec0ae0631ca7bb378ff5e243ad2509f0f1a49dcee3",
        "libnvptxcompiler": "f4f6a0efdcb8f198887ed58b7ae35ee5664c6e2f75ab925ecd332148c2b4cb15",
        "libnvvm": "9eaf1f43a44754221e61c19381f7c96563a566b9dc137b96edc28233fba146b2",
        "nsight_compute": "4dde8c18128ffb0c41066f1593a8ca0a036196225c987b0d7c13e6c0fe4d7726",
        "nsight_systems": "10c13e2ef92a20a7b7c15421dca8afa255ba392ffd2b33420cc7ca60146ea50e",
    },
}


class Cuda(Package):
    """CUDA is a parallel computing platform and programming model invented
    by NVIDIA. It enables dramatic increases in computing performance by
    harnessing the power of the graphics processing unit (GPU).

    Note: This package does not currently install the drivers necessary
    to run CUDA. These will need to be installed manually. See:
    https://docs.nvidia.com/cuda/ for details."""

    homepage = "https://developer.nvidia.com/cuda-zone"

    maintainers("ax3l", "Rombur", "pauleonix")
    executables = ["^nvcc$"]

    skip_version_audit = ["platform=darwin", "platform=windows"]

    for ver, packages in _versions.items():
        pkg = packages.get(f"{platform.system()}-{platform.machine()}")
        if pkg:
            version(ver, sha256=pkg[0], url=pkg[1], expand=False)

    for _ver, _components in _redist_components.items():
        version(
            _ver,
            sha256=_redist_manifests[_ver],
            url=f"{_redist_url}/redistrib_{_ver}.json",
            expand=False,
        )
        for _target, _platform in _redist_platforms.items():
            for _component, _sha256 in _redist_sha256.get((_ver, _platform), {}).items():
                _archive = f"{_component}-{_platform}-{_components[_component]}-archive.tar.xz"
                resource(
                    name=_component,
                    url=f"{_redist_url}/{_component}/{_platform}/{_archive}",
                    sha256=_sha256,
                    when=f"@{_ver} target={_target}: {_redist_optional.get(_component, '')}",
                    placement=_component,
                )

    # macOS Mojave drops NVIDIA graphics card support -- official NVIDIA
    # drivers do not exist for Mojave. See
    # https://devtalk.nvidia.com/default/topic/1043070/announcements/faq-about-macos-10-14-mojave-nvidia-drivers/
    # Note that a CUDA Toolkit installer does exist for macOS Mojave at
    # https://developer.nvidia.com/compute/cuda/10.1/Prod1/local_installers/cuda_10.1.168_mac.dmg,
    # but support for Mojave is dropped in later versions, and none of the
    # macOS NVIDIA drivers at
    # https://www.nvidia.com/en-us/drivers/cuda/mac-driver-archive/ mention
    # Mojave support -- only macOS High Sierra 10.13 is supported.
    conflicts("arch=darwin-mojave-x86_64")

    # cuda-12.8 libcusolver.so requires log2f@GLIBC_2.27
    conflicts("glibc@:2.26", when="@12.8:")

    conflicts(
        "glibc@2.41:",
        when="@:13.0",
        msg="Incompatible exception specification of some C23 functions (cospi, "
        "sinpi, rsqrt, cospif, sinpif, rsqrtf) added in glibc@2.41. Fixed in"
        "cuda@13.1.",
    )

    variant(
        "dev", default=False, description="Enable development dependencies, i.e to use cuda-gdb"
    )
    variant(
        "allow-unsupported-compilers",
        default=False,
        sticky=True,
        description="Allow unsupported host compiler and CUDA version combinations",
    )
    variant("gdb", default=False, description="Install cuda-gdb", when="@13:")
    variant("nsight", default=False, description="Install Nsight Compute and Systems", when="@13:")

    # `cuda_installer` binary contained in run script depends on libxml2.so.2
    # To verify this is true in the future:
    # 1. stage the installer with `spack stage cuda`
    # 2. extract the installer exe with `./cuda_*.run --noexec --target {temp dir}`
    # 3. check links with `readelf -d {temp-dir}/cuda_files/cuda-installer`
    # libxml2 2.14 changed its soname to libxml2.so.16
    depends_on("libxml2@:2.13", when="@10.1.243:12", type="build")
    # cuda-gdb needed libncurses.so.5 before 11.4.0
    # see https://docs.nvidia.com/cuda/archive/11.3.1/cuda-gdb/index.html#common-issues-oss
    # see https://docs.nvidia.com/cuda/archive/11.4.0/cuda-gdb/index.html#release-notes
    depends_on("ncurses abi=5", type="run", when="@:11.3")

    depends_on("gzip", type="build", when="@:12")
    depends_on("coreutils", type="build", when="@:12")

    provides("opencl@:1.2", when="@7:")
    provides("opencl@:1.1", when="@:6")

    @classmethod
    def determine_version(cls, exe):
        output = Executable(exe)("--version", output=str, error=str)
        match = re.search(r"Cuda compilation tools, release .*?, V(\S+)", output)
        return match.group(1) if match else None

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.unset("DISPLAY")  # avoid installer trying to call $XTERM -title
        if self.spec.satisfies("@:8.0.61"):
            # Perl 5.26 removed current directory from module search path,
            # CUDA 9 has a fix for this, but CUDA 8 and lower don't.
            env.append_path("PERL5LIB", self.stage.source_path)

        if self.spec.satisfies("^libxml2"):
            libxml2_home = self.spec["libxml2"].prefix
            env.set("LIBXML2HOME", libxml2_home)
            env.append_path("LD_LIBRARY_PATH", libxml2_home.lib)

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        if "cxx" in dependent_spec:
            env.set("CUDAHOSTCXX", dependent_spec["cxx"].package.cxx)
        env.set("CUDA_HOME", self.prefix)
        env.set("NVHPC_CUDA_HOME", self.prefix)

    @property
    def cmake_prefix_paths(self):
        cmake_prefix_paths = [self.prefix]
        if self.spec.satisfies("@:12 target=x86_64:"):
            cub_path = self.prefix.targets + "/x86_64-linux/lib/cmake"
            cmake_prefix_paths.append(cub_path)
        return cmake_prefix_paths

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.set("CUDA_HOME", self.prefix)
        env.set("NVHPC_CUDA_HOME", self.prefix)

    def install(self, spec, prefix):
        if os.path.exists("/tmp/cuda-installer.log"):
            try:
                os.remove("/tmp/cuda-installer.log")
            except OSError:
                if spec.satisfies("@10.1:"):
                    raise InstallError(
                        "The cuda installer will segfault due to the "
                        "presence of /tmp/cuda-installer.log "
                        "please remove the file and try again "
                    )
        runfile = glob(join_path(self.stage.source_path, "cuda*_linux*"))[0]

        # Note: NVIDIA does not officially support many newer versions of
        # compilers.  For example, on CentOS 6, you must use GCC 4.4.7 or
        # older. See:
        # http://docs.nvidia.com/cuda/cuda-installation-guide-linux/#system-requirements
        # https://gist.github.com/ax3l/9489132
        # for details.

        # CUDA 10.1 on ppc64le fails to copy some files, the workaround is adapted from
        # https://forums.developer.nvidia.com/t/cuda-10-1-243-10-1-update-2-ppc64le-run-file-installation-issue/82433
        # See also #21170
        if spec.satisfies("@10.1.243") and platform.machine() == "ppc64le":
            includedir = "targets/ppc64le-linux/include"
            os.makedirs(os.path.join(prefix, includedir))
            os.makedirs(os.path.join(prefix, "src"))
            symlink(includedir, os.path.join(prefix, "include"))

        install_shell = which("sh", required=True)

        if self.spec.satisfies("@:8.0.61"):
            # Perl 5.26 removed current directory from module search path.
            # We are addressing this by exporting `PERL5LIB` earlier, but for some
            # reason, it is not enough. One more file needs to be extracted before
            # running the actual installer. This solution is one of the commonly
            # found on the Internet, when people try to install CUDA <= 8 manually.
            # For example: https://askubuntu.com/a/1087842
            arguments = [runfile, "--tar", "mxvf", "./InstallUtils.pm"]
            install_shell(*arguments)

        # CUDA 10.1+ has different cmdline options for the installer
        arguments = [
            runfile,  # the install script
            "--silent",  # disable interactive prompts
            "--override",  # override compiler version checks
            "--toolkit",  # install CUDA Toolkit
        ]

        if spec.satisfies("@7:"):
            # use stage dir instead of /tmp
            mkdir(join_path(self.stage.path, "tmp"))
            arguments.append("--tmpdir=%s" % join_path(self.stage.path, "tmp"))

        if spec.satisfies("@10.1:"):
            arguments.append("--installpath=%s" % prefix)  # Where to install
        else:
            arguments.append("--verbose")  # Verbose log file
            arguments.append("--toolkitpath=%s" % prefix)  # Where to install

        install_shell(*arguments)

        try:
            os.remove("/tmp/cuda-installer.log")
        except OSError:
            pass

    @when("@13:")
    def install(self, spec, prefix):
        apps = {"nsight_compute": "nsight-compute", "nsight_systems": "nsight-systems"}
        for component in sorted(os.listdir(self.stage.source_path)):
            src = join_path(self.stage.source_path, component)
            if not os.path.isdir(src):
                continue
            if component in apps:
                install_tree(src, join_path(prefix, apps[component]))
                continue
            files = [f for f in os.listdir(src) if not os.path.isdir(join_path(src, f))]
            if files:
                docdir = join_path(prefix.share.doc.cuda, component)
                mkdirp(docdir)
                for f in files:
                    install(join_path(src, f), docdir)
            install_tree(src, prefix, ignore=lambda path: path in files)
        symlink("lib", prefix.lib64)

        for exe in (
            "nsight-compute/ncu",
            "nsight-compute/ncu-ui",
            "nsight-systems/bin/nsys",
            "nsight-systems/bin/nsys-ui",
        ):
            if os.path.exists(join_path(prefix, exe)):
                symlink(join_path("..", exe), join_path(prefix.bin, os.path.basename(exe)))

        pc_files = glob(join_path(prefix, "pkg-config", "*.pc"))
        if pc_files:
            filter_file(r"^cudaroot=.*", f"cudaroot={prefix}", *pc_files)
            filter_file(r"\$\{cudaroot\}/targets/[^/]+/", "${cudaroot}/", *pc_files)
            mkdirp(prefix.lib.pkgconfig)
            for pc_file in pc_files:
                os.rename(pc_file, join_path(prefix.lib.pkgconfig, os.path.basename(pc_file)))
            os.rmdir(join_path(prefix, "pkg-config"))

    # clang@22: rejects host-only deduction guides in CUDA mode. Backport
    # https://github.com/NVIDIA/cccl/pull/7904 (fixed in cuda@13.4).
    @run_after("install", when="@13.1:13.3")
    def fix_cccl_string_view_deduction_guides(self):
        filter_file(
            r"^_CCCL_HOST (basic_string_view\(::std::)",
            r"\1",
            join_path(self.prefix.include, "cccl", "cuda", "std", "string_view"),
        )

    @property
    def libs(self):
        libs = find_libraries("libcudart", root=self.prefix, shared=True, recursive=True)

        filtered_libs = []
        # CUDA 10.0 provides Compatability libraries for running newer versions
        # of CUDA with older drivers. These do not work with newer drivers.
        for lib in libs:
            parts = lib.split(os.sep)
            if "compat" not in parts and "stubs" not in parts:
                filtered_libs.append(lib)
        return LibraryList(filtered_libs)

    # Avoid binding stub libraries by absolute path
    non_bindable_shared_objects = ["stubs"]

    # contains precompiled binaries without rpaths
    unresolved_libraries = ["*"]
