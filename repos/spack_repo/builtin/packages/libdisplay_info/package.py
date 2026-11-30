# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class LibdisplayInfo(MesonPackage):
    """EDID and DisplayID library"""

    homepage = "https://emersion.pages.freedesktop.org/libdisplay-info/"
    url = "https://gitlab.freedesktop.org/emersion/libdisplay-info/-/archive/0.2.0/libdisplay-info-0.2.0.tar.bz2"

    maintainers("teaguesterling")

    license("MIT", checked_by="teaguesterling")

    version(
        "0.4.0",
        sha256="43b180baa143e2035654759d84e2b2f5ee77d5fe817c423838c7fe59c0d68459",
        url="https://gitlab.freedesktop.org/emersion/libdisplay-info/-/releases/0.4.0/downloads/libdisplay-info-0.4.0.tar.xz",
    )
    version("0.2.0", sha256="f6cf2ddbba3753ae38de5113d1fcb8fab977dfaf5fb07b38cd68d8482765e208")

    depends_on("c", type="build")
    with default_args(type="build"):
        depends_on("meson@0.57:", when="@0.4:")
        depends_on("hwdata@0.392:")
        depends_on("python")
