# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Opencolorio(CMakePackage):
    """OpenColorIO (OCIO) is a complete color management solution geared towards motion
    picture production with an emphasis on visual effects and computer animation."""

    homepage = "https://opencolorio.readthedocs.io"
    git = "https://github.com/AcademySoftwareFoundation/OpenColorIO"
    url = (
        "https://github.com/AcademySoftwareFoundation/OpenColorIO/archive/refs/tags/v2.4.0.tar.gz"
    )
    license("Apache-2.0")

    version("2.4.0", sha256="0ff3966b9214da0941b2b1cbdab3975a00a51fc6f3417fa860f98f5358f2c282")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    # Core dependencies
    depends_on("cmake@3.14:", type="build")
    depends_on("expat@2.4.1:")
    depends_on("yaml-cpp@0.6.3:")
    depends_on("imath@3.1.1:")
    depends_on("pystring@1.1.3:")
    depends_on("zlib-api")
    depends_on("minizip-ng@3.0.6:")

    # Optional dependencies
    variant("apps", default=True, description="Build the command-line apps")
    depends_on("lcms@2.2:", when="+apps")
    depends_on("openexr@3.0.5:", when="+apps")

    variant("python", default=False, description="Build python bindings")
    extends("python", when="+python")
    depends_on("py-pybind11@2.9.2:", when="+python", type=("build", "run"))

    def cmake_args(self):
        return [
            self.define("OCIO_INSTALL_EXT_PACKAGES", "NONE"),
            self.define_from_variant("OCIO_BUILD_APPS", "apps"),
            self.define_from_variant("OCIO_BUILD_PYTHON", "python"),
            self.define("CMAKE_INSTALL_LIBDIR", "lib"),
            self.define("OCIO_BUILD_TESTS", self.run_tests),
            self.define("OCIO_BUILD_GPU_TESTS", False),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_OpenGL", True),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_GLEW", True),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_GLUT", True),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_OpenImageIO", True),
        ]
