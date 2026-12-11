# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class GstPluginsBase(MesonPackage):
    """Essential GStreamer plugins and playback, video, audio, and GL libraries."""

    homepage = "https://gstreamer.freedesktop.org/"
    url = "https://gstreamer.freedesktop.org/src/gst-plugins-base/gst-plugins-base-1.28.9.tar.xz"

    license("LGPL-2.1-or-later")

    version("1.28.9", sha256="c1fda668b520e6aef763c0eb962c032c9fe52bce322e8b00c69b4e9e847bddc1")

    variant("gl", default=True, description="Build the GStreamer OpenGL integration")
    variant("introspection", default=True, description="Build GObject introspection data")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("meson@1.4:", type="build")
    depends_on("gettext", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python@3:", type="build")
    depends_on("gstreamer@=1.28.9", type=("build", "link", "run"))
    depends_on("gstreamer+introspection", when="+introspection")
    depends_on("gobject-introspection", when="+introspection", type="build")
    depends_on("glib@2.64:")
    depends_on("zlib-api")
    depends_on("liborc@0.4.34:")
    depends_on("libogg")
    depends_on("libvorbis")
    depends_on("opus")
    depends_on("pango@1.22:")
    depends_on("alsa-lib", when="platform=linux")
    depends_on("jpeg", when="+gl")
    depends_on("libpng", when="+gl")

    with when("+gl platform=linux"):
        depends_on("libdrm@2.4.98:")
        depends_on("libx11")
        depends_on("libxcb")
        depends_on("libxext")
        depends_on("mesa+egl+glx+opengl")
        depends_on("wayland@1.11:")
        depends_on("wayland-protocols@1.15:", type="build")

    def meson_args(self):
        linux = self.spec.satisfies("platform=linux")
        linux_gl = self.spec.satisfies("+gl platform=linux")
        gl = "enabled" if "+gl" in self.spec else "disabled"

        args = [
            f"-Dalsa={'enabled' if linux else 'disabled'}",
            "-Dcdparanoia=disabled",
            "-Ddoc=disabled",
            f"-Ddrm={'enabled' if linux_gl else 'disabled'}",
            "-Dexamples=disabled",
            f"-Dgl={gl}",
            "-Dgl_api=opengl",
            "-Dgl-graphene=disabled",
            f"-Dgl-jpeg={gl}",
            f"-Dgl-png={gl}",
            f"-Dintrospection={'enabled' if '+introspection' in self.spec else 'disabled'}",
            "-Diso-codes=disabled",
            "-Dlibvisual=disabled",
            "-Dnls=enabled",
            "-Dogg=enabled",
            "-Dopus=enabled",
            "-Dorc=enabled",
            "-Dpango=enabled",
            "-Dqt5=disabled",
            "-Dtests=disabled",
            "-Dtheora=disabled",
            "-Dtools=enabled",
            "-Dtremor=disabled",
            "-Dvorbis=enabled",
            f"-Dx11={'enabled' if linux_gl else 'disabled'}",
            "-Dxi=disabled",
            f"-Dxshm={'enabled' if linux_gl else 'disabled'}",
            "-Dxvideo=disabled",
        ]
        if linux_gl:
            args.extend(
                [
                    "-Dgl_platform=egl,glx",
                    "-Dgl_winsys=x11,wayland,egl,surfaceless",
                ]
            )
        return args

    def setup_run_environment(self, env):
        env.prepend_path("GST_PLUGIN_PATH_1_0", self.prefix.lib.join("gstreamer-1.0"))
        if "+introspection" in self.spec:
            env.prepend_path("GI_TYPELIB_PATH", self.prefix.lib.join("girepository-1.0"))
