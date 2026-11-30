# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Xfce4Session(AutotoolsPackage):
    """Session manager for Xfce4"""

    homepage = "https://docs.xfce.org/xfce/xfce4-session/start"
    url = "https://archive.xfce.org/xfce/4.16/src/xfce4-session-4.16.0.tar.bz2"
    list_url = "https://archive.xfce.org/xfce/"
    list_depth = 2

    maintainers("teaguesterling")

    license("GPLv2", checked_by="teaguesterling")  # https://wiki.xfce.org/licenses/audit

    version(
        "4.20.4",
        sha256="805c373378d080754d69dd2f20db95cdc066c89a4f024a41435ca0d66571c402",
        url="https://archive.xfce.org/src/xfce/xfce4-session/4.20/xfce4-session-4.20.4.tar.bz2",
    )
    version("4.18.0", sha256="38badb500b272012f494543a60a9c0563c381647cc95bed73b68aec0b0b89a7f")
    version("4.16.0", sha256="22f273f212481d71e0b5618c62710cd85f69aea74f5ea5c0093f7918b07d17b7")

    variant(
        "icon-themes",
        description="Default icon themes to include",
        default="hicolor",
        values=["hicolor", "adwaita"],
        multi=True,
    )

    with default_args(type=("build", "link", "run")):
        depends_on("libxfce4ui")
        depends_on("libwnck@3.10:")
        depends_on("dbus-glib", when="@:4.18")
        depends_on("iceauth")
        depends_on("perl-xml-parser", when="@:4.18")

    depends_on("intltool@0.39.0:", when="@:4.18", type="build")
    with when("@4.20:"):
        depends_on("c", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("gettext@0.19.8:", type=("build", "link"))

    with default_args(type=("build", "link", "run")):
        with when("@4.20:"):
            depends_on("glib@2.72:")
            depends_on("gtkplus@3.24:")
            depends_on("libice@1.0.10:")
            depends_on("libsm@1.2.3:")
            depends_on("libx11@1.6.7:")
            depends_on("libxfce4ui@4.18.4:")
            depends_on("libxfce4util@4.19.2:")
            depends_on("libxfce4windowing@4.19.2:")
            depends_on("xfconf@4.18:")
        with when("@4.18.0:"):
            depends_on("glib@2.66:")
        with when("@4.16.0:"):
            depends_on("glib@2.50:")

    with default_args(type="run"):
        depends_on("adwaita-icon-theme", when="icon-themes=adwaita")
        depends_on("hicolor-icon-theme", when="icon-themes=hicolor")

    def configure_args(self):
        args = [f"--with-xsession-prefix={self.prefix}"]
        if self.spec.satisfies("@4.20:"):
            args.extend(["--enable-x11", "--disable-wayland"])
        return args

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        self.add_xdg_dirs(env)

    def setup_dependent_run_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        self.add_xdg_dirs(env)

    def add_xdg_dirs(self, env):
        # Xfce4-session needs $prefix/etc/xdg in it XDG_CONFIG_DIRS
        env.append_path("XDG_CONFIG_DIRS", self.prefix.etc.xdg)
