# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import glob
import os

from spack.package import (
    BuilderWithDefaults,
    EnvironmentModifications,
    PackageBase,
    Prefix,
    Spec,
    build_system,
    depends_on,
    extends,
    register_builder,
    when,
)


class OctavePackage(PackageBase):
    """Specialized class for Octave packages. See
    https://www.gnu.org/software/octave/doc/v4.2.0/Installing-and-Removing-Packages.html
    for more information.
    """

    # To be used in UI queries that require to know which
    # build-system class we are using
    build_system_class = "OctavePackage"
    #: Legacy buildsystem attribute used to deserialize and install old specs
    default_buildsystem = "octave"

    build_system("octave")

    with when("build_system=octave"):
        extends("octave")
        depends_on("gmake", type="build")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        for packinfo in sorted(glob.glob(os.path.join(self.prefix, "*", "packinfo"))):
            package_dir = os.path.dirname(packinfo)
            env.append_path("OCTAVE_PATH", package_dir)
            for arch_dir in sorted(glob.glob(os.path.join(package_dir, "*-api-v*"))):
                env.append_path("OCTAVE_PATH", arch_dir)


@register_builder("octave")
class OctaveBuilder(BuilderWithDefaults):
    """The octave builder provides the following phases that can be overridden:

    1. :py:meth:`~.OctaveBuilder.install`
    """

    phases = ("install",)

    #: Names associated with package methods in the old build-system format
    package_methods = ()

    #: Names associated with package attributes in the old build-system format
    package_attributes = ()

    def install(self, pkg: OctavePackage, spec: Spec, prefix: Prefix) -> None:
        """Install the package from the archive file"""
        # The default list is in the home directory, and pkg removes the files of packages listed
        # there when they are installed again, including those in other prefixes.
        package_list = os.path.join(self.pkg.stage.path, "octave_packages")
        pkg.module.octave(
            "--quiet",
            "--norc",
            "--built-in-docstrings-file=/dev/null",
            "--texi-macros-file=/dev/null",
            "--eval",
            "pkg prefix %s %s; pkg local_list %s; pkg install -nodeps %s"
            % (prefix, prefix, package_list, self.pkg.stage.archive_file),
        )

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # octave does not like those environment variables to be set:
        env.unset("CC")
        env.unset("CXX")
        env.unset("FC")
