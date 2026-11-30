# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Appstream(MesonPackage):
    """Read, write and validate AppStream software metadata."""

    homepage = "https://www.freedesktop.org/software/appstream/"
    url = "https://www.freedesktop.org/software/appstream/releases/AppStream-1.2.3.tar.xz"

    license("LGPL-2.1-or-later")

    version("1.2.3", sha256="8daa01a4d66c73f036aa92af9bf76abfe8408eaa76fcda6ca54fa8ef5b93ed17")

    conflicts("platform=windows")

    depends_on("c", type="build")
    depends_on("meson@1.0:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("gettext", type="build")
    depends_on("gperf", type="build")
    depends_on("itstool", type="build")
    depends_on("py-gi-docgen@2021.1:", type="build")
    depends_on("python", type="build")
    depends_on("gobject-introspection@1.56:", type="build")
    depends_on("bash-completion@2.0:", type="build")
    depends_on("docbook-xsl@1.79.2:", type="build")
    depends_on("libxslt", type="build")
    depends_on("glib@2.62:")
    depends_on("curl@7.62:")
    depends_on("libxml2@2.9:")
    depends_on("libfyaml@0.8:")
    depends_on("libxmlb@0.3.14:")
    depends_on("snowball")
    depends_on("zstd")
    depends_on("systemd", when="platform=linux")
    depends_on("wayland@1.15:", when="platform=linux", type=("build", "link", "run"))

    def patch(self):
        stylesheet = self.spec["docbook-xsl"].prefix.manpages.join("docbook.xsl")
        filter_file(
            "http://docbook.sourceforge.net/release/xsl-ns/current/manpages/docbook.xsl",
            stylesheet,
            "docs/meson.build",
            string=True,
        )

    def setup_build_environment(self, env):
        env.prepend_path("PKG_CONFIG_PATH", self.spec["py-gi-docgen"].prefix.share.pkgconfig)

    def meson_args(self):
        systemd = "true" if self.spec.satisfies("platform=linux") else "false"
        return [f"-Dsystemd={systemd}"]
