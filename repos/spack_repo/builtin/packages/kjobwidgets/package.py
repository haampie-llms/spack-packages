# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.python import PythonExtension

from spack.package import *


class Kjobwidgets(CMakePackage, PythonExtension):
    """KDE Frameworks Qt widgets for displaying the progress of jobs."""

    homepage = "https://invent.kde.org/frameworks/kjobwidgets"
    url = "https://download.kde.org/stable/frameworks/6.32/kjobwidgets-6.32.0.tar.xz"

    license("LGPL-2.0-only AND LGPL-2.0-or-later AND LGPL-2.1-or-later")

    version("6.32.0", sha256="98eaee2846181b82b357067db00ac65e3bcf02c11322bb636aa6021a6eb65dd2")

    variant("python", default=True, when="platform=linux", description="Build the Python bindings")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-tools@6.10: +linguist", type="build")
    depends_on("qt-base@6.10: +gui +widgets")
    depends_on("qt-base +dbus", when="platform=linux")
    depends_on("kcoreaddons@6.32:")
    depends_on("knotifications@6.32:")
    depends_on("kwidgetsaddons@6.32:")

    with when("+python"):
        extends("python@3.9:", type=("build", "link", "run"))
        depends_on("py-pyside6@6.10:", type=("build", "link", "run"))
        depends_on("llvm+clang", type="build")
        depends_on("py-build", type="build")
        depends_on("py-setuptools", type="build")
        depends_on("py-wheel", type="build")
        depends_on("kcoreaddons +python")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kjobwidgets-{version}.tar.xz"

    def patch(self):
        if "+python" in self.spec:
            module_link = "target_link_libraries(${bindings_library} PRIVATE KF6::JobWidgets)"
            binding_header = (
                "target_include_directories(${bindings_library} PRIVATE "
                '"${KCOREADDONS_PYTHON_INCLUDE_DIR}")'
            )
            updated_module = f"{module_link}\n{binding_header}"
            filter_file(module_link, updated_module, "python/CMakeLists.txt", string=True)

    def cmake_args(self):
        args = [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("BUILD_PYTHON_BINDINGS", "+python" in self.spec),
        ]
        if "+python" in self.spec:
            python = self.spec["python"].package
            site_packages = join_path(self.spec["py-pyside6"].prefix, python.platlib)
            args.extend(
                [
                    self.define("Python_EXECUTABLE", python.command.path),
                    self.define("Python3_EXECUTABLE", python.command.path),
                    self.define(
                        "KCOREADDONS_PYTHON_INCLUDE_DIR",
                        self.spec["kcoreaddons"].prefix.include.PySide6.KCoreAddons,
                    ),
                    self.define(
                        "PySide6_DIR", join_path(site_packages, "PySide6/lib/cmake/PySide6")
                    ),
                    self.define(
                        "Shiboken6_DIR", join_path(site_packages, "shiboken6/lib/cmake/Shiboken6")
                    ),
                ]
            )
        return args

    def setup_build_environment(self, env):
        if "+python" in self.spec:
            env.prepend_path(
                "TYPESYSTEMPATH", self.spec["kcoreaddons"].prefix.share.PySide6.typesystems
            )

    def setup_run_environment(self, env):
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
