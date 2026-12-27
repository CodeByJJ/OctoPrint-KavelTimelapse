import json
import os
import tempfile
import unittest

from octoprint_kavel_timelapse import build_timelapse_manifest, write_sidecar_manifest


class TestKavelTimelapse(unittest.TestCase):
    def test_build_manifest_defaults(self):
        m = build_timelapse_manifest("/timelapse/benchy_2026.mp4", gcode_name="3DBenchy.gcode")
        self.assertEqual(m["schema"], "kavel.timelapse-manifest/v1")
        self.assertEqual(m["source"]["movie_file"], "benchy_2026.mp4")
        self.assertEqual(m["source"]["gcode"], "3DBenchy.gcode")
        self.assertEqual(m["video_spec"]["aspect_ratio"], "16:9")

    def test_write_sidecar_creates_valid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            movie = os.path.join(tmp, "vase.mp4")
            m = build_timelapse_manifest(movie, aspect_ratio="9:16", camera_style="dolly-in")
            out = write_sidecar_manifest(movie, m)
            self.assertTrue(os.path.exists(out))
            with open(out, encoding="utf-8") as fh:
                loaded = json.load(fh)
            self.assertEqual(loaded["video_spec"]["aspect_ratio"], "9:16")
            self.assertEqual(loaded["video_spec"]["camera_style"], "dolly-in")

    def test_fallback_job_label_from_filename(self):
        m = build_timelapse_manifest("/tmp/gears_v2.mp4")
        self.assertEqual(m["source"]["job_label"], "gears_v2")


if __name__ == "__main__":
    unittest.main()
