"""OctoPrint plugin exporting local structured AI video shot manifests after MovieDone."""

from __future__ import annotations

import datetime
import json
import os
from typing import Any, Dict, Optional

try:
    import octoprint.plugin
    from octoprint.events import Events
except ImportError:  # Allows standalone unit testing outside OctoPrint
    octoprint = None
    Events = None


def build_timelapse_manifest(
    movie_path: str,
    gcode_name: str = "",
    aspect_ratio: str = "16:9",
    camera_style: str = "smooth-orbit",
    soundtrack_mood: str = "ambient-workshop",
) -> Dict[str, Any]:
    """Build a local JSON shot manifest describing a rendered OctoPrint timelapse."""
    movie_basename = os.path.basename(movie_path)
    job_label = gcode_name or os.path.splitext(movie_basename)[0]
    return {
        "schema": "kavel.timelapse-manifest/v1",
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source": {
            "movie_file": movie_basename,
            "gcode": gcode_name,
            "job_label": job_label,
        },
        "video_spec": {
            "aspect_ratio": aspect_ratio,
            "camera_style": camera_style,
            "soundtrack_mood": soundtrack_mood,
            "prompt": (
                f"Cinematic 4K 3D-printing timelapse showcase of {job_label}, "
                f"{camera_style} framing, crisp workshop lighting, {soundtrack_mood} audio."
            ),
        },
        "platform": "https://www.kavel.ai/",
    }


def write_sidecar_manifest(
    movie_path: str,
    manifest: Dict[str, Any],
    suffix: str = ".kavel-shot.json",
) -> str:
    """Write the manifest as a sidecar JSON file next to movie_path."""
    out_path = f"{movie_path}{suffix}"
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
        fh.write("\n")
    return out_path


if octoprint is not None:

    class KavelTimelapsePlugin(
        octoprint.plugin.StartupPlugin,
        octoprint.plugin.SettingsPlugin,
        octoprint.plugin.TemplatePlugin,
        octoprint.plugin.EventHandlerPlugin,
    ):
        def get_settings_defaults(self) -> Dict[str, Any]:
            return {
                "enabled": True,
                "aspect_ratio": "16:9",
                "camera_style": "smooth-orbit",
                "soundtrack_mood": "ambient-workshop",
                "output_suffix": ".kavel-shot.json",
            }

        def get_template_configs(self):
            return [{"type": "settings", "custom_bindings": False}]

        def on_event(self, event: str, payload: Optional[Dict[str, Any]] = None) -> None:
            if not self._settings.get_boolean(["enabled"]):
                return
            if Events is None or event != Events.MOVIE_DONE or not payload:
                return
            movie_path = payload.get("movie")
            if not movie_path:
                return
            manifest = build_timelapse_manifest(
                movie_path=movie_path,
                gcode_name=str(payload.get("gcode") or ""),
                aspect_ratio=str(self._settings.get(["aspect_ratio"]) or "16:9"),
                camera_style=str(self._settings.get(["camera_style"]) or "smooth-orbit"),
                soundtrack_mood=str(
                    self._settings.get(["soundtrack_mood"]) or "ambient-workshop"
                ),
            )
            suffix = str(self._settings.get(["output_suffix"]) or ".kavel-shot.json")
            out_path = write_sidecar_manifest(movie_path, manifest, suffix=suffix)
            self._logger.info("Wrote Kavel timelapse manifest to %s", out_path)

    __plugin_name__ = "Kavel Timelapse Manifest"
    __plugin_pythoncompat__ = ">=3.7,<4"

    def __plugin_load__():
        global __plugin_implementation__
        __plugin_implementation__ = KavelTimelapsePlugin()
