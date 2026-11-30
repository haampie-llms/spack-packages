# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Ffmpegthumbnailer(CMakePackage):
    """Generate thumbnail images from video files using FFmpeg."""

    homepage = "https://github.com/dirkvdb/ffmpegthumbnailer"
    url = "https://github.com/dirkvdb/ffmpegthumbnailer/archive/refs/tags/v2.4.2.tar.gz"

    license("GPL-2.0-or-later")

    version("2.4.2", sha256="56816a9e3f9fc2a86d37cbc970933f826937ddc4e48733748085ca72ffa776d6")

    with default_args(type="build"):
        depends_on("c")
        depends_on("cxx")
        depends_on("cmake@3.12:")
        depends_on("pkgconfig")

    depends_on("ffmpeg@6.1:+shared")
    depends_on("jpeg")
    depends_on("libpng")

    def cmake_args(self):
        return [self.define("ENABLE_TESTS", self.run_tests)]
