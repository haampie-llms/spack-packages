# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Openimageio(CMakePackage):
    """Reading, writing, and processing images in a wide variety of file formats, using
    a format-agnostic API, aimed at VFX applications."""

    homepage = "https://openimageio.readthedocs.io"
    git = "https://github.com/AcademySoftwareFoundation/OpenImageIO"
    url = "https://github.com/AcademySoftwareFoundation/OpenImageIO/archive/refs/tags/v2.5.14.0.tar.gz"

    license("Apache-2.0")

    version("2.5.15.0", sha256="7779ef2c3d03c5ed95e13ff292de85c3f8cee301cd46baad0d2dc83c93bfe85c")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    # Core dependencies
    depends_on("cmake@3.15:", type="build")
    depends_on("boost+atomic+filesystem+thread+chrono@1.53:")
    depends_on("libtiff@4.0:")
    depends_on("openexr@3.1:")
    depends_on("libpng@1.6:")
    depends_on("zlib-api")
    depends_on("jpeg")
    depends_on("robin-map")
    depends_on("fmt@7:")

    # Optional dependencies
    variant("ffmpeg", default=False, description="Support video frames")
    depends_on("ffmpeg", when="+ffmpeg")

    variant("jpeg2k", default=False, description="Support for JPEG2000 format")
    depends_on("openjpeg", when="+jpeg2k")

    variant("python", default=False, description="Build python bindings")
    extends("python", when="+python")
    depends_on("py-numpy", when="+python", type=("build", "run"))
    depends_on("py-pybind11", when="+python", type=("build", "run"))

    variant("qt", default=False, description="Build qt viewer")
    depends_on("qt@5.6.0:+opengl", when="+qt")

    variant("ocio", default=False, description="Support video frames")
    depends_on("opencolorio@2.2:", when="+ocio")

    def url_for_version(self, version):
        if version >= Version("2"):
            return super().url_for_version(version)
        return f"https://github.com/AcademySoftwareFoundation/OpenImageIO/archive/refs/tags/Release-{version}.tar.gz"

    def cmake_args(self):
        args = [
            self.define_from_variant("USE_FFMPEG", "ffmpeg"),
            self.define_from_variant("USE_OPENJPEG", "jpeg2k"),
            self.define_from_variant("USE_PYTHON", "python"),
            self.define_from_variant("USE_QT", "qt"),
            self.define_from_variant("USE_OPENCOLORIO", "ocio"),
            self.define("BUILD_MISSING_DEPS", False),
            self.define("BUILD_MISSING_ROBINMAP", False),
            self.define("BUILD_MISSING_FMT", False),
            self.define("OpenImageIO_BUILD_TESTS", self.run_tests),
            self.define("BUILD_DOCS", False),
            self.define("USE_CCACHE", False),
        ]
        for pkg in (
            "BZIP2",
            "DCMTK",
            "FREETYPE",
            "GIF",
            "LIBHEIF",
            "LIBRAW",
            "NUKE",
            "OPENCV",
            "OPENVDB",
            "PTEX",
            "TBB",
            "WEBP",
        ):
            args.append(self.define(f"USE_{pkg}", False))
        return args
