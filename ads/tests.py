import io, shutil, tempfile
from PIL import Image
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings
from rest_framework.test import APITestCase

TMP = tempfile.mkdtemp()

@override_settings(MEDIA_ROOT=TMP)
class ApiTest(APITestCase):
    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(TMP, ignore_errors=True)
        super().tearDownClass()

    def token(self, name):
        r = self.client.post("/api/auth/register/", {"username": name, "password": "StrongPass123"})
        return "Token " + r.data["token"]

    def test_full_flow(self):
        a, b = self.token("asha"), self.token("ravi")
        buf = io.BytesIO()
        Image.new("RGB", (10, 10)).save(buf, "PNG")
        data = {"title": "Cycle", "description": "Good", "price": "2500", "category": "Vehicles",
                "location": "Pune", "image": SimpleUploadedFile("c.png", buf.getvalue(), "image/png")}
        self.assertEqual(self.client.post("/api/ads/", {}).status_code, 401)
        self.client.credentials(HTTP_AUTHORIZATION=a)
        r = self.client.post("/api/ads/", data, format="multipart")
        self.assertEqual(r.status_code, 201)
        url = f"/api/ads/{r.data['id']}/"
        self.assertEqual(self.client.patch(url, {"price": "2000"}).status_code, 200)
        data["image"].seek(0)
        self.assertEqual(self.client.put(url, data, format="multipart").status_code, 200)
        self.assertEqual(len(self.client.get("/api/ads/?search=cyc&category=Vehicles&mine=true").data), 1)
        self.client.credentials(HTTP_AUTHORIZATION=b)
        self.assertEqual(self.client.delete(url).status_code, 403)
        self.client.credentials(HTTP_AUTHORIZATION=a)
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertEqual(self.client.post("/api/auth/logout/").status_code, 204)
        self.assertEqual(self.client.get("/api/auth/me/").status_code, 401)
