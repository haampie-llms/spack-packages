# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import meson
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Powertop(AutotoolsPackage, MesonPackage):
    """Powertop is a Linux tool to diagnose issues with power consumption
    and power management"""

    homepage = "https://github.com/fenrus75/powertop"
    url = "https://github.com/fenrus75/powertop/archive/refs/tags/v2.16.1.tar.gz"

    license("GPL-2.0-only")

    build_system(
        conditional("autotools", when="@:2.16.0"),
        conditional("meson", when="@2.16.1:"),
        default="meson",
    )

    version("2.16.1", sha256="73d5e96d992ed7f040e17c6c9130deebcf42c38990711840981c7afac6f7832f")
    version(
        "2.9",
        sha256="aa7fb7d8e9a00f05e7d8a7a2866d85929741e0d03a5bf40cab22d2021c959250",
        url="https://01.org/sites/default/files/downloads/powertop/powertop-v2.9.tar.gz",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("libnl")
    depends_on("ncurses", type="link")
    depends_on("libtracefs", when="@2.16:")

    with when("build_system=meson"):
        depends_on("meson@0.56:", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("gettext", type="build")
        depends_on("pciutils+shared")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("PATH", self.prefix.sbin)


class MesonBuilder(meson.MesonBuilder):
    def meson_args(self):
        return ["-Dbindir=sbin"]
