# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Gtk4(MesonPackage):
    """GTK 4 is a cross-platform widget toolkit for graphical applications."""

    homepage = "https://www.gtk.org/"
    url = "https://download.gnome.org/sources/gtk/4.24/gtk-4.24.2.tar.xz"

    license("LGPL-2.1-or-later")

    version("4.24.2", sha256="05561abc25d1b1400136bf79ab68830cb4b053d1922ae97e551b3f19755bf3cb")
    patch("udmabuf-test-fallback.patch", when="@=4.24.2")

    variant("x11", default=True, when="platform=linux", description="Build the GDK X11 backend")
    variant(
        "wayland", default=True, when="platform=linux", description="Build the GDK Wayland backend"
    )
    variant("gstreamer", default=True, description="Build the GStreamer media backend")
    variant("vulkan", default=True, description="Build the Vulkan renderer")
    variant("introspection", default=True, description="Generate GObject introspection data")
    variant(
        "cups", default=False, when="platform=linux", description="Build the CUPS print backend"
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("meson@1.8:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python", type="build")
    depends_on("gettext", type="build")
    depends_on("glib@2.89.3:")
    depends_on("gobject-introspection@1.84:", when="+introspection", type="build")
    depends_on("glib+introspection", when="+introspection")
    depends_on("pango@1.58:")
    depends_on("cairo@1.18.2:+gobject+pdf")
    depends_on("fribidi@1.0.6:")
    depends_on("harfbuzz@8.4:")
    depends_on("gdk-pixbuf@2.30:")
    depends_on("graphene@1.10:")
    depends_on("libpng")
    depends_on("libtiff")
    depends_on("jpeg")
    depends_on("libepoxy@1.4:")
    depends_on("libdrm", when="platform=linux", type="build")
    depends_on("shared-mime-info", type="run")
    depends_on("shared-mime-info", when="platform=linux", type="build")  # update-mime-database
    depends_on("cups@2:", when="+cups")
    for plat in ["linux", "darwin", "freebsd"]:
        depends_on("iso-codes", when=f"platform={plat}", type=("build", "run"))

    conflicts("+gstreamer", when="platform=windows", msg="Requires GStreamer Direct3D12")

    with when("+x11"):
        depends_on("cairo+X")
        depends_on("pango+X")
        depends_on("libepoxy+glx")
        depends_on("fontconfig")
        depends_on("libx11")
        depends_on("libxcursor")
        depends_on("libxdamage")
        depends_on("libxext")
        depends_on("libxfixes")
        depends_on("libxi")
        depends_on("libxinerama")
        depends_on("libxrandr@1.2.99:")
        depends_on("libxrender")

    with when("+wayland"):
        depends_on("libepoxy+egl")
        depends_on("libxkbcommon@0.2:")
        depends_on("wayland@1.24:")
        depends_on("wayland-protocols@1.48:", type="build")

    with when("+gstreamer"):
        depends_on("gstreamer@1.28:")
        depends_on("gst-plugins-base@1.28:+gl")
        depends_on("gst-plugins-bad@1.28:")
        depends_on("gst-plugins-good@1.28:+vpx", type="run")

    with when("+vulkan"):
        depends_on("vulkan-loader@1.3:")
        depends_on("shaderc", type="build")

    def meson_args(self):
        args = [
            "-Dbuild-demos=false",
            "-Dbuild-examples=false",
            "-Dbuild-tests=false",
            f"-Dbuild-testsuite={str(self.run_tests).lower()}",
            f"-Dprint-cups={'enabled' if '+cups' in self.spec else 'disabled'}",
        ]
        if self.spec.satisfies("platform=linux"):
            args.extend(
                [
                    f"-Dx11-backend={str('+x11' in self.spec).lower()}",
                    f"-Dwayland-backend={str('+wayland' in self.spec).lower()}",
                ]
            )
        return args + [
            f"-Dmedia-gstreamer={'enabled' if '+gstreamer' in self.spec else 'disabled'}",
            f"-Dvulkan={'enabled' if '+vulkan' in self.spec else 'disabled'}",
            f"-Dintrospection={'enabled' if '+introspection' in self.spec else 'disabled'}",
        ]

    def setup_run_environment(self, env):
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
        if "+introspection" in self.spec:
            env.prepend_path("GI_TYPELIB_PATH", self.prefix.lib.join("girepository-1.0"))

    def setup_dependent_build_environment(self, env, dependent_spec):
        self.setup_run_environment(env)

    def setup_dependent_run_environment(self, env, dependent_spec):
        self.setup_run_environment(env)
