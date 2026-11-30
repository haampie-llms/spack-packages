# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class I3(MesonPackage, AutotoolsPackage):
    """i3, improved tiling wm. i3 is a tiling window manager, completely
    written from scratch. The target platforms are GNU/Linux and BSD operating
    systems, our code is Free and Open Source Software (FOSS) under the BSD
    license. i3 is primarily targeted at advanced users and developers."""

    homepage = "https://i3wm.org/"
    url = "https://github.com/i3/i3/archive/4.14.1.tar.gz"

    license("BSD-3-Clause")

    version(
        "4.25.1",
        sha256="4a742bbe81b9e5ee6057f42a8e3c691d88894e93f1a5d81fe239128512ac05c0",
        url="https://i3wm.org/downloads/i3-4.25.1.tar.xz",
    )
    version("4.14.1", sha256="28d8102d656f17445a6e1523b12c1a730cc3925a520add1f75b56b9c842932f9")

    build_system(
        conditional("meson", when="@4.19:"),
        conditional("autotools", when="@:4.18"),
        default="meson",
    )

    depends_on("c", type="build")  # generated
    depends_on("pkgconfig", type="build")

    with when("build_system=autotools"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")

    with when("build_system=meson"):
        depends_on("meson@0.47.0:", type="build")
        depends_on("bash", type="build")
        depends_on("perl@5.10:", type=("build", "run"))
        depends_on("perl-anyevent-i3", type="run")
        depends_on("perl-json-xs", type="run")
        depends_on("libxcb")
        depends_on("xcb-util")
        depends_on("pcre2@10:")
        depends_on("glib")
        depends_on("cairo@1.14.4:")

    depends_on("libev")
    depends_on("startup-notification")
    depends_on("xcb-util-cursor")
    depends_on("xcb-util-keysyms")
    depends_on("xcb-util-wm")
    depends_on("xcb-util-xrm")
    depends_on("libxkbcommon")
    depends_on("yajl")
    depends_on("cairo+X")
    depends_on("pango+X")
