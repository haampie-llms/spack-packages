# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.ruby import RubyPackage

from spack.package import *


class RubyTerminalTable(RubyPackage):
    """Simple, feature rich ascii table generation library"""

    homepage = "https://github.com/tj/terminal-table"
    url = "https://github.com/tj/terminal-table/archive/v1.8.0.tar.gz"

    license("MIT")

    version("4.1.0", sha256="5e720900cda5f632d616a9b8d7163eb9d672633c37eccfe611714a230bb9ed88")
    version("1.8.0", sha256="69b8e157f5dc3f056b5242923ab3e729a16c6f893b3a5d540e71135a973e5fbe")

    depends_on("ruby-unicode-display-width@1.1.1:", type=("build", "run"))
    depends_on("ruby-unicode-display-width@:3", type=("build", "run"), when="@4:")
    depends_on("ruby-unicode-display-width@:2", type=("build", "run"), when="@3.0.1:3")
    depends_on("ruby-unicode-display-width@:1", type=("build", "run"), when="@:3.0.0")
