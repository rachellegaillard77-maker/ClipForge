import unittest

import app


class RequestValidationTests(unittest.TestCase):
    def test_only_https_youtube_hosts_are_allowed(self):
        self.assertTrue(
            app.allowed_youtube_url("https://www.youtube.com/watch?v=video")
        )
        self.assertTrue(app.allowed_youtube_url("https://youtu.be/video"))
        self.assertFalse(app.allowed_youtube_url("http://youtube.com/watch?v=video"))
        self.assertFalse(
            app.allowed_youtube_url("https://youtube.com.attacker.invalid/video")
        )
        self.assertFalse(
            app.allowed_youtube_url("https://youtube.com@attacker.invalid/video")
        )

    def test_output_formats_are_supported_and_landscape_is_renderable(self):
        self.assertEqual(
            app.OUTPUT_FORMATS,
            {
                "9:16": (1080, 1920),
                "1:1": (1080, 1080),
                "16:9": (1920, 1080),
                "4:5": (1080, 1350),
            },
        )

    def test_public_job_response_never_includes_private_input_paths(self):
        job = {
            "id": "a" * 32,
            "status": "done",
            "step": "Clips prêts",
            "duration": 120,
            "count": 3,
            "length": 45,
            "aspect_ratio": "9:16",
            "clips": [],
            "created_at": "2026-01-01",
            "updated_at": "2026-01-01",
            "source_path": "/var/data/private/source.mp4",
            "source_url": "https://youtube.com/watch?v=secret",
            "rights_confirmed": True,
        }
        response = app.public_job(job)
        self.assertNotIn("source_path", response)
        self.assertNotIn("source_url", response)
        self.assertNotIn("rights_confirmed", response)


if __name__ == "__main__":
    unittest.main()
