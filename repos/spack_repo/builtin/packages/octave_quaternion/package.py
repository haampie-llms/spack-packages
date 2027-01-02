# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.octave import OctavePackage
from spack_repo.builtin.build_systems.sourceforge import SourceforgePackage

from spack.package import *


class OctaveQuaternion(OctavePackage, SourceforgePackage):
    """Quaternion package for GNU Octave,
    includes a quaternion class with overloaded operators."""

    homepage = "https://octave.sourceforge.io/quaternion/"
    sourceforge_mirror_path = "octave/quaternion-2.4.0.tar.gz"

    license("GPL-3.0-or-later")

    version("2.4.2", sha256="4bcb64743972693f04ed6d2fea4906b38a9353f1b80c6e6f2d0bc0f6f8cf3a07")
    version("2.4.0", sha256="4c2d4dd8f1d213f080519c6f9dfbbdca068087ee0411122b16e377e0f4641610")
    version("2.2.2", sha256="261d51657bc729c8f9fe915532d91e75e48dce2af2b298781e78cc93a5067cbd")

    extends("octave@3.8.0:")
    depends_on("octave@4.4.0:", type=("build", "run"), when="@2.4.1:")
    depends_on("octave@:5.2.0", type=("build", "run"), when="@:2.4.0")
