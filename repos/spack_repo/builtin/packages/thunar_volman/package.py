# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class ThunarVolman(AutotoolsPackage):
    """Thunar extension  which enables automatic management of removable drives and media."""

    homepage = "https://docs.xfce.org/xfce/thunar/thunar-volman"
    url = "https://archive.xfce.org/xfce/4.18/src/thunar-volman-4.18.0.tar.bz2"

    maintainers("teaguesterling")

    license("GPLv2", checked_by="teaguesterling")

    version(
        "4.20.0",
        sha256="b0dad852959b515b8fbfd1ed552e362340347d26d5246e7f1b973027131eb1da",
        url="https://archive.xfce.org/src/xfce/thunar-volman/4.20/thunar-volman-4.20.0.tar.bz2",
    )
    version("4.18.0", sha256="93b75c7ffbe246a21f4190295acc148e184be8df397e431b258d0d676e87fc65")

    extends("thunar")

    # Base requirements
    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("intltool@0.39.0:", when="@:4.18", type="build")
    depends_on("gettext", when="@4.19:", type=("build", "link"))
    with default_args(type=("build", "link", "run")):
        depends_on("libxfce4util")
        depends_on("xfconf")
        depends_on("libxfce4ui")
        depends_on("exo")
        depends_on("libgudev")
        depends_on("glib@2:")
        depends_on("gtkplus@3:")
        with when("@4.19:"):
            depends_on("glib@2.72:")
            depends_on("libxfce4ui@4.16:")
        with when("@4.18.0:"):
            depends_on("glib@2.66:")
            depends_on("gtkplus@3.24:")
            depends_on("libgudev@145:")
