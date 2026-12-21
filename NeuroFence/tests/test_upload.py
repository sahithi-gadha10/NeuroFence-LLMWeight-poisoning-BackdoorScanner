import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from backend import app as neurofence_app


class UploadRouteTests(unittest.TestCase):
    def setUp(self):
        self.upload_directory = tempfile.TemporaryDirectory()
        neurofence_app.app.config.update(
            TESTING=True,
            UPLOAD_FOLDER=self.upload_directory.name,
        )
        self.client = neurofence_app.app.test_client()

    def tearDown(self):
        self.upload_directory.cleanup()

    def test_supported_model_is_saved_without_running_a_scan(self):
        response = self.client.post(
            "/upload",
            data={"model": (io.BytesIO(b"model bytes"), "sample.PT")},
            content_type="multipart/form-data",
        )

        self.assertEqual(response.status_code, 201)
        result = response.get_json()
        self.assertEqual(result["format"], "pt")
        self.assertIn("No security scan has been run", result["message"])
        stored_file = Path(self.upload_directory.name, result["filename"])
        self.assertEqual(stored_file.read_bytes(), b"model bytes")

    def test_unsupported_extension_is_rejected(self):
        response = self.client.post(
            "/upload",
            data={"model": (io.BytesIO(b"not a model"), "payload.exe")},
            content_type="multipart/form-data",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("Unsupported file type", response.get_json()["error"])
        self.assertEqual(list(Path(self.upload_directory.name).iterdir()), [])

    def test_empty_model_is_rejected(self):
        response = self.client.post(
            "/upload",
            data={"model": (io.BytesIO(b""), "empty.safetensors")},
            content_type="multipart/form-data",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("empty", response.get_json()["error"])

    def test_missing_model_is_rejected(self):
        response = self.client.post("/upload", data={})

        self.assertEqual(response.status_code, 400)
        self.assertIn("Choose a model", response.get_json()["error"])

    def test_file_over_size_limit_is_rejected(self):
        with patch.object(neurofence_app, "MAX_UPLOAD_SIZE", 4):
            response = self.client.post(
                "/upload",
                data={"model": (io.BytesIO(b"12345"), "large.pth")},
                content_type="multipart/form-data",
            )

        self.assertEqual(response.status_code, 413)
        self.assertIn("2 GB upload limit", response.get_json()["error"])
        self.assertEqual(list(Path(self.upload_directory.name).iterdir()), [])

    def test_upload_page_and_script_are_served(self):
        page = self.client.get("/")
        script = self.client.get("/static/script.js")

        self.assertEqual(page.status_code, 200)
        self.assertIn(b"AI Model Security Scanner", page.data)
        self.assertEqual(script.status_code, 200)
        self.assertIn(b"XMLHttpRequest", script.data)
        page.close()
        script.close()


if __name__ == "__main__":
    unittest.main()
