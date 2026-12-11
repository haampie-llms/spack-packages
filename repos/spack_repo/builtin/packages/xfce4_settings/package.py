# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Xfce4Settings(AutotoolsPackage):
    """Daemon, manager, and editor to centralize the configuration management for XFCE4"""

    homepage = "https://docs.xfce.org/xfce/xfce4-settings/start"
    url = "https://archive.xfce.org/xfce/4.16/src/xfce4-settings-4.16.0.tar.bz2"
    list_url = "https://archive.xfce.org/xfce/"
    list_depth = 2

    maintainers("teaguesterling")

    license("GPLv2", checked_by="teaguesterling")

    version(
        "4.20.5",
        sha256="a5fbe0e511cce29d603320ade575ad4001bd570e60f37760233237ba478affe8",
        url="https://archive.xfce.org/src/xfce/xfce4-settings/4.20/xfce4-settings-4.20.5.tar.bz2",
    )
    version("4.18.0", sha256="ed3f75837cb33cd694610fc87cd569c4782b7ac4e099143a3dbe8fff1f1c6a9d")
    version("4.16.0", sha256="67a1404fc754c675c6431e22a8fe0e5d79644fdfadbfe25a4523d68e1442ddc2")

    variant(
        "introspection",
        default=True,
        description="Build with gobject-introspection support",
        when="@:4.18",
    )
    variant("libxcursor", default=True, description="Build with Xcursor support")
    variant("libnotify", default=True, description="Build with libnotify support")

    # Base requirements
    with default_args(type=("build", "link", "run")):
        depends_on("xfconf")
        depends_on("libxfce4ui")
        depends_on("garcon")
        depends_on("exo")
        depends_on("dbus-glib", when="@:4.18")
        depends_on("libxi")
        depends_on("libxrandr")
        depends_on("libxcursor", when="+libxcursor")
        depends_on("libnotify", when="+libnotify")
        with when("@:4.18 +introspection"):
            depends_on("libxfce4util+introspection")
            depends_on("libxfce4ui+introspection")
            depends_on("gobject-introspection")

    depends_on("c", type="build")
    depends_on("intltool@0.39.0:", when="@:4.18", type="build")
    depends_on("gettext", when="@4.20:", type=("build", "link"))
    depends_on("pkgconfig", when="@4.20:", type="build")
    depends_on("inputproto@1.4:", when="@4.20:", type="build")
    depends_on("libxml2", when="@4.19:", type="build")  # xmllint
    with default_args(type=("build", "link", "run")):
        with when("@4.20:"):
            depends_on("exo@4.18:")
            depends_on("fontconfig@2.6:")
            depends_on("garcon@4.18:")
            depends_on("glib@2.72:")
            depends_on("gtkplus@3.24:")
            depends_on("libnotify@0.7.8:", when="+libnotify")
            depends_on("libx11@1.6.7:")
            depends_on("libxcursor@1.1:", when="+libxcursor")
            depends_on("libxext@1:")
            depends_on("libxfce4ui@4.19.5:")
            depends_on("libxfce4util@4.18:")
            depends_on("libxi@1.2:")
            depends_on("libxrandr@1.5:")
            depends_on("xfconf@4.19.3:")
        with when("@4.18.0:"):
            depends_on("glib@2.66:")
            depends_on("gobject-introspection@1.66:", when="+introspection")
        with when("@4.16.0:"):
            depends_on("glib@2.50:")
            depends_on("gobject-introspection@1.60:", when="+introspection")

    def configure_args(self):
        args = self.enable_or_disable("libnotify")
        if self.spec.satisfies("@4.20:"):
            args.extend(["--enable-x11", "--disable-wayland"])
            args += self.enable_or_disable("xcursor", variant="libxcursor")
        else:
            args += self.enable_or_disable("libxcursor")
            args += self.enable_or_disable("introspection")
        return args
