# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Gstreamer(MesonPackage):
    """Core GStreamer multimedia libraries, plugins, and command-line tools."""

    homepage = "https://gstreamer.freedesktop.org/"
    url = "https://gstreamer.freedesktop.org/src/gstreamer/gstreamer-1.28.9.tar.xz"

    license("LGPL-2.1-or-later")

    version("1.28.9", sha256="6dbf744f583131a34845cc641e803843766a9ba80ce00378a9043fd6d8d5fb38")

    variant("introspection", default=True, description="Build GObject introspection data")

    depends_on("c", type="build")
    depends_on("meson@1.4:", type="build")
    depends_on("bison", type="build")
    depends_on("flex", type="build")
    depends_on("gettext", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python@3:", type="build")
    depends_on("glib@2.64:")
    depends_on("glib+introspection", when="+introspection")
    depends_on("gobject-introspection", when="+introspection", type="build")

    def meson_args(self):
        return [
            "-Dbash-completion=disabled",
            "-Dbenchmarks=disabled",
            "-Ddoc=disabled",
            "-Dexamples=disabled",
            "-Dlibdw=disabled",
            "-Dlibunwind=disabled",
            "-Dnls=enabled",
            "-Dptp-helper=disabled",
            "-Dtests=disabled",
            "-Dtools=enabled",
            ("-Dintrospection=" + ("enabled" if "+introspection" in self.spec else "disabled")),
        ]

    def setup_run_environment(self, env):
        env.prepend_path("GST_PLUGIN_PATH_1_0", self.prefix.lib.join("gstreamer-1.0"))
        if "+introspection" in self.spec:
            env.prepend_path("GI_TYPELIB_PATH", self.prefix.lib.join("girepository-1.0"))
