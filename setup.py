from setuptools import setup

plugin_identifier = "kavel_timelapse"
plugin_package = "octoprint_kavel_timelapse"
plugin_name = "OctoPrint-KavelTimelapse"
plugin_version = "0.1.0"
plugin_description = (
    "Exports local structured AI video shot manifests alongside rendered 3D print timelapses."
)
plugin_author = "Kavel"
plugin_author_email = "support@kavel.ai"
plugin_url = "https://github.com/CodeByJJ/OctoPrint-KavelTimelapse"
plugin_license = "AGPLv3"

setup(
    name=plugin_name,
    version=plugin_version,
    description=plugin_description,
    author=plugin_author,
    author_email=plugin_author_email,
    url=plugin_url,
    license=plugin_license,
    packages=[plugin_package],
    include_package_data=True,
    package_data={plugin_package: ["templates/*.jinja2"]},
    python_requires=">=3.7,<4",
    entry_points={
        "octoprint.plugin": [
            f"{plugin_identifier} = {plugin_package}",
        ]
    },
)
