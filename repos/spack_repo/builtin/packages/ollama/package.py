# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import cmake, go
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.go import GoPackage

from spack.package import *


class Ollama(CMakePackage, GoPackage, CudaPackage):
    """Run Llama 2, Code Llama, and other models. Customize and create your own."""

    homepage = "https://ollama.com"
    git = "https://github.com/ollama/ollama.git"

    maintainers("teaguesterling", "brettviren")

    # Starting with 0.30, the way ollama integrates the llama server was changed,
    # and so now it must be built by the CMake included in ollama. That CMake
    # system will call the go builder automatically during its processing.
    # Before that, use the go system.
    build_system(
        conditional("cmake", when="@0.30:"),
        conditional("go", when="@:0.29"),
        default="cmake",
    )

    version(
        "0.40.21",
        sha256="ac88e3b5dfc3cd0c090dc4c0d340b6d31f57e117fad76c34d303f2790724a816",
        url="https://github.com/ollama/ollama/archive/e0e730131950d51c7a75b4381237212d9d1652e1.tar.gz",
    )
    version(
        "0.40.19",
        sha256="1a1390fe1b9ec198b2de586cb4771bb04f1e5d584040ca00bd6b23d2d775c27b",
        url="https://github.com/ollama/ollama/archive/8ae8acb81afba9c3c67adf08190964eb7d1207ef.tar.gz",
    )

    # Keep the existing git sources for older releases. The legacy Go builder
    # runs generation scripts that assume a git checkout.
    with default_args(no_cache=True):
        version("0.40.6", commit="2476d5ead197abe04629651028f83d48dc75d2b2")
        version("0.32.5", commit="eec8e0b9458b8a01be0c216a9cc53eefde24ef50")
        version("0.20.7", commit="8d0dcf4b6daf8d7833c8b55108e5b45063795e57")
        version("0.13.1", commit="5317202c38437867bc6c9ed21ffc5c949ab6794c")
        version("0.12.11", commit="c1149875234a51aa1e5e60b74f3807f5982c60fa")
        version("0.11.11", commit="92b96d54efd6b49322b7cf046f9a0dc16b00cd0a")
        version("0.10.1", commit="ff89ba90bc97e9f58b8378a664b904bbc94e6f26")
        version("0.9.6", commit="43107b15b9bcff51ef1c5391c273fd1a747f6d0a")
        version("0.8.0", commit="aa25aff10d1ccc6dd4e85952678d63946bdf89dc")
        version("0.7.1", commit="884d26093c80491a3fe07f606fc04851dc317199")
        version("0.6.8", commit="6a74bba7e7e19bf5f5aeacb039a1537afa3522a5")
        version("0.5.13", commit="7a01ad76143973199bd6965c13476d2d04f10f75")
        version("0.4.7", commit="5f8051180e3b9aeafc153f6b5056e7358a939c88")
        version("0.4.2", commit="d875e99e4639dc07af90b2e3ea0d175e2e692efb")
    # Submodule llm/llama.cpp
    with default_args(submodules=True, no_cache=True):
        version("0.3.9", commit="a1cef4d0a5f31280ea82b350605775931a6163cb")
        version("0.1.31", commit="dc011d16b9ff160c0be3829fc39a43054f0315d0")
        # This is the last verified non-preview version as of 20240413
        version("0.1.30", commit="756c2575535641f1b96d94b4214941b90f4c30c7")

    # b12734 is pinned by this release's LLAMA_CPP_VERSION.
    resource(
        name="llama-cpp",
        url="https://github.com/ggml-org/llama.cpp/archive/52f6e0247a5a7b0aecaa8e70ac128f6942899c4c.tar.gz",
        sha256="391aef0bfe3811e44c3958c9736cbcdf20c5892074e4d38a19c4636a9afac3b2",
        placement="spack-llama-cpp",
        when="@=0.40.19",
    )
    # b12973 is pinned by the 0.40.21 release's LLAMA_CPP_VERSION.
    resource(
        name="llama-cpp",
        url="https://github.com/ggml-org/llama.cpp/archive/59b716523f1ba73be12a9f0f51eb4c072b7fa523.tar.gz",
        sha256="2381af022e4637fdc6ae70826ced76b6f2b0fa109c9206c7c60e7cbb8a460bbe",
        placement="spack-llama-cpp",
        when="@=0.40.21",
    )
    patch("patch-staged-llama-cpp.patch", when="@=0.40.19,=0.40.21")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    license("MIT", checked_by="teaguesterling")

    depends_on("cmake@3.24:", type="build")
    depends_on("go", type="build")
    depends_on("go@1.22.0:", type="build", when="@0.1.29:")
    depends_on("go@1.22.5:", type="build", when="@0.3.6:")
    depends_on("go@1.22.8:", type="build", when="@0.4.0:")
    depends_on("go@1.23.4:", type="build", when="@0.5.2:")
    depends_on("go@1.24.0:", type="build", when="@0.5.13:")
    depends_on("go@1.24.1:", type="build", when="@0.12.10:")
    depends_on("go@1.26.0:", type="build", when="@0.23.1:")
    depends_on("go@1.26.10:", type="build", when="@0.40.19:")
    depends_on("go@1.26.11:", type="build", when="@0.40.21:")
    depends_on("git", type="build")

    depends_on("cuda@13", when="+cuda")


class CMakeBuilder(cmake.CMakeBuilder):
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        super().setup_build_environment(env)
        if self.spec.satisfies("@0.40.19:"):
            env.set("GOTOOLCHAIN", "local")

    def cmake_args(self):
        spec = self.spec
        args = [
            self.define("OLLAMA_VERSION", self.spec.version.string),
        ]

        if spec.satisfies("@=0.40.19,=0.40.21"):
            args.append(
                self.define(
                    "FETCHCONTENT_SOURCE_DIR_LLAMA_CPP",
                    join_path(self.pkg.stage.source_path, "spack-llama-cpp"),
                )
            )

        if spec.satisfies("+cuda"):
            cuda_prefix = self.spec["cuda"].prefix
            args += [
                self.define("CUDACXX", cuda_prefix.bin.nvcc),
                self.define("CUDA_LIB_DIR", cuda_prefix.lib),
                self.define("CMAKE_CUDA_ARCHITECTURES", self.spec.variants["cuda_arch"].value),
                self.define("OLLAMA_LLAMA_BACKENDS", "cuda_v13"),
            ]
            if spec.satisfies("@=0.40.19,=0.40.21"):
                args.append(self.define("CUDAToolkit_ROOT", cuda_prefix))

        return args


class GoBuilder(go.GoBuilder):
    phases = ("generate", "build", "install")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("+cuda"):
            # These variables are consumed by gen_linux.sh which is called by
            # "go generate".
            cuda_prefix = self.spec["cuda"].prefix
            env.set("CUDACXX", cuda_prefix.bin.nvcc)
            env.set("CUDA_LIB_DIR", cuda_prefix.lib)
            env.set("CMAKE_CUDA_ARCHITECTURES", self.spec.variants["cuda_arch"].value)

    @property
    def generate_args(self):
        """Arguments for ``go generate``."""
        return ["./..."]

    @property
    def build_args(self):
        """Arguments for ``go build``."""
        # Manually set the version embedded into the executable because it normally uses git tags
        # to determine this.
        ver = self.spec.version.string
        return [
            (
                f"-ldflags=-w -s -X=github.com/ollama/ollama/version.Version={ver}"
                f" -X=github.com/ollama/ollama/server.mode=release"
            )
        ]

    def generate(self, pkg, spec, prefix):
        """Runs ``go generate`` in the source directory"""
        with working_dir(self.build_directory):
            go("generate", *self.generate_args)
