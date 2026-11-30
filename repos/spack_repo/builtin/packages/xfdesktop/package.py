# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Xfdesktop(AutotoolsPackage):
    """Xfdesktop is a desktop manager for the Xfce Desktop Environment."""

    homepage = "https://docs.xfce.org/xfce/xfdesktop/start"
    url = "https://archive.xfce.org/xfce/4.16/src/xfdesktop-4.16.0.tar.bz2"
    list_url = "https://archive.xfce.org/xfce/"
    list_depth = 2

    maintainers("teaguesterling")

    license("GPLv2", checked_by="teaguesterling")  # https://wiki.xfce.org/licenses/audit

    version(
        "4.20.3",
        sha256="165a986bb2f6efa25a3829f01ab6e9e92fe1b82dad141844adc18eb05f8d5c38",
        url="https://archive.xfce.org/src/xfce/xfdesktop/4.20/xfdesktop-4.20.3.tar.bz2",
    )
    version("4.18.0", sha256="661783e7e6605459926d80bca46d25ce2197c221456457a863ea9d0252120d14")
    version("4.16.0", sha256="934ba5affecff21e62d9fac1dd50c50cd94b3a807fefa5f5bff59f3d6f155bae")

    variant("libnotify", default=True, description="Build with libnotify support")
    variant("thunarx", default=False, description="Build with thunarx support")  # TODO

    # Base requirements
    depends_on("c", type="build")
    depends_on("intltool@0.35.0:", when="@:4.18", type="build")
    depends_on("gettext", when="@4.20:", type=("build", "link"))
    depends_on("pkgconfig", when="@4.20:", type="build")
    with default_args(type=("build", "link", "run")):
        depends_on("xfconf")
        depends_on("libxfce4ui")
        depends_on("libwnck", when="@:4.18")
        depends_on("exo")
        depends_on("garcon")
        depends_on("glib@2:")
        depends_on("gtkplus@3:")

        depends_on("libnotify", when="+libnotify")

        with when("@4.20:"):
            depends_on("cairo@1.16:")
            depends_on("glib@2.72:")
            depends_on("libx11@1.6.7:")
            depends_on("libxfce4ui@4.18:")
            depends_on("libxfce4util@4.13:")
            depends_on("libxfce4windowing@4.19.8:")
            depends_on("libyaml@0.2.5:")
            depends_on("xfconf@4.19.3:")
            depends_on("thunar@4.17.10:", when="+thunarx")

        with when("@4.18.0:"):
            depends_on("glib@2.66:")
            depends_on("gtkplus@3.24:")
        with when("@4.16.0:"):
            depends_on("glib@2.50:")
            depends_on("gtkplus@3.22:")

    def configure_args(self):
        if self.spec.satisfies("@4.20:"):
            args = ["--enable-x11", "--disable-wayland"]
            args += self.enable_or_disable("notifications", variant="libnotify")
            args += self.enable_or_disable("thunarx")
            return args
        return self.enable_or_disable("libnotify")
