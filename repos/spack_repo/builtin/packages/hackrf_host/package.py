# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class HackrfHost(CMakePackage):
    """Software for HackRF, a low cost, open source Software Defined
    Radio platform."""

    homepage = "https://greatscottgadgets.com/hackrf/"
    url = "https://github.com/mossmann/hackrf/archive/v2018.01.1.tar.gz"

    maintainers("aweits")

    root_cmakelists_dir = "host"

    license("GPL-2.0-only")

    version(
        "2026.01.3",
        sha256="d2b76a1115d9b4df648c29efb2f3c8e80009b7cf9a8adf37abbfdba72101b086",
        url="https://github.com/greatscottgadgets/hackrf/releases/download/v2026.01.3/hackrf-2026.01.3.tar.xz",
    )
    version("2018.01.1", sha256="84dbb5536d3aa5bd6b25d50df78d591e6c3431d752de051a17f4cb87b7963ec3")

    depends_on("c", type="build")  # generated

    depends_on("cmake@2.8.12:", type="build")
    depends_on("cmake@3.10:", when="@2026.01.1:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("libusb@1.0.18:")
    depends_on("fftw@3.3.5: precision=float")

    def cmake_args(self):
        if self.spec.satisfies("@2026.01.1: platform=linux"):
            return [self.define("UDEV_RULES_PATH", join_path(self.prefix.lib, "udev", "rules.d"))]
        return []
