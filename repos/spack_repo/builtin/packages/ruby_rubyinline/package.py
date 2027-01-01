# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.ruby import RubyPackage

from spack.package import *


class RubyRubyinline(RubyPackage):
    """Inline allows you to write foreign code within your ruby code."""

    homepage = "https://www.zenspider.com/projects/rubyinline.html"
    url = "https://rubygems.org/downloads/RubyInline-3.12.5.gem"

    # Source code available at https://github.com/seattlerb/rubyinline
    # but I had trouble getting the Rakefile to build

    version(
        "3.14.4",
        sha256="75aec9bb7626a56a6c443922d1d299e1f062795f1d7b7195b0b863ca3776d9ab",
        expand=False,
    )
    version(
        "3.12.5",
        sha256="d4559cb86b7fedd2e9b4b0a3bd99a1955186dbc09f1269920a0dd5c67639c156",
        expand=False,
    )

    depends_on("ruby@3.2:", type=("build", "run"), when="@3.14.4:")
    depends_on("ruby-zentest@4.3:4", type=("build", "run"))
