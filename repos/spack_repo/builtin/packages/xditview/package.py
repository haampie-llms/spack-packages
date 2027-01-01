# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class Xditview(AutotoolsPackage, XorgPackage):
    """xditview displays ditroff output on an X display."""

    homepage = "https://gitlab.freedesktop.org/xorg/app/xditview"
    xorg_mirror_path = "app/xditview-1.0.4.tar.gz"

    license("X11")

    version("1.0.7", sha256="2fdc4985711c6b8307683c2cfef79d3cebd2f1c8fa2e5ba900a9a11493d5d8dc")
    version("1.0.6", sha256="2b158cdc3b3eb63a9ba2cc2c31908ab9bd3bc834b2f01f1792a30690229237dd")
    version("1.0.5", sha256="67c4522a24dd7e8762ae458fe216c5bddc12101af295e78c19ff7313fa8cbfad")
    version("1.0.4", sha256="73ad88cfc879edcc6ede65999c11d670da27575388126795d71f3ad60286d379")

    depends_on("c", type="build")  # generated

    depends_on("libxaw")
    depends_on("libxmu")
    depends_on("libxt")
    depends_on("libx11")
    depends_on("libxft", when="@1.0.7:")
    depends_on("libxrender", when="@1.0.7:")
    depends_on("fontconfig", when="@1.0.7:")

    depends_on("pkgconfig", type="build")
    depends_on("util-macros", type="build")

    def configure_args(self):
        args = [f"--with-appdefaultdir={self.prefix.share.X11.join('app-defaults')}"]
        return args

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("XFILESEARCHPATH", self.prefix.share.X11.join("app-defaults/%N"))
